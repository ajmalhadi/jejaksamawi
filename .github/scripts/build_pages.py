"""Build static, crawlable pages for jejaksamawi.my from the Supabase data.

The main site (index.html) is a single interactive page that loads its data
with JavaScript. Search engines read that poorly, so this script writes plain
HTML pages that hold the same content as text:

  /pokok-induk/            hub for the family tree, with A-Z index pages
  /tokoh/<id>/             one page per tree card (figure, people, dynasty)
  /tokoh/huruf-<x>/        A-Z index of tree cards
  /peta-induk/             countries on the map, one page per country
  /peta-induk/<country>/
  /evolusi-bahasa/         language families, one page per language
  /bahasa/<id>/
  /sungai-bangsa/          peoples by world region, one page per people
  /bangsa/<id>/
  /rujukan/                every source work, grouped by type
  sitemap.xml

Every page links back to the interactive view on the main page.
Output is deterministic (no build timestamps in pages), so a rebuild only
changes files whose data changed.

Usage:
  python .github/scripts/build_pages.py              # read live data from Supabase
  python .github/scripts/build_pages.py --data DIR   # read DIR/<table>.json instead
  python .github/scripts/build_pages.py --out DIR    # write somewhere other than the repo root
"""
import argparse
import html
import json
import os
import re
import shutil
import sys
import unicodedata
import urllib.request
from collections import defaultdict, OrderedDict

SB_URL = os.environ.get('SB_URL', 'https://gukykienfnnuimflrzha.supabase.co')
# Publishable (public, read-only) key: the same one the website uses.
SB_KEY = os.environ.get('SB_KEY', 'sb_publishable_h41g-8AFkr7OYcFJYoNgtw_6bmYIlPQ')
SITE = 'https://jejaksamawi.my'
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
    'people_regions': 'id.asc',
    'people_groups': 'id.asc',
    'peoples': 'id.asc',
    'people_phases': 'people_id.asc,pos.asc',
    'people_links': 'id.asc',
}
# Tables the pages can be built without (sections are skipped when missing).
OPTIONAL = {'people_regions', 'people_groups', 'peoples', 'people_phases', 'people_links',
            'languages', 'lang_refs', 'lang_contacts'}

# Folders this script owns. They are deleted and rewritten on every run.
OWNED_DIRS = ['tokoh', 'bahasa', 'bangsa', 'pokok-induk', 'peta-induk', 'evolusi-bahasa',
              'sungai-bangsa', 'rujukan']
# Static pages of the main site that stay in the sitemap.
EXTRA_URLS = ['/', '/privasi/', '/terma/']


# ---------------------------------------------------------------- data loading

def sb_get(path):
    req = urllib.request.Request(f'{SB_URL}/rest/v1/{path}', headers={'apikey': SB_KEY})
    with urllib.request.urlopen(req, timeout=60) as res:
        return json.loads(res.read().decode())


def load_remote(table, order):
    rows = []
    while True:
        chunk = sb_get(f'{table}?select=*&order={order}&limit={PAGE}&offset={len(rows)}')
        rows.extend(chunk)
        if len(chunk) < PAGE:
            return rows


def load_local(data_dir, table):
    path = os.path.join(data_dir, table + '.json')
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def load_all(data_dir):
    t = {}
    for table, order in TABLES.items():
        try:
            rows = load_local(data_dir, table) if data_dir else load_remote(table, order)
        except Exception as err:  # noqa: BLE001 - report and decide below
            # Live reads must all succeed: a skipped section would delete its pages.
            if table in OPTIONAL and data_dir:
                print(f'  {table}: not loaded ({err}), section skipped', file=sys.stderr)
                rows = None
            else:
                raise
        if rows is None and table not in OPTIONAL:
            raise SystemExit(f'Missing required table {table}')
        t[table] = rows or []
        print(f'  {table}: {len(t[table])} rows')
    if len(t['nodes']) < 1000:
        raise SystemExit(f'Only {len(t["nodes"])} nodes loaded; refusing to rebuild pages')
    return t


# ---------------------------------------------------------------- helpers

def esc(s):
    return html.escape('' if s is None else str(s), quote=True)


def slugify(s):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s or 'lain'


def first_letter(name):
    s = unicodedata.normalize('NFKD', name or '')
    for c in s:
        if unicodedata.combining(c):
            continue
        if c.isascii() and c.isalpha():
            return c.lower()
        if c.isalpha():
            return '0'
    return '0'


def sort_key(name):
    s = unicodedata.normalize('NFKD', name or '')
    s = ''.join(c for c in s if not unicodedata.combining(c) and (c.isalnum() or c == ' '))
    return s.lower().strip()


def fmt(n):
    return f'{n:,}'.replace(',', '.')


def clip(text, n=155):
    text = re.sub(r'\s+', ' ', text or '').strip()
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(' ', 1)[0].rstrip(',;:·-')
    return cut + '…'


def year_text(y):
    if y is None:
        return ''
    y = int(y)
    if y >= 2026:
        return 'kini'
    if y < 0:
        return f'{-y:,} SM'.replace(',', '.') if -y >= 10000 else f'{-y} SM'
    return f'{y} M'


def span_text(y0, y1):
    a, b = year_text(y0), year_text(y1)
    if a and b:
        return f'{a} – {b}'
    return a or b


SRC_LABEL = {
    'q': ('Disebut nama dalam al-Quran', 'q'),
    'h': ('Hadis / sirah / rekod sejarah', 'h'),
    't': ('Riwayat / kitab nasab / Bible', 't'),
    'l': ('Legenda / hikayat', 'l'),
    'p': ('Prasejarah / arkeologi', 'p'),
    'b': ('Bangsa (bukan nasab)', 'b'),
}

CATEGORY_LABEL = OrderedDict([
    ('primer', 'Nas dan sumber primer'),
    ('klasik_islam', 'Karya klasik Islam'),
    ('sejarah_kuno', 'Teks dan rekod sejarah kuno'),
    ('ensiklopedia', 'Ensiklopedia ilmiah'),
    ('akademik', 'Kajian akademik'),
    ('lokasi_arkeologi', 'Lokasi dan tapak arkeologi'),
    ('lain', 'Lain-lain'),
])

LINK_TYPE_LABEL = {
    'serap': 'Diserap ke dalam',
    'pecah': 'Bercabang kepada',
    'gabung': 'Bergabung dengan',
    'bahasa': 'Peralihan bahasa',
    'pewaris': 'Diwarisi oleh',
    'dakwaan': 'Dikaitkan oleh',
}

CONTACT_LABEL = {'script': 'tulisan', 'loan': 'kata pinjaman', 'shift': 'peralihan bahasa',
                 'translation': 'terjemahan'}


# ---------------------------------------------------------------- page shell

CSS_HREF = '/assets/halaman.css'

NAV = [
    ('/pokok-induk/', 'Pokok Induk'),
    ('/sungai-bangsa/', 'Jadual Bangsa'),
    ('/evolusi-bahasa/', 'Evolusi Bahasa'),
    ('/peta-induk/', 'Peta'),
    ('/rujukan/', 'Rujukan'),
]


def page(path, title, description, body, crumbs, app_link, app_label, section=None, og_type='article'):
    """Wrap page body in the shared layout. crumbs: list of (url, name), last is this page."""
    url = SITE + path
    crumb_ld = {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': SITE + u}
            for i, (u, name) in enumerate([('/', 'Jejak Samawi')] + crumbs)
        ],
    }
    nav = ''.join(
        f'<a href="{u}"{" aria-current=\"page\"" if section == u else ""}>{esc(n)}</a>' for u, n in NAV)
    crumb_html = ' <span aria-hidden="true">›</span> '.join(
        [f'<a href="/">Jejak Samawi</a>'] +
        [f'<a href="{u}">{esc(n)}</a>' for u, n in crumbs[:-1]] +
        [f'<span>{esc(crumbs[-1][1])}</span>'])
    return f'''<!DOCTYPE html>
<html lang="ms">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#141A22">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Jejak Samawi">
<meta property="og:locale" content="ms_MY">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Amiri:wght@400;700&display=swap">
<link rel="stylesheet" href="{CSS_HREF}">
<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>
<script data-goatcounter="https://jejaksamawi.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>
<header class="top"><div class="in">
<a class="brand" href="/">Jejak <i>Samawi</i></a>
<nav aria-label="Bahagian">{nav}</nav>
</div></header>
<main class="in">
<p class="crumbs">{crumb_html}</p>
{body}
<p class="cta"><a class="btn" href="{app_link}">{esc(app_label)}</a></p>
</main>
<footer class="foot"><div class="in">© 2026 Ajmal Hadi Has-Yun · Hak Cipta Terpelihara <a href="https://www.instagram.com/jejaksamawi/" rel="noopener">@jejaksamawi</a> · Dibangunkan oleh <a href="https://www.instagram.com/ajmalowski/" rel="noopener">@ajmalowski</a> dan <a href="https://www.instagram.com/_rusydan/" rel="noopener">@_rusydan</a> · <a href="/privasi/">Dasar Privasi</a> · <a href="/terma/">Terma Perkhidmatan</a></div></footer>
</body>
</html>
'''


def link_list(items, cls='links'):
    """items: list of (url, label, small) -> <ul>."""
    if not items:
        return ''
    lis = ''.join(
        f'<li><a href="{u}">{esc(t)}</a>{f" <small>{esc(s)}</small>" if s else ""}</li>' for u, t, s in items)
    return f'<ul class="{cls}">{lis}</ul>'


def dl(rows):
    rows = [(k, v) for k, v in rows if v]
    if not rows:
        return ''
    return '<dl class="facts">' + ''.join(f'<dt>{esc(k)}</dt><dd>{v}</dd>' for k, v in rows) + '</dl>'


# ---------------------------------------------------------------- tree model

class Tree:
    def __init__(self, t):
        self.ref_text = {r['id']: r.get('citation') for r in t['refs']}
        self.ref_source = {r['id']: r.get('source_id') for r in t['refs']}
        self.geo = {g['id']: g for g in t['geo']}
        refs_of = defaultdict(list)
        for r in sorted(t['node_refs'], key=lambda r: (r['node_id'], r.get('pos') or 0, r['ref_id'])):
            refs_of[r['node_id']].append(r['ref_id'])
        self.nodes = []
        self.by = {}
        for r in sorted(t['nodes'], key=lambda r: (r.get('ord') is None, r.get('ord') or 0, r['id'])):
            p = {k: v for k, v in r.items() if k not in ('extra',)}
            extra = r.get('extra') or {}
            for k, v in extra.items():
                p.setdefault(k, v)
            p['refs'] = refs_of.get(r['id'], [])
            p['notes'] = p.get('notes') or []
            self.nodes.append(p)
            self.by[p['id']] = p
        self.kids = defaultdict(list)
        for p in self.nodes:
            up = p.get('parent') or p.get('side')
            if up:
                self.kids[up].append(p['id'])
        self.spouse, self.mother, self.father = {}, {}, {}
        self.marry, self.blink = defaultdict(list), defaultdict(list)
        self.myth, self.myth_label = {}, {}
        self.succeed = {}
        for r in sorted(t['relations'], key=lambda r: r['id']):
            f, to, ty = r['from_id'], r['to_id'], r['type']
            if ty == 'spouse':
                self.spouse[f] = to
            elif ty == 'mother':
                self.mother[to] = f
            elif ty == 'father':
                self.father[to] = f
            elif ty == 'marry':
                self.marry[f].append(to)
                self.marry[to].append(f)
            elif ty == 'blink':
                self.blink[f].append(to)
                self.blink[to].append(f)
            elif ty == 'mythparent':
                self.myth[to] = f
                if r.get('extra'):
                    self.myth_label[to] = r['extra']
            elif ty == 'succeed':
                e = r.get('extra') or {}
                self.succeed[to] = (f, e.get('title') or '', e.get('note') or '', e.get('refs') or [])
        for p in self.nodes:
            s = p.get('succeed_start')
            if isinstance(s, dict):
                self.succeed[p['id']] = ('', s.get('title') or '', s.get('note') or '', s.get('refs') or [])
        self.name_count = defaultdict(int)
        for p in self.nodes:
            alt = p.get('alt') or ''
            nm = f'{p["n"]} ({alt})' if alt and alt != p['n'] and len(alt) < 40 and '·' not in alt else p['n']
            self.name_count[nm] += 1
        self.next_ruler = defaultdict(list)
        for k, v in self.succeed.items():
            if v[0]:
                self.next_ruler[v[0]].append(k)

    def url(self, nid):
        return f'/tokoh/{nid}/'

    def a(self, nid):
        p = self.by.get(nid)
        if not p:
            return ''
        return f'<a href="{self.url(nid)}">{esc(p["n"])}</a>'

    def links(self, ids):
        return ', '.join(x for x in (self.a(i) for i in ids if i in self.by) if x)

    def parent_label(self, p):
        """Same wording the interactive card uses for the link up the tree."""
        up = p.get('parent') or p.get('side')
        par = self.by.get(up) or {}
        if p.get('src') == 'p':
            return 'Kumpulan' if par.get('src') == 'p' else 'Diletakkan di bawah'
        if p.get('side'):
            return 'Dikaitkan dengan'
        if p.get('under'):
            return 'Diletakkan di bawah'
        if p.get('seq') and par.get('grp'):
            return 'Raja sebelumnya (senarai raja, bukan bapa)'
        if p.get('grp') and p.get('succ') and par.get('grp'):
            return 'Dinasti sebelumnya (bukan keturunan)'
        if par.get('grp'):
            return 'Kumpulan'
        if p.get('bangsa'):
            return 'Bangsa / asal'
        if p.get('gap'):
            return 'Dinasti sebelumnya di kota ini (selepas jeda)'
        if p.get('succ'):
            return 'Pemerintah sebelumnya (bukan bapa)'
        if p.get('seq'):
            return 'Raja sebelumnya (senarai raja, bukan bapa)'
        if p.get('far'):
            return 'Leluhur (jauh)'
        if p.get('mum'):
            return 'Ibu'
        return 'Bapa'

    def places(self, p):
        g = self.geo.get(p.get('gs')) if p.get('gs') is not None else None
        pins = (g or {}).get('pins') or []
        seen, out = set(), []
        for pin in pins:
            label = pin.get('place') or pin.get('label') or ''
            country = pin.get('country') or ''
            text = label if not country or country == label else f'{label}, {country}'
            if text and text not in seen:
                seen.add(text)
                out.append(text)
        return out, (g or {}).get('note'), pins

    def countries(self, p):
        _, _, pins = self.places(p)
        return sorted({pin['country'] for pin in pins if pin.get('country')})

    def title_name(self, p):
        """Name for the <title>, made unique when several cards share a name."""
        name = p['n']
        alt = p.get('alt') or ''
        if alt and alt != name and len(alt) < 40 and '·' not in alt:
            name = f'{name} ({alt})'
        if self.name_count[name] > 1:
            yr = self.year(p)
            up = self.by.get(p.get('parent') or p.get('side'))
            if up:
                name = f'{name}, cabang {up["n"]}'
            elif yr and len(yr) <= 30:
                name = f'{name}, {yr}'
        return name

    def year(self, p):
        if p.get('yr'):
            return p['yr'].replace('(SKL)', 'menurut Senarai Raja Sumeria')
        return p.get('era') or ''


# ---------------------------------------------------------------- tree pages

def figure_page(tree, p):
    nid = p['id']
    up = p.get('parent') or p.get('side')
    kids = [tree.by[k] for k in tree.kids.get(nid, [])]
    a = tree.a
    rows = []
    if up and up in tree.by:
        rows.append((tree.parent_label(p), a(up)))
    if nid in tree.father:
        rows.append(('Bapa', a(tree.father[nid])))
    if p.get('mum') and up and not p.get('nodad'):
        for k, v in tree.spouse.items():
            if v == up and k in tree.by:
                rows.append(('Bapa', a(k)))
    if nid in tree.mother:
        rows.append(('Ibu', a(tree.mother[nid])))
    if nid in tree.myth:
        lab = tree.myth_label.get(nid)
        rows.append((lab[0] if lab else 'Leluhur menurut mitos / tradisi', a(tree.myth[nid])))
    myth_kids = [k for k, v in tree.myth.items() if v == nid]
    if myth_kids:
        lab = next((tree.myth_label[k] for k in myth_kids if k in tree.myth_label), None)
        rows.append((lab[1] if lab else 'Keturunan menurut mitos / tradisi', tree.links(myth_kids)))
    s = tree.succeed.get(nid)
    if s:
        pos = esc(s[1]) + (f'<br><small>{esc(s[2])}</small>' if s[2] else '')
        rows.append(('Kedudukan', pos))
        if s[0] in tree.by:
            rows.append(('Didahului oleh', a(s[0])))
    if tree.next_ruler.get(nid):
        rows.append(('Digantikan oleh', tree.links(tree.next_ruler[nid])))
    spouses = [k['id'] for k in kids if tree.spouse.get(k['id']) == nid]
    if spouses:
        rows.append(('Pasangan', tree.links(spouses)))
    if tree.marry.get(nid):
        rows.append(('Perkahwinan (antara cabang)', tree.links(tree.marry[nid])))
    father_kids = [k for k, v in tree.father.items() if v == nid]
    if father_kids:
        rows.append(('Anak (dalam cabang ibu)', tree.links(father_kids)))
    plain = [k['id'] for k in kids if tree.spouse.get(k['id']) != nid
             and not k.get('seq') and not k.get('gap') and not k.get('succ')]
    if plain:
        rows.append(('Anak / berkaitan', tree.links(plain)))
    for key, label in (('gap', 'Dinasti seterusnya di kota ini (selepas jeda)'),
                       ('succ', 'Pemerintah berikutnya (bukan anak)'),
                       ('seq', 'Raja berikutnya (senarai raja)')):
        ids = [k['id'] for k in kids if k.get(key)]
        if ids:
            rows.append((label, tree.links(ids)))
    if tree.blink.get(nid):
        rows.append(('Pautan bangsa / kisah', tree.links(tree.blink[nid])))
    if p.get('qref'):
        rows.append(('Dalam al-Quran', esc(p['qref'])))
    if p.get('age'):
        rows.append(('Umur', esc(p['age'])))

    places, geonote, _ = tree.places(p)
    yr = tree.year(p)
    badge = SRC_LABEL.get(p.get('src'))
    tags = []
    if badge:
        tags.append(f'<span class="tag t-{badge[1]}">{esc(badge[0])}</span>')
    if p.get('prophet') in ('y', 'd'):
        tags.append('<span class="tag t-q">Nabi / rasul</span>')
    if p.get('era') and p.get('yr'):
        tags.append(f'<span class="tag">{esc(p["era"])}</span>')

    head = f'<h1>{esc(p["n"])}' + (f' <span class="ar" lang="ar" dir="rtl">{esc(p["ar"])}</span>' if p.get('ar') else '') + '</h1>'
    sub = []
    if p.get('alt') and p['alt'] != p['n']:
        sub.append(f'<p class="alt">Juga dikenali: {esc(p["alt"])}</p>')
    if yr:
        sub.append(f'<p class="yr"><b>Tahun / tempoh:</b> {esc(yr)}' +
                   (f' <small>({esc(p["yrsrc"])})</small>' if p.get('yrsrc') else '') + '</p>')
    body = [head, *sub, f'<p class="tags">{"".join(tags)}</p>' if tags else '', dl(rows)]
    if p['notes']:
        body.append('<h2>Catatan</h2>' + ''.join(f'<p>{esc(n)}</p>' for n in p['notes']))
    if p.get('dis'):
        body.append(f'<div class="dis"><b>Perbezaan pandangan.</b> {esc(p["dis"])}</div>')
    views = p.get('views')
    if isinstance(views, dict) and views:
        body.append('<h2>Pandangan tiga tradisi dan kajian</h2>' + ''.join(
            f'<div class="view"><h3>{esc(k)}</h3><p>{esc(v)}</p></div>' for k, v in views.items()))
    if places or p.get('places'):
        lst = ''.join(f'<li>{esc(x)}</li>' for x in places)
        lst += ''.join(f'<li>{esc(x)}</li>' for x in (p.get('places') or []) if x not in places)
        body.append(f'<h2>Tempat</h2><ul class="plain">{lst}</ul>' + (f'<p class="muted">{esc(geonote)}</p>' if geonote else ''))
        cs = tree.countries(p)
        if cs:
            body.append('<p class="muted">Lihat juga: ' + ', '.join(
                f'<a href="/peta-induk/{slugify(c)}/">tokoh lain di {esc(c)}</a>' for c in cs) + '</p>')
    refs = [tree.ref_text.get(i) for i in p['refs'] if tree.ref_text.get(i)]
    if refs:
        body.append('<h2>Rujukan</h2><ol class="refs">' + ''.join(f'<li>{esc(r)}</li>' for r in refs) + '</ol>')

    title = f'{tree.title_name(p)} · Pokok Induk · Jejak Samawi'
    lead = p['notes'][0] if p['notes'] else ''
    desc_bits = [p['n'] + (f' ({p["ar"]})' if p.get('ar') else '')]
    if yr:
        desc_bits.append(yr)
    desc = clip('. '.join(desc_bits) + '. ' + (lead or 'Kad bersumber dalam Pokok Induk Jejak Samawi, salasilah tradisi samawi.'))
    return page(tree.url(p['id']), title, desc, '\n'.join(b for b in body if b),
                [('/pokok-induk/', 'Pokok Induk'), (tree.url(nid), p['n'])],
                f'/#{nid}', 'Buka kad ini dalam pokok interaktif', '/pokok-induk/')


LETTERS = [chr(c) for c in range(ord('a'), ord('z') + 1)] + ['0']


def letter_name(x):
    return 'Lain-lain' if x == '0' else x.upper()


def letter_nav(current=None):
    return '<p class="az">' + ' '.join(
        (f'<b>{letter_name(x)}</b>' if x == current else f'<a href="/tokoh/huruf-{x}/">{letter_name(x)}</a>')
        for x in LETTERS) + '</p>'


def tree_pages(tree, write):
    by_letter = defaultdict(list)
    for p in tree.nodes:
        write(tree.url(p['id']), figure_page(tree, p))
        by_letter[first_letter(p['n'])].append(p)
    for x in LETTERS:
        items = sorted(by_letter.get(x, []), key=lambda p: (sort_key(p['n']), p['id']))
        lis = [(tree.url(p['id']), p['n'], tree.year(p)) for p in items]
        body = (f'<h1>Indeks tokoh: {letter_name(x)}</h1>'
                f'<p>{len(items)} kad dalam Pokok Induk bermula dengan huruf {letter_name(x)}.</p>'
                + letter_nav(x) + link_list(lis, 'links cols'))
        write(f'/tokoh/huruf-{x}/', page(
            f'/tokoh/huruf-{x}/', f'Indeks tokoh {letter_name(x)} · Pokok Induk · Jejak Samawi',
            f'Senarai {len(items)} tokoh, bangsa dan dinasti dalam Pokok Induk Jejak Samawi bermula dengan huruf {letter_name(x)}, setiap satu dengan kad bersumber.',
            body, [('/pokok-induk/', 'Pokok Induk'), (f'/tokoh/huruf-{x}/', f'Indeks {letter_name(x)}')],
            '/#pokok', 'Buka pokok interaktif', '/pokok-induk/'))
    # Hub.
    quran = [p for p in tree.nodes if p.get('src') == 'q']
    prophets = [p for p in tree.nodes if p.get('prophet') in ('y', 'd')]
    counts = defaultdict(int)
    for p in tree.nodes:
        counts[p.get('src')] += 1
    stats = ''.join(f'<li><b>{fmt(counts.get(k, 0))}</b> {esc(v[0].lower())}</li>' for k, v in SRC_LABEL.items())
    body = (
        '<h1>Pokok Induk</h1>'
        '<p class="lead">Pokok salasilah tradisi samawi, dari Adam hingga hari ini: para nabi dan rasul, '
        'keturunan mereka, bangsa-bangsa purba, serta raja dan dinasti yang menyusul. Setiap nama mempunyai '
        'kad sendiri dengan tarikh, tempat, perbezaan pandangan dan rujukan.</p>'
        f'<p>Pokok ini kini memuatkan <b>{fmt(len(tree.nodes))}</b> kad:</p><ul class="stats">{stats}</ul>'
    )
    if prophets:
        body += '<h2>Para nabi dan rasul</h2>' + link_list(
            [(tree.url(p['id']), p['n'], p.get('ar') or '') for p in prophets], 'links cols')
    if quran:
        body += '<h2>Nama yang disebut dalam al-Quran</h2>' + link_list(
            [(tree.url(p['id']), p['n'], p.get('ar') or '') for p in quran], 'links cols')
    body += '<h2>Indeks A hingga Z</h2><p>Semua kad dalam Pokok Induk, disusun mengikut abjad.</p>' + letter_nav()
    write('/pokok-induk/', page(
        '/pokok-induk/', 'Pokok Induk: salasilah nabi dan tradisi samawi · Jejak Samawi',
        clip(f'Pokok salasilah interaktif tradisi samawi dari Adam hingga hari ini: {len(tree.nodes)} kad tokoh, '
             'nabi, bangsa dan dinasti, setiap satu dengan tarikh, tempat dan rujukan.'),
        body, [('/pokok-induk/', 'Pokok Induk')], '/#pokok', 'Buka pokok interaktif', '/pokok-induk/',
        og_type='website'))


def map_pages(tree, write):
    by_country = defaultdict(list)
    for p in tree.nodes:
        for c in tree.countries(p):
            by_country[c].append(p)
    slugs = {}
    for c in sorted(by_country, key=sort_key):
        slugs.setdefault(slugify(c), c)
    rows = []
    for slug, c in slugs.items():
        items = sorted(by_country[c], key=lambda p: (sort_key(p['n']), p['id']))
        path = f'/peta-induk/{slug}/'
        rows.append((path, c, f'{len(items)} kad'))
        lis = [(tree.url(p['id']), p['n'], tree.year(p)) for p in items]
        body = (f'<h1>Tokoh dan bangsa di {esc(c)}</h1>'
                f'<p>{len(items)} kad dalam Pokok Induk dikaitkan dengan {esc(c)} pada peta, '
                'sama ada melalui tapak khusus, ibu kota atau kawasan negara.</p>' + link_list(lis, 'links cols'))
        write(path, page(
            path, f'Tokoh sejarah di {c} · Peta Induk · Jejak Samawi',
            clip(f'{len(items)} tokoh, nabi, bangsa dan dinasti yang dikaitkan dengan {c} dalam Peta Induk Jejak Samawi, setiap satu dengan kad bersumber.'),
            body, [('/peta-induk/', 'Peta Induk'), (path, c)], '/#peta', 'Buka glob 3D interaktif', '/peta-induk/'))
    body = ('<h1>Peta Induk</h1>'
            '<p class="lead">Semua lokasi daripada kad Pokok Induk, dikumpul mengikut negara moden. '
            'Pilih negara untuk melihat tokoh, bangsa dan dinasti yang dikaitkan dengannya. '
            'Mengikut ketetapan Jejak Samawi, Baitulmaqdis dan wilayah Israel ditunjukkan dan dinamakan sebagai Palestin.</p>'
            f'<p>{len(slugs)} negara.</p>' + link_list(rows, 'links cols'))
    write('/peta-induk/', page(
        '/peta-induk/', 'Peta Induk: peta tokoh dan tamadun samawi · Jejak Samawi',
        clip(f'Peta tokoh, nabi, bangsa dan dinasti tradisi samawi mengikut {len(slugs)} negara moden, dengan glob 3D interaktif.'),
        body, [('/peta-induk/', 'Peta Induk')], '/#peta', 'Buka glob 3D interaktif', '/peta-induk/',
        og_type='website'))


# ---------------------------------------------------------------- languages

def language_pages(t, tree, write):
    langs = t['languages']
    if not langs:
        return False
    by = {l['id']: l for l in langs}
    ref_text = {r['id']: r.get('citation') for r in t['lang_refs']}
    kids = defaultdict(list)
    for l in sorted(langs, key=lambda l: (l.get('ord') or 0, l['id'])):
        if l.get('parent_id') in by:
            kids[l['parent_id']].append(l)
    contacts = defaultdict(list)
    for c in t['lang_contacts']:
        contacts[c['from_id']].append(('ke', c))
        contacts[c['to_id']].append(('dari', c))

    def url(lid):
        return f'/bahasa/{lid}/'

    def a(lid):
        return f'<a href="{url(lid)}">{esc(by[lid]["name"])}</a>' if lid in by else ''

    def chain(l):
        out, seen = [], set()
        cur = by.get(l.get('parent_id'))
        while cur and cur['id'] not in seen:
            seen.add(cur['id'])
            out.append(cur)
            cur = by.get(cur.get('parent_id'))
        return list(reversed(out))

    roots = [l for l in langs if not l.get('parent_id') or l['parent_id'] not in by]
    root_of = {}
    for l in langs:
        c = chain(l)
        root_of[l['id']] = (c[0] if c else l)

    for l in langs:
        lid = l['id']
        anc = chain(l)
        rows = []
        if anc:
            rows.append(('Salasilah bahasa', ' › '.join(a(x['id']) for x in anc)))
        if l.get('native'):
            rows.append(('Nama asli', esc(l['native'])))
        yl = l.get('year_label') or span_text(l.get('y0'), l.get('y1'))
        if yl:
            rows.append(('Tempoh', esc(yl)))
        if l.get('place'):
            rows.append(('Kawasan', esc(l['place'])))
        if l.get('status'):
            rows.append(('Status', esc(l['status'])))
        if l.get('script'):
            rows.append(('Tulisan', esc(l['script'])))
        if l.get('speakers'):
            rows.append(('Penutur', esc(l['speakers'])))
        if kids.get(lid):
            rows.append(('Cabang / keturunan', ', '.join(a(k['id']) for k in kids[lid])))
        for direction, c in contacts.get(lid, []):
            other = c['to_id'] if direction == 'ke' else c['from_id']
            kinds = ', '.join(CONTACT_LABEL.get(x, x) for x in (c.get('types') or []))
            lab = f'Sentuhan {"ke" if direction == "ke" else "daripada"} bahasa lain'
            rows.append((lab, a(other) + (f' <small>({esc(kinds)})</small>' if kinds else '') +
                         (f'<br><small>{esc(c["note"])}</small>' if c.get('note') else '')))
        tok = []
        for x in (l.get('tokoh') or []):
            tid = x[0] if isinstance(x, list) else x
            if tid in tree.by:
                tok.append(tree.a(tid))
        if tok:
            rows.append(('Dalam Pokok Induk', ', '.join(tok)))
        tags = []
        if l.get('dead'):
            tags.append('<span class="tag">Bahasa mati</span>')
        if l.get('liturgical'):
            tags.append('<span class="tag">Bahasa liturgi</span>')
        if l.get('disputed'):
            tags.append('<span class="tag t-l">Pengelasan dipertikaikan</span>')
        body = [f'<h1>{esc(l["name"])}</h1>',
                f'<p class="alt">Keluarga bahasa: {a(root_of[lid]["id"]) if root_of[lid]["id"] != lid else esc(l["name"])}</p>',
                f'<p class="tags">{"".join(tags)}</p>' if tags else '', dl(rows)]
        notes = l.get('notes') or []
        if notes:
            body.append('<h2>Catatan</h2>' + ''.join(f'<p>{esc(n)}</p>' for n in notes))
        geo = l.get('geo') or []
        places = []
        for g in geo:
            txt = g.get('place') or g.get('label') or ''
            if g.get('country') and g.get('country') != txt:
                txt = f'{txt}, {g["country"]}'
            if txt and txt not in places:
                places.append(txt)
        if places:
            body.append('<h2>Peta kawasan bahasa</h2><ul class="plain">' + ''.join(f'<li>{esc(x)}</li>' for x in places) + '</ul>'
                        + (f'<p class="muted">{esc(l["geonote"])}</p>' if l.get('geonote') else ''))
        refs = [ref_text.get(i) for i in (l.get('refs') or []) if ref_text.get(i)]
        if refs:
            body.append('<h2>Rujukan</h2><ol class="refs">' + ''.join(f'<li>{esc(r)}</li>' for r in refs) + '</ol>')
        fam = root_of[lid]['name']
        title = f'Bahasa {l["name"]} · Evolusi Bahasa · Jejak Samawi' if not l['name'].lower().startswith('bahasa') else f'{l["name"]} · Evolusi Bahasa · Jejak Samawi'
        desc = clip(f'{l["name"]}: ' + (f'{yl}. ' if yl else '') + f'Keluarga {fam}. ' + (notes[0] if notes else ''))
        write(url(lid), page(url(lid), title, desc, '\n'.join(b for b in body if b),
                             [('/evolusi-bahasa/', 'Evolusi Bahasa'), (url(lid), l['name'])],
                             '/#bahasa', 'Buka model 3D Evolusi Bahasa', '/evolusi-bahasa/'))

    def tree_html(l, depth=0):
        ks = kids.get(l['id'], [])
        inner = ''.join(tree_html(k, depth + 1) for k in ks)
        yl = span_text(l.get('y0'), l.get('y1'))
        return (f'<li><a href="{url(l["id"])}">{esc(l["name"])}</a>' + (f' <small>{esc(yl)}</small>' if yl else '') +
                (f'<ul>{inner}</ul>' if inner else '') + '</li>')

    fams = sorted(roots, key=lambda l: (l.get('ord') or 0, l['name']))
    body = ('<h1>Evolusi Bahasa</h1>'
            '<p class="lead">Keluarga bahasa dunia, dari bahasa induk purba hingga bahasa yang dituturkan hari ini. '
            'Setiap bahasa mempunyai halaman dengan tempoh, kawasan, salasilah, sentuhan dengan bahasa lain dan rujukan.</p>'
            f'<p>{len(langs)} bahasa dan kumpulan dalam {len(fams)} keluarga.</p>')
    for f in fams:
        body += f'<h2>{esc(f["name"])}</h2><ul class="ltree">{tree_html(f)}</ul>'
    write('/evolusi-bahasa/', page(
        '/evolusi-bahasa/', 'Evolusi Bahasa: salasilah keluarga bahasa dunia · Jejak Samawi',
        clip(f'Salasilah {len(langs)} bahasa dalam keluarga ' + ', '.join(f['name'] for f in fams) +
             ', dengan tempoh, kawasan dan rujukan.'),
        body, [('/evolusi-bahasa/', 'Evolusi Bahasa')], '/#bahasa', 'Buka model 3D Evolusi Bahasa',
        '/evolusi-bahasa/', og_type='website'))
    return True


# ---------------------------------------------------------------- peoples

def people_pages(t, tree, write):
    peoples = t['peoples']
    if not peoples:
        return False
    regions = {r['id']: r for r in t['people_regions']}
    groups = {g['id']: g for g in t['people_groups']}
    by = {p['id']: p for p in peoples}
    phases = defaultdict(list)
    for ph in sorted(t['people_phases'], key=lambda x: (x['people_id'], x.get('pos') or 0)):
        phases[ph['people_id']].append(ph)
    links = defaultdict(list)
    for ln in sorted(t['people_links'], key=lambda x: x['id']):
        links[ln['from_id']].append(('out', ln))
        links[ln['to_id']].append(('in', ln))

    def url(pid):
        return f'/bangsa/{pid}/'

    def a(pid):
        return f'<a href="{url(pid)}">{esc(by[pid]["name"])}</a>' if pid in by else ''

    for p in peoples:
        pid = p['id']
        g = groups.get(p.get('group_id')) or {}
        r = regions.get(g.get('region_id')) or {}
        phs = phases.get(pid, [])
        y0 = min((x['y0'] for x in phs if x.get('y0') is not None), default=None)
        y1 = max((x['y1'] for x in phs if x.get('y1') is not None), default=None)
        rows = [('Wilayah', esc(' › '.join(x for x in (r.get('name'), g.get('name')) if x))),
                ('Tempoh', esc(span_text(y0, y1)))]
        tok = [tree.a(x) for x in (p.get('tokoh') or []) if x in tree.by]
        if tok:
            rows.append(('Dalam Pokok Induk', ', '.join(tok)))
        for direction, ln in links.get(pid, []):
            other = ln['to_id'] if direction == 'out' else ln['from_id']
            lab = LINK_TYPE_LABEL.get(ln.get('type'), 'Hubungan')
            if direction == 'in':
                lab = 'Hubungan daripada'
            rows.append((lab, a(other) + (f' <small>({esc(year_text(ln.get("year")))})</small>' if ln.get('year') is not None else '') +
                         (f'<br><small>{esc(ln["note"])}</small>' if ln.get('note') else '')))
        body = [f'<h1>{esc(p["name"])}</h1>', dl(rows)]
        if phs:
            body.append('<h2>Peringkat nama dan bahasa</h2><ol class="phases">' + ''.join(
                f'<li><b>{esc(x["name"])}</b> <small>{esc(span_text(x.get("y0"), x.get("y1")))}'
                f'{" · tarikh anggaran" if x.get("fuzzy") else ""}</small></li>' for x in phs) + '</ol>')
        for key, label in (('note', 'Catatan'), ('ending', 'Bagaimana ia berakhir'), ('today', 'Hari ini')):
            if p.get(key):
                body.append(f'<h2>{label}</h2><p>{esc(p[key])}</p>')
        if p.get('sources'):
            body.append('<h2>Rujukan</h2><ol class="refs">' + ''.join(f'<li>{esc(s)}</li>' for s in p['sources']) + '</ol>')
        desc = clip(f'Bangsa {p["name"]} ({span_text(y0, y1)}), {g.get("name") or r.get("name") or ""}. ' + (p.get('note') or ''))
        write(url(pid), page(url(pid), f'Bangsa {p["name"]} · Sungai Bangsa · Jejak Samawi', desc,
                             '\n'.join(b for b in body if b),
                             [('/sungai-bangsa/', 'Jadual Bangsa'), (url(pid), p['name'])],
                             '/#bangsa', 'Buka Sungai Bangsa interaktif', '/sungai-bangsa/'))

    body = ('<h1>Jadual Bangsa: Sungai Bangsa</h1>'
            '<p class="lead">Bangsa-bangsa dunia dari zaman purba hingga kini, disusun mengikut wilayah. '
            'Setiap bangsa mempunyai halaman dengan peringkat nama dan bahasanya, bagaimana ia bermula dan berakhir, '
            'hubungannya dengan bangsa lain dan rujukan.</p>'
            f'<p>{len(peoples)} bangsa.</p>')
    for r in sorted(regions.values(), key=lambda x: (x.get('ord') or 0, x['id'])):
        gs = sorted((g for g in groups.values() if g.get('region_id') == r['id']), key=lambda x: (x.get('ord') or 0, x['id']))
        if not any(p.get('group_id') == g['id'] for g in gs for p in peoples):
            continue
        body += f'<h2>{esc(r["name"])}</h2>'
        for g in gs:
            ps = sorted((p for p in peoples if p.get('group_id') == g['id']), key=lambda x: (x.get('ord') or 0, x['id']))
            if not ps:
                continue
            items = []
            for p in ps:
                phs = phases.get(p['id'], [])
                y0 = min((x['y0'] for x in phs if x.get('y0') is not None), default=None)
                y1 = max((x['y1'] for x in phs if x.get('y1') is not None), default=None)
                items.append((url(p['id']), p['name'], span_text(y0, y1)))
            body += f'<h3>{esc(g["name"])}</h3>' + link_list(items)
    write('/sungai-bangsa/', page(
        '/sungai-bangsa/', 'Jadual Bangsa: sejarah bangsa-bangsa dunia · Jejak Samawi',
        clip(f'Sejarah {len(peoples)} bangsa dunia dari zaman purba hingga kini mengikut wilayah, '
             'dengan peringkat nama, bahasa dan hubungan antara bangsa.'),
        body, [('/sungai-bangsa/', 'Jadual Bangsa')], '/#bangsa', 'Buka Sungai Bangsa interaktif',
        '/sungai-bangsa/', og_type='website'))
    return True


# ---------------------------------------------------------------- sources

def source_page(t, tree, write):
    cited = defaultdict(int)
    for r in t['node_refs']:
        sid = tree.ref_source.get(r['ref_id'])
        if sid is not None:
            cited[sid] += 1
    groups = defaultdict(list)
    for s in t['sources']:
        groups[s.get('category') or 'lain'].append(s)
    body = ('<h1>Rujukan</h1>'
            '<p class="lead">Semua karya yang dipetik dalam kad Jejak Samawi: nas, teks kuno, karya klasik Islam, '
            'ensiklopedia ilmiah dan kajian akademik. Wikipedia tidak digunakan sebagai sumber.</p>'
            f'<p>{len(t["sources"])} karya.</p>')
    toc = []
    for cat, label in list(CATEGORY_LABEL.items()) + [(c, c) for c in groups if c not in CATEGORY_LABEL]:
        items = groups.get(cat)
        if not items:
            continue
        toc.append(f'<a href="#{cat}">{esc(label)}</a>')
        items = sorted(items, key=lambda s: (s.get('sort_key') or sort_key(s.get('short') or ''), s['id']))
        lis = ''.join(
            f'<li>{esc(s.get("title") or s.get("short"))}'
            + (f' <small>{esc(s["author"])}</small>' if s.get('author') else '')
            + (f' <small>({esc(s["year"])})</small>' if s.get('year') else '')
            + (f' <small>· dipetik {cited[s["id"]]} kali</small>' if cited.get(s['id']) else '')
            + '</li>' for s in items)
        body += f'<h2 id="{cat}">{esc(label)} <small>({len(items)})</small></h2><ul class="srcs">{lis}</ul>'
    body = body.replace(f'<p>{len(t["sources"])} karya.</p>',
                        f'<p>{len(t["sources"])} karya.</p><p class="az">{" · ".join(toc)}</p>', 1)
    write('/rujukan/', page(
        '/rujukan/', 'Rujukan: sumber sejarah, nas dan kajian · Jejak Samawi',
        clip(f'Senarai {len(t["sources"])} sumber yang dipetik dalam Jejak Samawi: al-Quran, hadis, teks kuno, '
             'karya klasik Islam, ensiklopedia ilmiah dan kajian akademik.'),
        body, [('/rujukan/', 'Rujukan')], '/#rujukan', 'Buka Rujukan interaktif', '/rujukan/',
        og_type='website'))


# ---------------------------------------------------------------- output

def build(t, out):
    written = []

    def write(path, content):
        rel = path.strip('/')
        target = os.path.join(out, rel, 'index.html')
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)
        written.append(path)

    for d in OWNED_DIRS:
        shutil.rmtree(os.path.join(out, d), ignore_errors=True)

    tree = Tree(t)
    tree_pages(tree, write)
    map_pages(tree, write)
    language_pages(t, tree, write)
    people_pages(t, tree, write)
    source_page(t, tree, write)

    hubs = ['/pokok-induk/', '/sungai-bangsa/', '/evolusi-bahasa/', '/peta-induk/', '/rujukan/']
    urls = EXTRA_URLS + [h for h in hubs if h in written] + sorted(p for p in written if p not in hubs)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        pri = '1.0' if u == '/' else '0.8' if u in hubs else '0.5'
        sm.append(f'  <url><loc>{SITE}{u}</loc><priority>{pri}</priority></url>')
    sm.append('</urlset>')
    with open(os.path.join(out, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sm) + '\n')
    print(f'Wrote {len(written)} pages and sitemap.xml ({len(urls)} URLs)')
    return written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', help='read <table>.json files from this folder instead of Supabase')
    ap.add_argument('--out', default=os.path.join(os.path.dirname(__file__), '..', '..'))
    args = ap.parse_args()
    print('Loading data' + (f' from {args.data}' if args.data else ' from Supabase'))
    t = load_all(args.data)
    build(t, os.path.abspath(args.out))


if __name__ == '__main__':
    main()
