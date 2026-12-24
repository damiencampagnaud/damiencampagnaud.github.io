// Sur le globe : chaque fossile de chaque étape doit pouvoir être amené devant, avec « Voir l'autre côté »
const s=require('fs').readFileSync(__dirname+'/jeu.js','utf8');eval(s.slice(s.indexOf('const {chromium}'),s.indexOf('(async')).replace(/const /g,'var '));
(async()=>{const b=await chromium.launch({executablePath:exe,args:['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1366,height:700},reducedMotion:'reduce'});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8770/voyage-des-continents/strates.html#prof');await p.click('#demarrer');await p.waitForTimeout(900);let bad=0;const out=[];
for(let i=0;i<14;i++){const r=await p.evaluate(async()=>{const dodo=ms=>new Promise(r=>setTimeout(r,ms));const S=[...document.querySelectorAll('#points [data-x]')],vu=new Set();let k=0;
 for(;k<6;k++){await dodo(450);S.forEach(e=>!e.classList.contains('loin')&&vu.add(e.dataset.x));if(vu.size===S.length||revers.hidden)break;revers.click()}
 // un clic réel doit atteindre un fossile visible
 const e=S.find(e=>!e.classList.contains('loin')),q=e.getBoundingClientRect(),t=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);
 return [document.querySelector('#periode').textContent,S.length,vu.size,k,!!t.closest('[data-x]')]});
 if(r[1]!==r[2]||!r[4])bad++;out.push(r.join(' '));if(i<13){await p.click('#avance');await p.waitForTimeout(200);if(await p.$('dialog[open] #go'))await p.click('#go');else if(await p.$('dialog[open]'))await p.keyboard.press('Escape');await p.waitForTimeout(700)}}
console.log(out.join(' | '));console.log(bad?'FAIL '+bad:'PASS : tous les fossiles atteignables sur le globe');await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
