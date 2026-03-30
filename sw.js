const CACHE_NAME = 'geo-game-v17.4';
const ASSETS = [
  './index.html',
  './manifest.json',
  './icon.png',
  'https://d3js.org/d3.v7.min.js',
  'https://unpkg.com/topojson-client@3',
  'https://cdn.jsdelivr.net/npm/us-atlas@3/states-10m.json',
  'https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json'
];

// Install: cache all assets, then force-activate immediately
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

// Activate: delete ALL old caches, then take control of pages
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))
      )
    ).then(() => clients.claim())
  );
});

// Fetch logic
self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);
  const isImage = url.hostname.includes('wikimedia.org') || url.hostname.includes('flagcdn.com');

  if (isImage) {
    // CACHE-FIRST for photos and flags
    event.respondWith(
      caches.match(event.request).then((cachedResponse) => {
        if (cachedResponse) return cachedResponse;
        return fetch(event.request).then((networkResponse) => {
          if (networkResponse.ok) {
            const copy = networkResponse.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return networkResponse;
        });
      })
    );
  } else {
    // NETWORK-FIRST for everything else (app code, topojson)
    event.respondWith(
      fetch(event.request)
        .then((response) => {
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return response;
        })
        .catch(() => caches.match(event.request))
    );
  }
});
