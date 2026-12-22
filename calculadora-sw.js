const CACHE="precifica-certo-v2";
const ARQUIVOS=["calculadora.html","calculadora-manifest.webmanifest","calculadora-icone.svg","calculadora-icone-192.png","calculadora-icone-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ARQUIVOS)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET")return;
  e.respondWith(fetch(e.request).then(r=>{
    const copia=r.clone();caches.open(CACHE).then(c=>c.put(e.request,copia));return r;
  }).catch(()=>caches.match(e.request,{ignoreSearch:true})));
});
