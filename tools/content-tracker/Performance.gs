/**
 * Jejak Samawi Content Tracker: fills the "Performance" sheet from Supabase.
 *
 * Data path: GitHub Action "Social stats sync" (daily 23:47 MYT) writes the
 * platform numbers to Supabase; this script reads them once a day through the
 * read-only function public.perf_export and rewrites the Performance rows.
 *
 * Setup (once):
 *   1. Extensions > Apps Script, paste this file, save.
 *   2. Project Settings > Script Properties: add PERF_TOKEN. Get the value in
 *      the Supabase SQL editor:
 *        select token from private.sheet_tokens where name = 'content_tracker';
 *   3. Run installDailyTrigger() once and allow the permissions.
 *
 * Kept on every run (typed by hand): Content ID (A), Match (G), Key Learning (T).
 * Everything else is overwritten. Missing numbers stay blank, never 0.
 */

const SB_URL = 'https://gukykienfnnuimflrzha.supabase.co';
// Publishable (read-only) key, same one the public website uses.
const SB_KEY = 'sb_publishable_h41g-8AFkr7OYcFJYoNgtw_6bmYIlPQ';
const TZ = 'Asia/Kuala_Lumpur';

const SHEET = 'Performance';
const PLANNER = 'Content Planner';
const FIRST_ROW = 5;   // data starts under the header in row 4
const HEADER = [
  'Content ID', 'Content Title', 'Platform', 'Publish Date', 'Format', 'URL', 'Padanan',
  'Views 48j', 'Engagement 48j',
  'Views 7h', 'Reach 7h', 'Likes 7h', 'Comments 7h', 'Shares 7h', 'Saves 7h',
  'Engagement 7h', 'ER 7h',
  'Views terkini', 'Engagement terkini', 'Key Learning / Next Action', 'Post key'
];
const COL = Object.fromEntries(HEADER.map((h, i) => [h, i]));
const PLATFORM_NAME = { instagram: 'Instagram', tiktok: 'TikTok', threads: 'Threads' };

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Jejak Samawi')
    .addItem('Kemas kini Performance sekarang', 'syncPerformance')
    .addItem('Pasang jadual harian (07:00)', 'installDailyTrigger')
    .addToUi();
}

/** A Content ID typed by hand counts as confirmed. */
function onEdit(e) {
  const r = e.range;
  if (r.getSheet().getName() !== SHEET || r.getRow() < FIRST_ROW || r.getColumn() !== 1) return;
  if (r.getNumRows() !== 1) return;
  r.offset(0, COL['Padanan']).setValue(r.getValue() ? 'Disahkan' : '');
}

function installDailyTrigger() {
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'syncPerformance')
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('syncPerformance').timeBased().everyDays(1).atHour(7)
    .inTimezone(TZ).create();
  syncPerformance();
}

function fetchExport_() {
  const token = PropertiesService.getScriptProperties().getProperty('PERF_TOKEN');
  if (!token) throw new Error('PERF_TOKEN belum diisi dalam Script Properties.');
  const res = UrlFetchApp.fetch(SB_URL + '/rest/v1/rpc/perf_export', {
    method: 'post',
    contentType: 'application/json',
    headers: { apikey: SB_KEY },
    payload: JSON.stringify({ p_token: token }),
    muteHttpExceptions: true,
  });
  if (res.getResponseCode() !== 200) {
    throw new Error('Supabase ' + res.getResponseCode() + ': ' + res.getContentText().slice(0, 200));
  }
  return JSON.parse(res.getContentText());
}

function ymd_(v) {
  if (!v) return '';
  const d = v instanceof Date ? v : new Date(v);
  return isNaN(d) ? '' : Utilities.formatDate(d, TZ, 'yyyy-MM-dd');
}

/** Planner rows by publish date: { 'yyyy-MM-dd': [{id, format}] } */
function plannerByDate_(ss) {
  const sh = ss.getSheetByName(PLANNER);
  const last = sh.getLastRow();
  if (last < FIRST_ROW) return {};
  const vals = sh.getRange(FIRST_ROW, 1, last - FIRST_ROW + 1, 23).getValues();
  const out = {};
  vals.forEach(r => {
    const id = String(r[0] || '').trim();
    const day = ymd_(r[22]);           // W: Publish Date
    if (!id || !day) return;
    (out[day] = out[day] || []).push({ id: id, format: String(r[4] || '') });  // E: Format
  });
  return out;
}

function formatOf_(p) {
  if (p.platform === 'tiktok') return 'Video';
  const t = p.media_type || '';
  // Instagram reports carousels and single images as product type FEED.
  if (t === 'CAROUSEL_ALBUM' || t === 'CAROUSEL' || t === 'FEED') return 'Carousel';
  if (t === 'VIDEO' || t === 'REELS') return 'Video';
  if (t === 'IMAGE') return 'Gambar';
  if (t === 'TEXT_POST') return 'Teks';
  return t;
}

function suggest_(p, planner) {
  const cands = planner[ymd_(p.posted_at)] || [];
  const fmt = formatOf_(p);
  let pick = cands;
  if (fmt === 'Video' || fmt === 'Carousel') {
    const same = cands.filter(c => c.format.toLowerCase() === fmt.toLowerCase());
    if (same.length) pick = same;
  }
  if (pick.length === 1) return [pick[0].id, 'Cadangan'];
  if (pick.length > 1) return ['', 'Pilih: ' + pick.map(c => c.id).join(' / ')];
  return ['', 'Tiada padanan'];
}

/** Publish date as a sheet date in Malaysia time (the spreadsheet's own timezone may differ). */
function dateFormula_(iso) {
  const p = ymd_(iso).split('-');
  return p.length === 3 ? '=DATE(' + Number(p[0]) + ',' + Number(p[1]) + ',' + Number(p[2]) + ')' : '';
}

function num_(v) { return v === null || v === undefined ? '' : v; }

function rate_(s) {
  if (!s) return '';
  const base = s.reach || s.views;
  return base ? s.eng / base : '';
}

function syncPerformance() {
  const ss = SpreadsheetApp.getActive();
  const sh = ss.getSheetByName(SHEET);
  const data = fetchExport_();
  const planner = plannerByDate_(ss);

  // Keep what was typed by hand, keyed by platform:post_id.
  const kept = {};
  const manual = [];
  const last = sh.getLastRow();
  if (last >= FIRST_ROW) {
    const width = Math.max(sh.getLastColumn(), HEADER.length);
    const old = sh.getRange(FIRST_ROW, 1, last - FIRST_ROW + 1, width).getValues();
    const oldHeader = sh.getRange(4, 1, 1, width).getValues()[0];
    const keyCol = oldHeader.indexOf('Post key');
    const learnCol = oldHeader.indexOf('Key Learning / Next Action');
    const matchCol = oldHeader.indexOf('Padanan');
    old.forEach(r => {
      const key = keyCol >= 0 ? r[keyCol] : '';
      const learning = learnCol >= 0 ? r[learnCol] : '';
      if (key) {
        kept[key] = { id: r[0], match: matchCol >= 0 ? r[matchCol] : '', learning: learning };
      } else if (learning) {
        manual.push(r[0] + ' ' + r[2] + ': ' + learning);   // old hand-filled rows with notes
      }
    });
  }

  const rows = data.posts.slice().reverse().map(p => {   // newest first
    const key = p.platform + ':' + p.post_id;
    const k = kept[key] || {};
    let id = k.id || '', match = k.match || '';
    if (!id) [id, match] = suggest_(p, planner);
    else if (!match) match = 'Disahkan';
    const h = p.h48, d = p.d7, l = p.latest;
    return [
      id, '', PLATFORM_NAME[p.platform] || p.platform,
      dateFormula_(p.posted_at), formatOf_(p), p.permalink || '', match,
      num_(h && h.views), num_(h && h.eng),
      num_(d && d.views), num_(d && d.reach), num_(d && d.likes), num_(d && d.comments),
      num_(d && d.shares), num_(d && d.saves), num_(d && d.eng), rate_(d),
      num_(l && l.views), num_(l && l.eng), k.learning || '', key,
    ];
  });

  // Header block
  sh.getRange(1, 1).setValue('PERFORMANCE TRACKER');
  sh.getRange(2, 1).setValue(
    'Diisi automatik setiap hari daripada TikTok, Instagram dan Threads. Anda hanya isi Content ID ' +
    '(jika "Padanan" bukan Disahkan) dan Key Learning. 48j/7h = angka sekitar 48 jam / 7 hari selepas ' +
    'posting; kosong bermaksud tiada snapshot pada waktu itu. ER = engagement ÷ reach (atau views jika tiada reach).');
  const acc = data.accounts.map(a => (PLATFORM_NAME[a.platform] || a.platform) + ' ' + num_(a.followers) +
    (a.followers_7d_ago !== null && a.followers_7d_ago !== undefined
      ? ' (' + (a.followers - a.followers_7d_ago >= 0 ? '+' : '') + (a.followers - a.followers_7d_ago) + ' / 7h)' : ''));
  sh.getRange(3, 1).setValue('Pengikut: ' + acc.join(' · ') + '   |   Dikemas kini ' +
    Utilities.formatDate(new Date(data.generated_at), TZ, 'd MMM yyyy, HH:mm') +
    (manual.length ? '   |   Nota lama: ' + manual.join('; ') : ''));
  sh.getRange(4, 1, 1, HEADER.length).setValues([HEADER]).setFontWeight('bold');

  // Data block
  const clearRows = Math.max(sh.getMaxRows() - FIRST_ROW + 1, 1);
  sh.getRange(FIRST_ROW, 1, clearRows, Math.max(sh.getMaxColumns(), HEADER.length)).clearContent();
  if (!rows.length) return;
  sh.getRange(FIRST_ROW, 1, rows.length, HEADER.length).setValues(rows);
  sh.getRange(FIRST_ROW, COL['Content Title'] + 1, rows.length, 1).setFormulas(
    rows.map((_, i) => ['=IFERROR(VLOOKUP(A' + (FIRST_ROW + i) + ",'" + PLANNER + "'!A:D,4,FALSE),\"\")"]));
  sh.getRange(FIRST_ROW, COL['Publish Date'] + 1, rows.length, 1).setNumberFormat('d mmm yyyy');
  sh.getRange(FIRST_ROW, COL['Views 48j'] + 1, rows.length, 9).setNumberFormat('#,##0');
  sh.getRange(FIRST_ROW, COL['Engagement 7h'] + 1, rows.length, 1).setNumberFormat('#,##0');
  sh.getRange(FIRST_ROW, COL['ER 7h'] + 1, rows.length, 1).setNumberFormat('0.0%');
  sh.getRange(FIRST_ROW, COL['Views terkini'] + 1, rows.length, 2).setNumberFormat('#,##0');
  sh.hideColumns(COL['Post key'] + 1);
}
