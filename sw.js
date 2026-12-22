// Offline play: the whole game is stored on the phone. Pages come from the network when there is one (so updates arrive), else from the store.
const STORE='golden-ridge-1',LIB='vendor/';
const FILES=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','vendor/three/three.module.min.js','vendor/three/objects/Sky.js','vendor/three/utils/BufferGeometryUtils.js','vendor/peerjs.min.js'];
self.addEventListener('install',e=>e.waitUntil(caches.open(STORE).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('golden-ridge')&&k!==STORE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);
  if(q.method!=='GET'||u.origin!==location.origin||u.pathname.endsWith('version.txt'))return;   // the version check always asks the network
  if(q.mode==='navigate'){
    const net=fetch(u.href,{cache:'no-cache'}).then(async r=>{if(r.ok){const c=await caches.open(STORE);await c.put('./',r.clone());}return r;});
    e.waitUntil(net.catch(()=>{}));
    e.respondWith((async()=>{const saved=await caches.match('./');if(!saved)return net;
      // a dead or crawling connection must not keep you from riding
      return Promise.race([net.then(r=>r.ok?r:saved).catch(()=>saved),new Promise(r=>setTimeout(()=>r(saved),3000))]);})());return;}
  e.respondWith(caches.match(q,{ignoreSearch:true}).then(m=>m||fetch(q)));});
