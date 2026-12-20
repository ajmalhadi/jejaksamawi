"""Back up the public Jejak Samawi tables from Supabase into backup/*.json.

Each file holds one JSON row per line, in a fixed order, so git diffs show
exactly which rows changed. Every run also queries the database, which keeps
the free Supabase project from being paused for inactivity.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

SB_URL = os.environ.get('SB_URL', 'https://gukykienfnnuimflrzha.supabase.co')
# Publishable (public, read-only) key: the same one the website uses.
SB_KEY = os.environ.get('SB_KEY', 'sb_publishable_h41g-8AFkr7OYcFJYoNgtw_6bmYIlPQ')
OUT = os.environ.get('BACKUP_DIR', 'backup')
PAGE = 1000

TABLES = {
    'nodes': 'id.asc',
    'relations': 'id.asc',
    'refs': 'id.asc',
    'node_refs': 'node_id.asc,pos.asc,ref_id.asc',
    'geo': 'id.asc',
    'sources': 'id.asc',
    'languages': 'family.asc,ord.asc',
    'lang_refs': 'id.asc',
    'lang_contacts': 'id.asc',
    'lang_traditions': 'ord.asc',
    'people_regions': 'id.asc',
    'people_groups': 'id.asc',
    'peoples': 'id.asc',
    'people_phases': 'people_id.asc,pos.asc',
    'people_links': 'id.asc',
    'people_refs': 'people_id.asc,pos.asc',
}


def get(path, method='GET', body=None):
    req = urllib.request.Request(
        f'{SB_URL}/rest/v1/{path}', method=method,
        data=body.encode() if body is not None else None,
        headers={'apikey': SB_KEY, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as res:
        return json.loads(res.read().decode())


def fetch_table(table, order):
    rows = []
    while True:
        chunk = get(f'{table}?select=*&order={order}&limit={PAGE}&offset={len(rows)}')
        rows.extend(chunk)
        if len(chunk) < PAGE:
            return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    version = get('rpc/data_version', method='POST', body='{}')
    counts = {}
    for table, order in TABLES.items():
        rows = fetch_table(table, order)
        if not rows and table != 'sources':
            sys.exit(f'Refusing to write an empty backup for {table}.')
        counts[table] = len(rows)
        with open(os.path.join(OUT, f'{table}.json'), 'w', encoding='utf-8') as f:
            f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in rows) + '\n]\n')
    with open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump({'data_version': version, 'counts': counts}, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(datetime.now(timezone.utc).isoformat(timespec='seconds'), counts)


if __name__ == '__main__':
    main()
