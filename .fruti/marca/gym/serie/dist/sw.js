// Red primero con 3 s de paciencia; si no hay señal, abre lo guardado. Los datos de la persona no pasan por aquí
const V='serie-0e781224bc',F='serie-fuentes',APP=['./','manifest.webmanifest','icono-192.png','icono-512.png','icono-180.png'],CSS='https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,800&family=Barlow:wght@400;500;600&display=swap';
self.addEventListener('install',e=>e.waitUntil((async()=>{await(await caches.open(V)).addAll(APP.map(u=>new Request(u,{cache:'reload'})));try{const c=await caches.open(F),r=await fetch(CSS);if(r.ok){const t=await r.clone().text();await c.put(CSS,r);await Promise.allSettled([...t.matchAll(/url\((https:[^)]+)\)/g)].map(m=>c.add(m[1])))}}catch(x){}await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('serie-')&&k!=V&&k!=F)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!='GET')return;
 if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))return e.respondWith((async()=>{const c=await caches.open(F),g=await c.match(q.url);if(g)return g;const r=await fetch(q);if(r.ok)c.put(q.url,r.clone());return r})());
 if(u.origin!=location.origin)return;
 e.respondWith((async()=>{const c=await caches.open(V),k=q.mode=='navigate'?'./':q,g=await c.match(k),red=fetch(q).then(r=>{if(r.ok)c.put(k,r.clone());return r.ok||!g?r:g});if(!g)return red;red.catch(()=>{});return Promise.race([red.catch(()=>g),new Promise(s=>setTimeout(()=>s(g),3000))])})())});
