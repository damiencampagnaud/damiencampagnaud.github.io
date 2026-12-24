// Poids et temps de chargement sur un réseau lent. node reseau.js <Mbit/s>   (0 = sans limite)
const s=require('fs').readFileSync(__dirname+'/jeu.js','utf8');eval(s.slice(s.indexOf('const {chromium}'),s.indexOf('(async')).replace(/const /g,'var '));
(async()=>{const mb=+process.argv[2]||0;const b=await chromium.launch({executablePath:exe,args:['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']});const J='http://localhost:8770/voyage-des-continents/strates.html';
const page=async()=>{const x=await b.newContext({viewport:{width:1366,height:768}});const p=await x.newPage();const c=await x.newCDPSession(p);await c.send('Network.enable');if(mb)await c.send('Network.emulateNetworkConditions',{offline:false,latency:60,downloadThroughput:mb*125000,uploadThroughput:mb*31000});p.tot=0;c.on('Network.dataReceived',e=>{p.tot+=e.encodedDataLength});return p};
const dit=(n,t0,p)=>console.log((mb||'sans limite')+' Mbit/s |',n,'|',((Date.now()-t0)/1000).toFixed(1),'s |',(p.tot/1048576).toFixed(1),'Mo reçus');
let p=await page(),t0=Date.now();await p.goto(J);await p.waitForSelector('#demarrer');dit('écran de départ',t0,p);
await p.click('#demarrer');await p.waitForFunction(()=>/Cambrien/.test(document.querySelector('#periode').textContent),null,{timeout:60000});dit('première carte (Cambrien)',t0,p);await p.click('#bpasse').catch(()=>{});
let t1=Date.now();await p.click('.bandes [data-p=jur]');await p.waitForFunction(()=>/Jurassique/.test(document.querySelector('#periode').textContent),null,{timeout:60000});dit('voyage tout de suite vers le Jurassique',t1,p);
await p.waitForLoadState('networkidle',{timeout:300000}).catch(()=>{});dit('tout le reste arrivé en fond',t0,p);await p.context().close();
p=await page();t0=Date.now();await p.goto(J+'#vitrine-jur');await p.waitForSelector('.repere3d',{state:'attached',timeout:300000});dit('vitrine du Jurassique, première visite',t0,p);await p.context().close();
p=await page();t0=Date.now();await p.goto(J+'#modele-ichtyosaure');await p.waitForSelector('.repere3d',{state:'attached',timeout:300000});dit('animal seul, première visite',t0,p);await p.context().close();
await b.close()})();
