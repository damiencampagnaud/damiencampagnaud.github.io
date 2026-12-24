// Sans carte graphique : la vitrine doit laisser la place à l'image de l'écosystème, et l'animal seul à sa fiche
const s=require('fs').readFileSync(__dirname+'/jeu.js','utf8');eval(s.slice(s.indexOf('const {chromium}'),s.indexOf('(async')).replace(/const /g,'var '));
(async()=>{const b=await chromium.launch({executablePath:exe,args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const h of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1366,height:768}});const E=[];p.on('pageerror',e=>E.push(e.message));const t0=Date.now();
await p.goto('http://localhost:8770/voyage-des-continents/strates.html#'+h);await p.waitForSelector('.repere3d',{state:'attached',timeout:60000});const t1=Date.now()-t0;
let etat='3D gardée';try{await p.waitForSelector('.paysage, .fiche h2',{timeout:25000});etat=await p.evaluate(()=>document.querySelector('.paysage')?'image du milieu':'fiche '+document.querySelector('.fiche h2').textContent)}catch(e){}
const t2=Date.now()-t0;const q=await p.evaluate(()=>[!!document.querySelector('dialog canvas'),document.querySelector('#vers3d')?.hidden,document.querySelector('#versEco')?.textContent]);
await p.screenshot({path:`../shots/vit/f2-${h}.png`});console.log(h,'| 3D prête',t1,'ms |',etat,'à',t2,'ms | toile restante',q[0],'| bouton 3D caché',q[1],'|',q[2],E.join(';'));await p.close()}
await b.close()})();
