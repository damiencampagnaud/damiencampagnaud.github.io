const s=require('fs').readFileSync(__dirname+'/jeu.js','utf8');eval(s.slice(s.indexOf('const {chromium}'),s.indexOf('(async')).replace(/const /g,'var '));
(async()=>{const b=await chromium.launch({executablePath:exe});const root=require('path').resolve(__dirname,'..');
const looks=process.argv[2]?[process.argv[2]]:['strates'];
await Promise.all(looks.flatMap(l=>[[1440,900],[1100,800],[390,844]].map(async([w,h])=>{const p=await b.newPage({viewport:{width:w,height:h},reducedMotion:'reduce'});p.setDefaultTimeout(8000);const L=(...a)=>console.log(l,w,...a);
p.on('pageerror',e=>L('ERR',e.message));
await p.route(u=>u.port==='8770',r=>{const f=decodeURIComponent(new URL(r.request().url()).pathname);r.fulfill({path:root+f}).catch(()=>{L('MISS',f);r.abort()})});
await p.goto(`http://localhost:8770/accueil/${l}.html`);await p.evaluate(async()=>{for(const i of document.images){i.loading='eager';await i.decode().catch(()=>console.log('bad'))}await document.fonts.ready});
const o=await p.evaluate(()=>({over:document.documentElement.scrollWidth-innerWidth,h:document.documentElement.scrollHeight,small:[...document.querySelectorAll('a,button,summary')].filter(e=>e.getClientRects().length&&e.getBoundingClientRect().height<44).map(e=>e.textContent.slice(0,20)),cut:[...document.querySelectorAll('h1,h2,h3,p,button,.btn')].filter(e=>e.getClientRects().length&&!e.classList.contains('invisible')&&e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.slice(0,24))}));
await p.screenshot({path:`./captures/l-${l}-${w}.png`,fullPage:true});
const vis=()=>p.evaluate(()=>[...document.querySelectorAll('#liste>li[data-classe]')].filter(x=>x.getClientRects().length).length);
const r=[await vis()];for(const c of ['3e','4e','6e']){await p.click(`[data-n="${c}"]`);r.push(await vis())}
await p.click('[data-n="6e"]');r.push(await vis());
const t=await p.getAttribute('#une a','href');
L(JSON.stringify(o),'filter',r.join('/'),r.join()==='8,6,1,1,8'?'PASS':'FAIL','une',t)})));await b.close()})().catch(e=>{console.log('FAIL',e.message);process.exit(1)});
