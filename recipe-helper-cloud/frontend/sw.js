// 简易 Service Worker：让 PWA 能在网络差的时候也能打开主页
const CACHE_NAME = 'recipe-helper-v1';
const urlsToCache = ['/', '/index.html', '/manifest.json'];

self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => cache.addAll(urlsToCache))
    );
});

self.addEventListener('fetch', (event) => {
    // API 请求不缓存，每次都从网络拿
    if (event.request.url.includes('/api/')) {
        event.respondWith(fetch(event.request));
        return;
    }
    // 静态资源优先用缓存
    event.respondWith(
        caches.match(event.request).then((response) => response || fetch(event.request))
    );
});
