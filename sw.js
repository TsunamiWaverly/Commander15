// Caches the app shell so the app opens offline. Card data lives in IndexedDB, not here.
const VERSION = 'prem15-v61';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Network first (so updates arrive when online), cache as the offline fallback.
self.addEventListener('fetch', e => {
  const req = e.request;
  const u = new URL(req.url);
  // The rules files (cr/) are big and are kept in IndexedDB by the app, so they are not cached here.
  if (req.method !== 'GET' || u.origin !== self.location.origin || u.pathname.includes('/cr/')) return;
  e.respondWith(
    fetch(req, { cache: 'no-cache' }) // revalidate with the server so a fresh deploy is not hidden by the browser's HTTP cache
      .then(res => {
        const copy = res.clone();
        caches.open(VERSION).then(c => c.put(req, copy));
        return res;
      })
      .catch(() => caches.match(req).then(hit => hit || caches.match('index.html')))
  );
});
