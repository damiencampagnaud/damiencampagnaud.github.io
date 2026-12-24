// Ordinateur faible et réseau lent. node faible.js <mode> <id...>  mode: gpu | cpu4 (processeur 4x plus lent) | logiciel (sans carte graphique)
const s=require('fs').readFileSync(__dirname+'/jeu.js','utf8');eval(s.slice(s.indexOf('const {chromium}'),s.indexOf('(async')).replace(/const /g,'var '));
(async()=>{const [mode,...ids]=process.argv.slice(2);const args=mode==='logiciel'?['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist'];
const b=await chromium.launch({executablePath:exe,args});
for(const id of ids){const p=await b.newPage({viewport:{width:1366,height:768}});const E=[];p.on('pageerror',e=>E.push(e.message));p.on('console',m=>/indisponible/.test(m.text())&&E.push(m.text().slice(0,90)));
if(mode==='cpu4'){const c=await p.context().newCDPSession(p);await c.send('Emulation.setCPUThrottlingRate',{rate:4})}
const t0=Date.now();try{await p.goto(`http://localhost:8770/voyage-des-continents/strates.html#${id.startsWith('@')?'modele-'+id.slice(1):'vitrine-'+id}`);await p.waitForSelector('.repere3d',{state:'attached',timeout:60000});const t1=Date.now()-t0;
const fps=()=>p.evaluate(()=>new Promise(r=>{let n=0,t=performance.now();const k=()=>{n++;performance.now()-t<2000?requestAnimationFrame(k):r(Math.round(n/2))};k()}));
const f1=await fps();await p.waitForTimeout(6000);const f2=await fps();await p.screenshot({path:`../shots/vit/f-${mode}-${id.replace("@","")}.png`});
const q=await p.evaluate(()=>{const c=document.querySelector('.vitrine canvas, dialog canvas');return c?[c.width,c.height]:null});
console.log(mode,id,'| prêt en',t1,'ms | images/s au début',f1,'puis',f2,'| toile',q,E.join(';'))}catch(e){console.log(mode,id,'FAIL',e.message.slice(0,100),E.join(';'))}await p.close()}
await b.close()})();
