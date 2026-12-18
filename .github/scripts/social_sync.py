"""Daily sync of Jejak Samawi social stats into Supabase.

Reads every post from the official APIs (Instagram, Threads, TikTok),
then upserts:
  - public.social_posts  one row per post (metadata)
  - public.social_daily  one row per post per day (running totals that day),
                         plus account totals under post_id = '_account'

Both tables are private (RLS, no policies), so writes need the Supabase secret
key. Without SB_SECRET_KEY the script runs as a dry run: it fetches and prints
a summary but writes nothing. Tokens are never printed.

Env:
  IG_ACCESS_TOKEN       Instagram token (Meta developer app). Only the first
                        token: after that the refreshed token in social_tokens
                        is used (see refresh_meta_tokens)
  IG_USER_ID            Instagram professional account id (default below)
  THREADS_ACCESS_TOKEN  Threads token (same rule as Instagram)
  TIKTOK_CLIENT_SECRET  TikTok app client secret (tokens live in social_tokens,
                        written by the tiktok-connect Edge Function)
  SB_URL                Supabase URL (default: project jejaksamawi)
  SB_SECRET_KEY         Supabase secret / service_role key (write access)
  GOATCOUNTER_TOKEN     GoatCounter API key (read stats); fills site_daily and
                        site_refs (visitors per page and per referrer per day)
  GOATCOUNTER_URL       GoatCounter site (default below)

Video covers: the newest TikTok and Instagram covers are saved as small JPEGs
in assets/thumbs/<platform>-<post_id>.jpg (the API image links expire within
hours, so the site cannot use them directly). The workflow commits that folder.
"""
import io
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

MYT = timezone(timedelta(hours=8))
TODAY = datetime.now(MYT).date().isoformat()

SB_URL = os.environ.get('SB_URL', 'https://gukykienfnnuimflrzha.supabase.co')
SB_KEY = os.environ.get('SB_SECRET_KEY', '').strip()

IG_TOKEN = os.environ.get('IG_ACCESS_TOKEN', '').strip()
IG_USER_ID = os.environ.get('IG_USER_ID', '17841480791341149').strip()
TH_TOKEN = os.environ.get('THREADS_ACCESS_TOKEN', '').strip()
TT_CLIENT_KEY = os.environ.get('TIKTOK_CLIENT_KEY', 'sbawwa4gp4xrhw6e3b').strip()
TT_SECRET = os.environ.get('TIKTOK_CLIENT_SECRET', '').strip()
TT_API = 'https://open.tiktokapis.com/v2'
TT_USER_FIELDS = 'open_id,display_name,follower_count,following_count,likes_count,video_count'
TT_VIDEO_FIELDS = ('id,create_time,title,video_description,share_url,duration,cover_image_url,'
                   'view_count,like_count,comment_count,share_count')

FB_GRAPH = 'https://graph.facebook.com/v24.0'
IG_GRAPH = 'https://graph.instagram.com/v24.0'
TH_GRAPH = 'https://graph.threads.net/v1.0'

GC_URL = os.environ.get('GOATCOUNTER_URL', 'https://jejaksamawi.goatcounter.com').rstrip('/')
GC_TOKEN = os.environ.get('GOATCOUNTER_TOKEN', '').strip()
GC_DAYS = 8  # re-read the last 8 days every run, so late counts are corrected

MAX_POSTS = 300
CAPTION_MAX = 500

THUMB_DIR = Path(__file__).resolve().parents[2] / 'assets' / 'thumbs'
THUMB_WIDTH = 360      # shown at 150 CSS px wide, so 2x for sharp phones
THUMB_KEEP = 24        # newest covers kept per platform
THUMBS = []            # (platform, post_id, posted_at, image url), filled by the syncs


class ApiError(Exception):
    pass


def http_get(base, path, params, token):
    params = dict(params, access_token=token)
    url = f'{base}/{path}?{urllib.parse.urlencode(params)}'
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e).get('error', {})
        except Exception:
            err = {}
        msg = err.get('message', '')
        # Meta's code/subcode/fbtrace_id identify the cause and are what Meta
        # support asks for. Never include the URL: it carries the token.
        meta = ', '.join(f'{k}={err[k]}' for k in ('type', 'code', 'error_subcode', 'fbtrace_id')
                         if err.get(k) not in (None, ''))
        raise ApiError(f'HTTP {e.code} on {path}: {msg}' + (f' [{meta}]' if meta else '')) from None


def paged(base, path, params, token):
    data = http_get(base, path, params, token)
    out = list(data.get('data', []))
    after = data.get('paging', {}).get('cursors', {}).get('after')
    while after and data.get('paging', {}).get('next') and len(out) < MAX_POSTS:
        data = http_get(base, path, dict(params, after=after), token)
        out += data.get('data', [])
        after = data.get('paging', {}).get('cursors', {}).get('after')
    return out[:MAX_POSTS]


def insights(base, obj_id, metrics, token, extra=None):
    """Fetch insight metrics; drop any metric the API rejects for this object."""
    metrics = list(metrics)
    while metrics:
        try:
            data = http_get(base, f'{obj_id}/insights',
                            dict(extra or {}, metric=','.join(metrics)), token)
        except ApiError as e:
            bad = [m for m in metrics if m in str(e)]
            if not bad:
                print(f'  insights skipped for {obj_id}: {e}', file=sys.stderr)
                return {}
            metrics = [m for m in metrics if m not in bad]
            continue
        vals = {}
        for item in data.get('data', []):
            if 'total_value' in item:
                vals[item['name']] = item['total_value'].get('value')
            elif item.get('values'):
                vals[item['name']] = item['values'][-1].get('value')
        return vals
    return {}


def clip(text):
    if not text:
        return None
    return text if len(text) <= CAPTION_MAX else text[:CAPTION_MAX - 1] + '…'


# --- Instagram --------------------------------------------------------------

def sync_instagram():
    if not IG_TOKEN:
        print('Instagram: no IG_ACCESS_TOKEN, skipped.')
        return [], []
    # Tokens from "Instagram API with Instagram Login" start with IG and use
    # graph.instagram.com; Facebook/unified-login tokens use graph.facebook.com.
    base = IG_GRAPH if IG_TOKEN.startswith('IG') else FB_GRAPH
    uid = 'me' if base == IG_GRAPH else IG_USER_ID

    acct = http_get(base, uid, {'fields': 'id,username,followers_count,media_count'}, IG_TOKEN)
    uid = acct.get('id', uid)
    media = paged(base, f'{uid}/media', {
        'fields': 'id,caption,media_type,media_product_type,permalink,timestamp,'
                  'like_count,comments_count,thumbnail_url,media_url',
        'limit': 50,
    }, IG_TOKEN)

    posts, daily = [], []
    for m in media:
        kind = m.get('media_product_type') or m.get('media_type')
        posts.append({
            'platform': 'instagram', 'post_id': m['id'],
            'posted_at': m.get('timestamp'), 'media_type': kind,
            'permalink': m.get('permalink'), 'caption': clip(m.get('caption')),
        })
        cover = m.get('thumbnail_url') or (m.get('media_url') if m.get('media_type') == 'IMAGE' else None)
        if cover:
            THUMBS.append(('instagram', m['id'], m.get('timestamp') or '', cover))
        ins = insights(base, m['id'], ['views', 'reach', 'likes', 'comments', 'shares',
                                       'saved', 'total_interactions', 'ig_reels_avg_watch_time',
                                       'profile_visits', 'follows'], IG_TOKEN)
        extra = {k: ins[k] for k in ('ig_reels_avg_watch_time', 'profile_visits', 'follows')
                 if ins.get(k) is not None}
        daily.append({
            'platform': 'instagram', 'post_id': m['id'], 'captured_on': TODAY,
            'views': ins.get('views'), 'reach': ins.get('reach'),
            'likes': ins.get('likes', m.get('like_count')),
            'comments': ins.get('comments', m.get('comments_count')),
            'shares': ins.get('shares'), 'saves': ins.get('saved'),
            'interactions': ins.get('total_interactions'),
            'extra': extra or None,
        })

    acct_ins = insights(base, uid, ['reach', 'views', 'profile_views',
                                    'accounts_engaged', 'total_interactions'], IG_TOKEN,
                        {'period': 'day', 'metric_type': 'total_value'})
    daily.append({
        'platform': 'instagram', 'post_id': '_account', 'captured_on': TODAY,
        'followers': acct.get('followers_count'),
        'views': acct_ins.get('views'), 'reach': acct_ins.get('reach'),
        'interactions': acct_ins.get('total_interactions'),
        'extra': {k: acct_ins[k] for k in ('profile_views', 'accounts_engaged')
                  if acct_ins.get(k) is not None} or None,
    })
    print(f'Instagram: {len(posts)} posts, followers {acct.get("followers_count")}.')
    return posts, daily


# --- Threads ----------------------------------------------------------------

def sync_threads():
    if not TH_TOKEN:
        print('Threads: no THREADS_ACCESS_TOKEN, skipped.')
        return [], []
    threads = paged(TH_GRAPH, 'me/threads', {
        'fields': 'id,media_type,permalink,timestamp,text,is_quote_post', 'limit': 50,
    }, TH_TOKEN)

    posts, daily = [], []
    for t in threads:
        if t.get('media_type') == 'REPOST_FACADE':
            continue  # someone else's post reposted by us
        posts.append({
            'platform': 'threads', 'post_id': t['id'],
            'posted_at': t.get('timestamp'), 'media_type': t.get('media_type'),
            'permalink': t.get('permalink'), 'caption': clip(t.get('text')),
        })
        ins = insights(TH_GRAPH, t['id'],
                       ['views', 'likes', 'replies', 'reposts', 'quotes', 'shares'], TH_TOKEN)
        daily.append({
            'platform': 'threads', 'post_id': t['id'], 'captured_on': TODAY,
            'views': ins.get('views'), 'likes': ins.get('likes'),
            'replies': ins.get('replies'), 'comments': ins.get('replies'),
            'reposts': ins.get('reposts'), 'quotes': ins.get('quotes'),
            'shares': ins.get('shares'),
        })

    acct = {}
    try:
        data = http_get(TH_GRAPH, 'me/threads_insights',
                        {'metric': 'followers_count,views,likes,replies,reposts,quotes'}, TH_TOKEN)
        for item in data.get('data', []):
            if 'total_value' in item:
                acct[item['name']] = item['total_value'].get('value')
            elif item.get('values'):
                acct[item['name']] = sum(v.get('value') or 0 for v in item['values'])
    except ApiError as e:
        print(f'  Threads account insights skipped: {e}', file=sys.stderr)
    daily.append({
        'platform': 'threads', 'post_id': '_account', 'captured_on': TODAY,
        'followers': acct.get('followers_count'), 'views': acct.get('views'),
        'likes': acct.get('likes'), 'replies': acct.get('replies'),
        'reposts': acct.get('reposts'), 'quotes': acct.get('quotes'),
    })
    print(f'Threads: {len(posts)} posts, followers {acct.get("followers_count")}.')
    return posts, daily


# --- TikTok -----------------------------------------------------------------

def sb_headers():
    h = {'apikey': SB_KEY, 'Content-Type': 'application/json'}
    if not SB_KEY.startswith('sb_'):  # legacy service_role JWT
        h['Authorization'] = f'Bearer {SB_KEY}'
    return h


def tt_request(path, token=None, body=None, form=None):
    headers = {}
    data = None
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
        headers['Content-Type'] = 'application/x-www-form-urlencoded'
    elif body is not None:
        data = json.dumps(body).encode()
        headers['Content-Type'] = 'application/json'
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = urllib.request.Request(f'{TT_API}/{path}', data=data, headers=headers,
                                 method='POST' if data is not None else 'GET')
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            out = json.load(e)
        except Exception:
            out = {}
        err = out.get('error')
        msg = err.get('message') if isinstance(err, dict) else out.get('error_description', '')
        raise ApiError(f'HTTP {e.code} on TikTok {path.split("?")[0]}: {msg}') from None
    err = out.get('error')
    if isinstance(err, dict) and err.get('code') not in (None, 'ok'):
        raise ApiError(f'TikTok {path.split("?")[0]}: {err.get("code")} {err.get("message", "")}')
    return out


def sync_tiktok():
    if not (SB_KEY and TT_SECRET):
        print('TikTok: needs SB_SECRET_KEY and TIKTOK_CLIENT_SECRET, skipped.')
        return [], []
    req = urllib.request.Request(
        f'{SB_URL}/rest/v1/social_tokens?platform=eq.tiktok&select=refresh_token',
        headers=sb_headers())
    with urllib.request.urlopen(req, timeout=60) as r:
        rows = json.load(r)
    if not rows:
        print('TikTok: account not connected yet (jejaksamawi.my/tiktok/), skipped.')
        return [], []

    # Access tokens last 24 hours, so refresh on every run. The refresh token
    # rotates, so save the new pair before doing anything else.
    tok = tt_request('oauth/token/', form={
        'client_key': TT_CLIENT_KEY, 'client_secret': TT_SECRET,
        'grant_type': 'refresh_token', 'refresh_token': rows[0]['refresh_token'],
    })
    if not tok.get('access_token'):
        raise ApiError(f'TikTok refresh failed: {tok.get("error_description") or tok.get("error")}')
    now = datetime.now(timezone.utc)
    patch = {
        'access_token': tok['access_token'], 'refresh_token': tok['refresh_token'],
        'access_expires_at': (now + timedelta(seconds=tok.get('expires_in', 0))).isoformat(),
        'refresh_expires_at': (now + timedelta(seconds=tok.get('refresh_expires_in', 0))).isoformat(),
        'scope': tok.get('scope'), 'updated_at': now.isoformat(),
    }
    req = urllib.request.Request(
        f'{SB_URL}/rest/v1/social_tokens?platform=eq.tiktok', method='PATCH',
        data=json.dumps(patch).encode(), headers=dict(sb_headers(), Prefer='return=minimal'))
    urllib.request.urlopen(req, timeout=60).read()
    token = tok['access_token']

    user = tt_request(f'user/info/?fields={TT_USER_FIELDS}', token).get('data', {}).get('user', {})
    videos, cursor = [], None
    while True:
        page = tt_request(f'video/list/?fields={TT_VIDEO_FIELDS}', token,
                          body={'max_count': 20, **({'cursor': cursor} if cursor else {})}
                          ).get('data', {})
        videos += page.get('videos', [])
        if not page.get('has_more') or len(videos) >= MAX_POSTS:
            break
        cursor = page.get('cursor')

    posts, daily = [], []
    for v in videos:
        posted = v.get('create_time')
        posts.append({
            'platform': 'tiktok', 'post_id': v['id'],
            'posted_at': datetime.fromtimestamp(posted, timezone.utc).isoformat() if posted else None,
            'media_type': 'VIDEO', 'permalink': v.get('share_url'),
            'caption': clip(v.get('video_description') or v.get('title')),
        })
        if v.get('cover_image_url'):
            THUMBS.append(('tiktok', v['id'], posts[-1]['posted_at'] or '', v['cover_image_url']))
        daily.append({
            'platform': 'tiktok', 'post_id': v['id'], 'captured_on': TODAY,
            'views': v.get('view_count'), 'likes': v.get('like_count'),
            'comments': v.get('comment_count'), 'shares': v.get('share_count'),
            'extra': {'duration': v.get('duration')} if v.get('duration') is not None else None,
        })
    daily.append({
        'platform': 'tiktok', 'post_id': '_account', 'captured_on': TODAY,
        'followers': user.get('follower_count'), 'likes': user.get('likes_count'),
        'extra': {'following': user.get('following_count'), 'video_count': user.get('video_count')},
    })
    print(f'TikTok: {len(posts)} videos, followers {user.get("follower_count")}.')
    return posts, daily



# --- GoatCounter (website) --------------------------------------------------

def gc_get(path, params):
    url = f'{GC_URL}/api/v0/{path}?{urllib.parse.urlencode(params)}'
    req = urllib.request.Request(url, headers={
        'Authorization': f'Bearer {GC_TOKEN}', 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            body = e.read()[:300].decode('utf-8', 'replace')
        except Exception:
            body = ''
        raise ApiError(f'HTTP {e.code} on GoatCounter {path}: {body}') from None


def sync_goatcounter():
    """Visitors per page per day, and per referrer per day (days in GoatCounter's timezone)."""
    if not GC_TOKEN:
        print('GoatCounter: no GOATCOUNTER_TOKEN, skipped.')
        return [], []
    today = datetime.now(timezone.utc).date()
    start = (today - timedelta(days=GC_DAYS - 1)).isoformat() + 'T00:00:00Z'
    end = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

    data = gc_get('stats/hits', {'start': start, 'end': end, 'limit': 100})
    pages = []
    for h in data.get('hits', []):
        if h.get('event'):
            continue
        for st in h.get('stats', []):
            if st.get('daily'):
                pages.append({'day': st['day'], 'path': h.get('path'),
                              'title': clip(h.get('title')), 'visitors': st['daily']})
    if data.get('more'):
        print('GoatCounter: more than 100 paths this week; only the top 100 were read.')

    refs = []
    for i in range(GC_DAYS):
        day = today - timedelta(days=i)
        d_end = min(datetime.combine(day + timedelta(days=1), datetime.min.time(), timezone.utc),
                    datetime.now(timezone.utc))
        r = gc_get('stats/toprefs', {'start': f'{day.isoformat()}T00:00:00Z',
                                     'end': d_end.strftime('%Y-%m-%dT%H:%M:%SZ'), 'limit': 50})
        for st in r.get('stats', []):
            if st.get('count'):
                refs.append({'day': day.isoformat(), 'ref': st.get('name') or '(langsung)',
                             'ref_scheme': st.get('ref_scheme'), 'visitors': st['count']})
    print(f'GoatCounter: {len(pages)} page-days, {len(refs)} referrer-days.')
    return pages, refs


# --- Instagram / Threads token refresh ---------------------------------------
# Long-lived Instagram (Instagram Login) and Threads tokens last 60 days. Each
# run uses the newest token stored in social_tokens (falling back to the GitHub
# secret) and refreshes it when fewer than REFRESH_DAYS remain, or when its
# expiry is unknown. A refreshed token is saved back to social_tokens, so the
# GitHub secret is only needed once.

REFRESH_DAYS = 20


def stored_token(platform):
    req = urllib.request.Request(
        f'{SB_URL}/rest/v1/social_tokens?platform=eq.{platform}'
        '&select=access_token,access_expires_at', headers=sb_headers())
    with urllib.request.urlopen(req, timeout=60) as r:
        rows = json.load(r)
    return rows[0] if rows else None


def save_token(platform, token, expires_in):
    now = datetime.now(timezone.utc)
    upsert('social_tokens', [{
        'platform': platform, 'account_id': 'me', 'access_token': token,
        'refresh_token': '',  # Meta long-lived tokens refresh themselves
        'access_expires_at': (now + timedelta(seconds=int(expires_in or 0))).isoformat(),
        'updated_at': now.isoformat(),
    }], 'platform')


def fresh_token(platform, env_token, base, grant):
    row = stored_token(platform)
    token = (row or {}).get('access_token') or env_token
    if not token:
        return ''
    exp = (row or {}).get('access_expires_at')
    left = None
    if exp:
        left = datetime.fromisoformat(exp.replace('Z', '+00:00')) - datetime.now(timezone.utc)
    if left is not None and left > timedelta(days=REFRESH_DAYS):
        return token
    try:
        data = http_get(base, 'refresh_access_token', {'grant_type': grant}, token)
        save_token(platform, data['access_token'], data.get('expires_in'))
        days = int(data.get('expires_in', 0)) // 86400
        print(f'{platform}: token refreshed, valid {days} more days.')
        return data['access_token']
    except (ApiError, KeyError) as e:
        msg = f'{platform}: token refresh failed ({e}).'
        if left is not None:
            msg += f' Current token expires in {left.days} days.'
            if left < timedelta(days=10):
                msg += ' Make a new token and update the GitHub secret soon.'
        print(msg, file=sys.stderr)
        return token


def fresh_fb_token(token):
    """Facebook-login token for Instagram. A Page token made from a long-lived
    user token never expires; a long-lived user token lasts 60 days and can be
    re-exchanged with the app id and secret (META_APP_ID, META_APP_SECRET)."""
    row = stored_token('instagram')
    token = (row or {}).get('access_token') or token
    app_id = os.environ.get('META_APP_ID', '').strip()
    app_secret = os.environ.get('META_APP_SECRET', '').strip()
    # debug_token needs an app token (app_id|app_secret) unless the token's own
    # user is an admin or developer of the app.
    inspector = f'{app_id}|{app_secret}' if app_id and app_secret else token
    try:
        info = http_get(FB_GRAPH, 'debug_token', {'input_token': token}, inspector).get('data', {})
    except ApiError as e:
        print(f'instagram: could not inspect token ({e}).', file=sys.stderr)
        return token
    exp = int(info.get('expires_at') or 0)
    kind = info.get('type', '?')
    if exp == 0:
        print(f'instagram: {kind} token with no expiry; nothing to refresh.')
        return token
    left = datetime.fromtimestamp(exp, timezone.utc) - datetime.now(timezone.utc)
    if left > timedelta(days=REFRESH_DAYS):
        print(f'instagram: {kind} token valid {left.days} more days.')
        return token
    if not (app_id and app_secret):
        print(f'instagram: {kind} token expires in {left.days} days and META_APP_ID / '
              'META_APP_SECRET are not set, so it cannot be renewed automatically.', file=sys.stderr)
        return token
    try:
        data = http_get(FB_GRAPH, 'oauth/access_token', {
            'grant_type': 'fb_exchange_token', 'client_id': app_id,
            'client_secret': app_secret, 'fb_exchange_token': token}, token)
        save_token('instagram', data['access_token'], data.get('expires_in') or 60 * 86400)
        print('instagram: token renewed.')
        return data['access_token']
    except (ApiError, KeyError) as e:
        print(f'instagram: token renewal failed ({e}); expires in {left.days} days.', file=sys.stderr)
        return token


def refresh_meta_tokens():
    global IG_TOKEN, TH_TOKEN
    if not SB_KEY:
        return
    if IG_TOKEN.startswith('IG') or stored_token('instagram'):
        IG_TOKEN = fresh_token('instagram', IG_TOKEN, IG_GRAPH, 'ig_refresh_token')
    elif IG_TOKEN:
        IG_TOKEN = fresh_fb_token(IG_TOKEN)
    if TH_TOKEN or stored_token('threads'):
        TH_TOKEN = fresh_token('threads', TH_TOKEN, TH_GRAPH, 'th_refresh_token')

# --- Supabase ---------------------------------------------------------------

def upsert(table, rows, conflict):
    if not rows:
        return
    headers = {
        'apikey': SB_KEY,
        'Content-Type': 'application/json',
        'Prefer': 'resolution=merge-duplicates,return=minimal',
    }
    if not SB_KEY.startswith('sb_'):  # legacy service_role JWT
        headers['Authorization'] = f'Bearer {SB_KEY}'
    # Every row in one request must have the same keys.
    keys = sorted({k for r in rows for k in r})
    rows = [{k: r.get(k) for k in keys} for r in rows]
    for i in range(0, len(rows), 500):
        req = urllib.request.Request(
            f'{SB_URL}/rest/v1/{table}?on_conflict={conflict}', method='POST',
            data=json.dumps(rows[i:i + 500]).encode(), headers=headers)
        try:
            urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as e:
            raise SystemExit(f'Supabase {table}: HTTP {e.code} {e.read()[:300]!r}')


def save_thumbs():
    """Download the newest covers that are not saved yet; drop covers of older posts."""
    try:
        from PIL import Image
    except ImportError:
        Image = None
        print('Covers: Pillow not installed, saving original size.', file=sys.stderr)
    THUMB_DIR.mkdir(parents=True, exist_ok=True)
    keep, added, failed = set(), 0, 0
    for platform in ('tiktok', 'instagram'):
        items = sorted((t for t in THUMBS if t[0] == platform), key=lambda t: t[2], reverse=True)
        for _, post_id, _, url in items[:THUMB_KEEP]:
            name = f'{platform}-{post_id}.jpg'
            keep.add(name)
            path = THUMB_DIR / name
            if path.exists():
                continue
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'jejaksamawi-sync'})
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = r.read()
                if Image:
                    img = Image.open(io.BytesIO(data)).convert('RGB')
                    if img.width > THUMB_WIDTH:
                        img = img.resize((THUMB_WIDTH, round(img.height * THUMB_WIDTH / img.width)),
                                         Image.LANCZOS)
                    img.save(path, 'JPEG', quality=80, progressive=True)
                else:
                    path.write_bytes(data)
                added += 1
            except Exception as e:  # one bad cover must not stop the sync
                failed += 1
                print(f'  cover skipped for {platform} {post_id}: {type(e).__name__}', file=sys.stderr)
    # Only prune when this run saw covers for both platforms, so a failed API
    # call never wipes the folder.
    removed = 0
    if {t[0] for t in THUMBS} >= {'tiktok', 'instagram'}:
        for f in THUMB_DIR.glob('*.jpg'):
            if f.name not in keep:
                f.unlink()
                removed += 1
    print(f'Covers: {added} new, {removed} removed, {failed} failed, '
          f'{len(list(THUMB_DIR.glob("*.jpg")))} in assets/thumbs.')


def main():
    posts, daily, failed = [], [], []
    try:
        refresh_meta_tokens()
    except urllib.error.URLError as e:
        print(f'Token store not reachable, using GitHub secrets: {e}', file=sys.stderr)
    for name, fn in (('Instagram', sync_instagram), ('Threads', sync_threads),
                     ('TikTok', sync_tiktok)):
        try:
            p, d = fn()
            posts += p
            daily += d
        except ApiError as e:
            failed.append(name)
            print(f'{name} FAILED: {e}', file=sys.stderr)

    save_thumbs()

    site_pages, site_refs = [], []
    try:
        site_pages, site_refs = sync_goatcounter()
    except ApiError as e:
        failed.append('GoatCounter')
        print(f'GoatCounter FAILED: {e}', file=sys.stderr)

    now = datetime.now(timezone.utc).isoformat()
    for p in posts:
        p['updated_at'] = now

    if not SB_KEY:
        print(f'Dry run (no SB_SECRET_KEY): {len(posts)} posts, {len(daily)} daily rows, '
              'nothing written.')
        for r in daily[:5]:
            print('  sample:', {k: v for k, v in r.items() if v is not None})
    else:
        upsert('social_posts', posts, 'platform,post_id')
        upsert('social_daily', daily, 'platform,post_id,captured_on')
        upsert('site_daily', site_pages, 'day,path')
        upsert('site_refs', site_refs, 'day,ref')
        print(f'Written: {len(posts)} posts, {len(daily)} daily rows for {TODAY}; '
              f'{len(site_pages)} site page-days, {len(site_refs)} referrer-days.')

    if failed:
        sys.exit(f'Failed: {", ".join(failed)}')


if __name__ == '__main__':
    main()
