// Garde l'application disponible sans réseau. Changer VERSION à chaque mise à jour.
const VERSION = 'frise-3-87';
const FICHIERS = ['./', 'index.html', 'style.css', 'icones.css', 'app.js', 'apprendre.js', 'catalogue.js', 'pays.js', 'carte.js', 'liens.js', 'manifest.webmanifest', 'icones/icone-192.png', 'icones/icone-512.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(FICHIERS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((cles) => Promise.all(cles.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});

// Réseau d'abord pour recevoir les mises à jour, cache si hors ligne.
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(
    // « no-cache » : le téléphone redemande toujours au site si le fichier a changé
    fetch(e.request, { cache: 'no-cache' }).then((rep) => {
      // Une page d'erreur du site ne remplace jamais la bonne copie gardée
      if (rep.ok) {
        const copie = rep.clone();
        caches.open(VERSION).then((c) => c.put(e.request, copie));
      }
      return rep;
    }).catch(() => caches.match(e.request).then((r) => r || (e.request.mode === 'navigate' ? caches.match('index.html') : Response.error())))
  );
});
