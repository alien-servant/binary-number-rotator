self.addEventListener('install', function(e) {
  e.waitUntil(caches.open('monster-terminal-v1').then(function(c) {
    return c.addAll(['monster-terminal.html', 'monster-manifest.json', 'monster-icon-192.png', 'monster-icon-512.png']);
  }));
});
self.addEventListener('fetch', function(e) {
  e.respondWith(caches.match(e.request).then(function(r) { return r || fetch(e.request); }));
});
