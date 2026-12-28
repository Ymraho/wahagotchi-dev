// Offline-Betrieb: erst Netz (damit Updates sofort ankommen), sonst Kopie.
const LAGER = "krawall-dateien-28-dev";
const DATEIEN = ["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "grafik/stadt.webp", "grafik/stadt-grund.webp", "grafik/orks.webp", "grafik/panzer.webp", "grafik/karte.webp", "grafik/grund.webp", "grafik/symbole.webp", "grafik/rahmen.webp"];
self.addEventListener("install", e => e.waitUntil(caches.open(LAGER).then(c => c.addAll(DATEIEN)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => /^krawall-dateien-\d+-dev$/.test(n) && n !== LAGER).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith((async () => {
    const lager = await caches.open(LAGER);
    try {
      const abbruch = new AbortController(), uhr = setTimeout(() => abbruch.abort(), 15000);
      const antwort = await fetch(e.request.url, { cache: "no-cache", signal: abbruch.signal });
      clearTimeout(uhr);
      if (antwort.ok) { await lager.put(e.request.url, antwort.clone()); return antwort; }
      return (await lager.match(e.request.url, { ignoreSearch: true })) || antwort;
    } catch {
      return (await lager.match(e.request.url, { ignoreSearch: true })) || (await lager.match("./")) || Response.error();
    }
  })());
});
