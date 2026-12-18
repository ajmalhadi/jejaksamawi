"""Daily sync of Jejak Samawi social stats into Supabase.

Reads every post from the official APIs (Instagram, Threads; TikTok later),
then upserts:
  - public.social_posts  one row per post (metadata)
  - public.social_daily  one row per post per day (running totals that day),
                         plus account totals under post_id = '_account'

Both tables are private (RLS, no policies), so writes need the Supabase secret
key. Without SB_SECRET_KEY the script runs as a dry run: it fetches and prints
a summary but writes nothing. Tokens are never printed.

Env:
  IG_ACCESS_TOKEN       Instagram token (Meta developer app)
  IG_USER_ID            Instagram professional account id (default below)
  THREADS_ACCESS_TOKEN  Threads token
  SB_URL                Supabase URL (default: project jejaksamawi)
  SB_SECRET_KEY         Supabase secret / service_role key (write access)
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

MYT = timezone(timedelta(hours=8))
TODAY = datetime.now(MYT).date().isoformat()

SB_URL = os.environ.get('SB_URL', 'https://gukykienfnnuimflrzha.supabase.co')
SB_KEY = os.environ.get('SB_SECRET_KEY', '').strip()

IG_TOKEN = os.environ.get('IG_ACCESS_TOKEN', '').strip()
IG_USER_ID = os.environ.get('IG_USER_ID', '17841480791341149').strip()
TH_TOKEN = os.environ.get('THREADS_ACCESS_TOKEN', '').strip()

FB_GRAPH = 'https://graph.facebook.com/v24.0'
IG_GRAPH = 'https://graph.instagram.com/v24.0'
TH_GRAPH = 'https://graph.threads.net/v1.0'

MAX_POSTS = 300
CAPTION_MAX = 500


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
            msg = json.load(e).get('error', {}).get('message', '')
        except Exception:
            msg = ''
        # Never include the URL: it carries the token.
        raise ApiError(f'HTTP {e.code} on {path}: {msg}') from None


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
                  'like_count,comments_count',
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


def main():
    posts, daily, failed = [], [], []
    for name, fn in (('Instagram', sync_instagram), ('Threads', sync_threads)):
        try:
            p, d = fn()
            posts += p
            daily += d
        except ApiError as e:
            failed.append(name)
            print(f'{name} FAILED: {e}', file=sys.stderr)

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
        print(f'Written: {len(posts)} posts, {len(daily)} daily rows for {TODAY}.')

    if failed:
        sys.exit(f'Failed: {", ".join(failed)}')


if __name__ == '__main__':
    main()
