// tiktok-connect: exchanges a TikTok Login Kit code for tokens, stores them in the
// private table social_tokens, reads the account profile, stats and video list,
// upserts them into social_posts / social_daily, and returns a safe summary
// (no tokens) for the callback page to display.
//
// Only one TikTok account may be linked: once a row exists for platform 'tiktok',
// any other open_id is rejected and nothing is stored.
//
// Secrets (Supabase Edge Function secrets): TIKTOK_CLIENT_SECRET.
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are provided by the runtime.

const CLIENT_KEY = 'sbawwa4gp4xrhw6e3b';
const REDIRECT_URI = 'https://jejaksamawi.my/tiktok/callback/';
const API = 'https://open.tiktokapis.com/v2';
const ALLOWED_ORIGINS = ['https://jejaksamawi.my', 'https://ajmalhadi.github.io'];
const USER_FIELDS = 'open_id,avatar_url,display_name,follower_count,following_count,likes_count,video_count';
const VIDEO_FIELDS = 'id,create_time,title,video_description,share_url,cover_image_url,duration,view_count,like_count,comment_count,share_count';
const MAX_VIDEOS = 300;

const SB_URL = Deno.env.get('SUPABASE_URL')!;
const SB_KEY = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const CLIENT_SECRET = Deno.env.get('TIKTOK_CLIENT_SECRET') ?? '';

function cors(origin: string | null) {
  const allow = origin && ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0];
  return {
    'Access-Control-Allow-Origin': allow,
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'content-type, apikey, authorization, x-client-info',
    'Vary': 'Origin',
  };
}

function reply(body: unknown, status: number, origin: string | null) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...cors(origin), 'Content-Type': 'application/json' },
  });
}

async function sb(path: string, init: RequestInit = {}) {
  const res = await fetch(`${SB_URL}/rest/v1/${path}`, {
    ...init,
    headers: {
      apikey: SB_KEY,
      Authorization: `Bearer ${SB_KEY}`,
      'Content-Type': 'application/json',
      ...(init.headers ?? {}),
    },
  });
  if (!res.ok) throw new Error(`Supabase ${res.status} on ${path.split('?')[0]}`);
  return res.status === 204 ? null : res.json().catch(() => null);
}

async function upsert(table: string, rows: unknown[], conflict: string) {
  if (!rows.length) return;
  // PostgREST bulk inserts need every object to have the same keys.
  const keys = [...new Set(rows.flatMap((r) => Object.keys(r as object)))];
  rows = rows.map((r: any) => Object.fromEntries(keys.map((k) => [k, r[k] ?? null])));
  await sb(`${table}?on_conflict=${conflict}`, {
    method: 'POST',
    headers: { Prefer: 'resolution=merge-duplicates,return=minimal' },
    body: JSON.stringify(rows),
  });
}

async function tiktok(path: string, token: string, init: RequestInit = {}) {
  const res = await fetch(`${API}/${path}`, {
    ...init,
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json', ...(init.headers ?? {}) },
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok || (data.error && data.error.code !== 'ok')) {
    throw new Error(`TikTok ${path.split('?')[0]}: ${data.error?.code ?? res.status} ${data.error?.message ?? ''}`.trim());
  }
  return data.data;
}

function myDate(d = new Date()) {
  // Malaysia date (UTC+8), same convention as social_sync.py
  return new Date(d.getTime() + 8 * 3600 * 1000).toISOString().slice(0, 10);
}

Deno.serve(async (req) => {
  const origin = req.headers.get('origin');
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors(origin) });
  if (req.method !== 'POST') return reply({ error: 'method_not_allowed' }, 405, origin);
  if (!CLIENT_SECRET) return reply({ error: 'not_configured' }, 500, origin);

  let code = '';
  try {
    code = String((await req.json()).code ?? '').trim();
  } catch { /* fall through */ }
  if (!code || code.length > 2000) return reply({ error: 'missing_code' }, 400, origin);

  try {
    // 1. Code -> tokens
    const tokRes = await fetch(`${API}/oauth/token/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({
        client_key: CLIENT_KEY,
        client_secret: CLIENT_SECRET,
        code,
        grant_type: 'authorization_code',
        redirect_uri: REDIRECT_URI,
      }),
    });
    const tok = await tokRes.json().catch(() => ({}));
    if (!tokRes.ok || !tok.access_token) {
      return reply({ error: 'token_exchange_failed', detail: tok.error_description ?? tok.error ?? tokRes.status }, 400, origin);
    }

    // 2. Single-account guard
    const existing = await sb('social_tokens?platform=eq.tiktok&select=account_id');
    if (existing?.length && existing[0].account_id !== tok.open_id) {
      return reply({ error: 'account_not_allowed' }, 403, origin);
    }

    const now = Date.now();
    await upsert('social_tokens', [{
      platform: 'tiktok',
      account_id: tok.open_id,
      access_token: tok.access_token,
      refresh_token: tok.refresh_token,
      access_expires_at: new Date(now + (tok.expires_in ?? 0) * 1000).toISOString(),
      refresh_expires_at: new Date(now + (tok.refresh_expires_in ?? 0) * 1000).toISOString(),
      scope: tok.scope ?? null,
      updated_at: new Date(now).toISOString(),
    }], 'platform');

    // 3. Profile + stats (user.info.basic, user.info.stats)
    const user = (await tiktok(`user/info/?fields=${USER_FIELDS}`, tok.access_token)).user ?? {};

    // 4. Videos (video.list)
    const videos: Record<string, unknown>[] = [];
    let cursor: number | undefined;
    for (;;) {
      const page = await tiktok(`video/list/?fields=${VIDEO_FIELDS}`, tok.access_token, {
        method: 'POST',
        body: JSON.stringify(cursor ? { max_count: 20, cursor } : { max_count: 20 }),
      });
      videos.push(...(page.videos ?? []));
      if (!page.has_more || videos.length >= MAX_VIDEOS) break;
      cursor = page.cursor;
    }

    // 5. Store stats
    const today = myDate();
    const stamp = new Date().toISOString();
    await upsert('social_posts', videos.map((v: any) => ({
      platform: 'tiktok',
      post_id: v.id,
      posted_at: v.create_time ? new Date(v.create_time * 1000).toISOString() : null,
      media_type: 'VIDEO',
      permalink: v.share_url ?? null,
      caption: String(v.video_description || v.title || '').slice(0, 500),
      updated_at: stamp,
    })), 'platform,post_id');
    await upsert('social_daily', [
      ...videos.map((v: any) => ({
        platform: 'tiktok', post_id: v.id, captured_on: today,
        views: v.view_count ?? null, likes: v.like_count ?? null,
        comments: v.comment_count ?? null, shares: v.share_count ?? null,
        extra: { duration: v.duration ?? null }, captured_at: stamp,
      })),
      {
        platform: 'tiktok', post_id: '_account', captured_on: today,
        followers: user.follower_count ?? null, likes: user.likes_count ?? null,
        extra: { following: user.following_count ?? null, video_count: user.video_count ?? null },
        captured_at: stamp,
      },
    ], 'platform,post_id,captured_on');

    // 6. Safe summary for the page (no tokens)
    return reply({
      ok: true,
      user: {
        display_name: user.display_name ?? '',
        avatar_url: user.avatar_url ?? '',
        follower_count: user.follower_count ?? null,
        following_count: user.following_count ?? null,
        likes_count: user.likes_count ?? null,
        video_count: user.video_count ?? null,
      },
      videos: videos.slice(0, 20).map((v: any) => ({
        title: v.title || v.video_description || '',
        cover_image_url: v.cover_image_url ?? '',
        share_url: v.share_url ?? '',
        create_time: v.create_time ?? null,
        view_count: v.view_count ?? null,
        like_count: v.like_count ?? null,
        comment_count: v.comment_count ?? null,
        share_count: v.share_count ?? null,
      })),
      stored: { videos: videos.length, date: today },
    }, 200, origin);
  } catch (e) {
    console.error('tiktok-connect failed:', String((e as Error).message ?? e));
    return reply({ error: 'failed', detail: String((e as Error).message ?? e) }, 502, origin);
  }
});
