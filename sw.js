// Jejak Samawi service worker.
// - Page (HTML): network first, so new versions show right away; cached copy when offline.
// - Icons, fonts and libraries: served from cache, refreshed in the background.
// - Supabase data and analytics are not touched here (data is cached in IndexedDB by the page).
const VERSION = 'js-v2';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'favicon.svg', 'favicon-32.png',
               'apple-touch-icon.png', 'icon-192.png', 'icon-512.png'];
const STATIC_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com', 'cdnjs.cloudflare.com'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// The main page is cached as 'index.html'; other pages (tokoh, bahasa, bangsa ...)
// are cached under their own address, so they never replace the main page offline.
function isMainPage(url) {
  return url.pathname === '/' || url.pathname === '/index.html';
}

async function networkFirst(req) {
  const cache = await caches.open(VERSION);
  const main = isMainPage(new URL(req.url));
  try {
    const res = await fetch(req);
    if (res.ok) cache.put(main ? 'index.html' : req, res.clone());
    return res;
  } catch (err) {
    return (await cache.match(main ? 'index.html' : req)) || (await cache.match('index.html')) || Response.error();
  }
}

async function staleWhileRevalidate(event) {
  const cache = await caches.open(VERSION);
  const hit = await cache.match(event.request);
  const refresh = fetch(event.request).then(res => {
    if (res.ok || res.type === 'opaque') cache.put(event.request, res.clone());
    return res;
  }).catch(() => null);
  if (hit) { event.waitUntil(refresh); return hit; }
  return (await refresh) || Response.error();
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (req.mode === 'navigate' && url.origin === self.location.origin) {
    e.respondWith(networkFirst(req));
  } else if (url.origin === self.location.origin || STATIC_HOSTS.includes(url.hostname)) {
    e.respondWith(staleWhileRevalidate(e));
  }
});
