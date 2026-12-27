// node joue.js <out> <WxH> <look> [motion] : plays the whole game with real clicks, from first visit to the final word
const {chromium}=require('playwright-core');const fs=require('fs'),os=require('os');
const dir=os.homedir()+'/Library/Caches/ms-playwright/';
const find=d=>{for(const f of fs.readdirSync(d,{withFileTypes:true})){const p=d+'/'+f.name;if(f.isDirectory()){const r=find(p);if(r)return r}else if(/^(Chromium|Google Chrome for Testing|chrome-headless-shell|headless_shell)$/.test(f.name))return p}};
const exe=process.env.CHROME||find(dir+fs.readdirSync(dir).filter(x=>/^chromium(_headless_shell)?-/.test(x)).sort().pop());

(async()=>{const [,,out,size,l,motion]=process.argv;const part=process.env.PART,T0=Date.now();const [w,h]=size.split('x').map(Number);const tag=`${l} ${w}`;let bad=0;const no=m=>{bad++;console.log(tag,m)};
const b=await chromium.launch({executablePath:exe});const c=await b.newContext({viewport:{width:w,height:h},hasTouch:w<800,reducedMotion:motion?'no-preference':'reduce'});const p=await c.newPage();await p.addInitScript(()=>{const d=(n,f)=>Object.defineProperty(window,n,{get:f});d('ETAT',()=>JSON.parse((localStorage.getItem('voyage-continents-2')||localStorage.getItem('voyage-continents-1'))||'{}'));d('ENROUTE',()=>document.getElementById('avance').disabled);d('DLG',()=>document.querySelector('dialog'))});p.setDefaultTimeout(9000);
p.on('pageerror',e=>no('PAGEERROR '+e.message));p.on('response',r=>r.status()>399&&!/\/3d\/(vitrines|especes3d)\/\w+\.js$/.test(r.url())&&no(r.status()+' '+r.url()));
const root=require('path').resolve(__dirname,'..');
await p.route(u=>u.pathname.startsWith('/voyage')||u.pathname.startsWith('/systeme'),r=>{const u=new URL(r.request().url()).pathname;if(motion&&/webm|mp4/.test(u))return r.continue();const f=root+decodeURIComponent(u);fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
let where='';const clic=async s=>{try{await p.click(s)}catch(e){no(`${where}: cannot click ${s}: ${e.message.split('\n').filter(x=>/intercept|visible|enabled|Timeout/.test(x)).slice(0,2).join(' ')}`);throw e}};
const vue=async n=>{const o=await p.evaluate(()=>{const d=document.querySelector('dialog[open]'),x=document.documentElement;const small=d?[...d.querySelectorAll('button')].filter(b=>{const r=b.getBoundingClientRect();return r.width&&(r.height<43.5||r.width<43.5)}).length:0;const cut=[...document.querySelectorAll('dialog[open] button,#avance,#recule')].filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.id||b.textContent.slice(0,20));return{x:x.scrollWidth-innerWidth,d:d?d.scrollWidth-d.clientWidth:0,small,cut}});
if(o.x>0||o.d>0||o.small||o.cut.length)no(`${n} overflow page ${o.x} dialog ${o.d} small ${o.small} cut ${o.cut.join('|')}`);await p.screenshot({path:`${out}/${l}-${w}-${n}.png`})};
const ferme=async()=>{await p.keyboard.press('Escape');await p.waitForFunction(()=>!document.querySelector('dialog').open)};
try{
await p.goto(`http://localhost:8770/voyage-des-continents/index.html`);
await p.evaluate(part=>{localStorage.clear();if(part==='2'){const v=ETAPES.slice(0,7);for(const k of['voyage-continents-1','voyage-continents-2'])localStorage.setItem(k,JSON.stringify({i:7,max:7,vus:v.flatMap(e=>e.gisements.flatMap(g=>GISEMENTS[g].especes)),sites:v.filter(e=>e.ecosysteme).map(e=>'@'+e.id),enigmes:v.map(e=>e.id),quiz:[],fini:false}))}},part);await p.reload();await clic('#demarrer');await p.click('#vplat').catch(()=>{});await p.waitForTimeout(1700);await p.click('#bpasse',{timeout:3000}).catch(()=>{});
const E=await p.evaluate(()=>ETAPES.map(e=>({id:e.id,nom:e.nom,final:!!e.final})));
if(!await p.evaluate(()=>[...document.querySelectorAll('.bandes button')].at(-1).classList.contains('ferme')))no('last period not marked closed on first visit');
for(const [i,e] of E.entries()){where=e.id;if(e.final)break;if(part==='2'&&i<7)continue;if(part==='1'&&i===7)break;
 await p.waitForFunction(i=>ETAT.i===i&&!ENROUTE,i,{timeout:20000});
 const n=await p.locator('.site').count();for(let k=0;k<n;k++){ // every species and ecosystem of the stage
  await p.locator('.site').nth(k).click({timeout:9000}).catch(x=>no(`${e.id} site ${k} blocked: ${(x.message.match(/<[^\n]+intercepts/)||[''])[0]}`));
  if(await p.evaluate(()=>DLG.open)){if(k===0&&i===4)await vue('fiche');await ferme()}}
 if(i===4||i===11){await clic('#quiz');for(let q=0;;q++){const ok=await p.evaluate(([id,q])=>QUIZ[id][q]&&QUIZ[id][q].ok,[e.id,q]);if(ok===undefined)break;await clic(`[data-i="${ok?0:1}"]`);await clic(`[data-i="${ok}"]`);if(!q)await vue('quiz');await clic('#svt')}await clic('#fin');
  await clic('#present');await p.waitForFunction(()=>!ENROUTE,null,{timeout:20000});await clic('#present');await p.waitForFunction(()=>!ENROUTE,null,{timeout:20000});await clic('#contours');await clic('#contours')}
 await clic('#avance');const t=await p.evaluate(id=>ENIGMES[id],e.id);await vue('e-'+e.id);
 await clic('#indice');if(!(await p.textContent('#ret')).includes('Indice'))no('no hint');
 if(t.type==='temps')await p.fill('#rg',String(t.reponse));
 if(t.type==='taille')await p.fill('#rg','2.3');
 if(t.type==='code'){await clic('#valider');await p.fill('#code',String(t.reponse))}
 if(t.type==='paires')for(const x of t.especes){await clic(`[data-f="${x}"]`);await clic(`[data-r="${x}"]`)}
 if(t.type==='ordre')for(let k=0;k<(t.items||t.cartes).length;k++)await clic(`[data-o="${k}"]`);
 if(t.type==='tri')for(const [k,x] of t.items.entries())await clic(`[data-t="${k}"][data-v="${x.g}"]`);
 if(t.type==='choix')for(const [k,x] of t.items.entries())if(x.ok)await clic(`.tuile[data-c="${k}"]`);
 if(t.type==='carte'){const r=t.cibles[t.cibles.length>>1];const B=await p.locator('#clic').boundingBox();await p.locator('#clic').click({position:{x:r[0]/1200*B.width,y:r[1]/600*B.height}})}
 if(t.type==='puzzle'){await p.locator('#pz').scrollIntoViewIfNeeded();for(const k of ['ameriqueS','inde','antarctique','australie']){const m=await p.evaluate(k=>{const s=document.getElementById('pz'),g=s.querySelector(`[data-z="${k}"]`),t=g.querySelector('text'),a=g.querySelector('path').getScreenCTM(),A=s.querySelector('[data-z="afrique"] path').getScreenCTM(),q=new DOMPoint(+t.getAttribute('x'),+t.getAttribute('y'));const f=q.matrixTransform(a),v=q.matrixTransform(A);return[f.x,f.y,v.x,v.y]},k);await p.mouse.move(m[0],m[1]);await p.mouse.down();await p.mouse.move(m[2],m[3],{steps:4});await p.mouse.up()}
  if(!await p.locator('#go').count())no('puzzle not solved by dragging')}
 else await clic('#valider');
 if(!await p.locator('#go').count()){no(`${e.id} right answer refused: ${await p.textContent('#ret')}`);await p.evaluate(()=>document.getElementById('solution').click())}
 if(i===2||i===7)await vue('gagne-'+e.id);
 const nom=await p.textContent('#go');if(!nom.includes(E[i+1].nom))no('wrong next '+nom);await clic('#go');
 if(motion){await p.waitForTimeout(700);if(!await p.evaluate(()=>ENROUTE))no(e.id+' no travel motion');if(i===3)break}}
if(!motion&&part!=='1'){where='final';await p.waitForFunction(()=>ETAPES[ETAT.i].final&&!ENROUTE);await vue('fin');await clic('#avance');await p.fill('#mot','PALE');await clic('#valider');await vue('mot');await p.fill('#mot','paléontologie');await p.keyboard.press('Enter');await p.waitForFunction(()=>ETAT.fini);await vue('bravo');await clic('#car');await vue('carnet');await ferme();
const s=await p.evaluate(()=>[ETAT.vus.length,Object.keys(ESPECES).length,ETAT.sites.length,ETAT.enigmes.length]);console.log(tag,'state',s.join('/'));
await p.reload();if(!await p.evaluate(()=>ETAT.fini))no('progress lost after reload');}
// keyboard: tab reaches the main buttons with a visible ring
if(!motion&&part!=='1'){await clic('#demarrer');await clic('.bandes button[data-p="car"]');await p.waitForFunction(()=>!ENROUTE);const seen=new Set();for(let k=0;k<60;k++){await p.keyboard.press('Tab');const r=await p.evaluate(()=>{const a=document.activeElement,s=getComputedStyle(a);return[a.id||a.className,s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0||s.boxShadow!=='none']});seen.add(r[0]);if(!r[1]&&r[0])no('no focus ring on '+r[0])}
for(const x of ['avance','recule','quiz','carnet','present','contours','retour'])if(!seen.has(x))no('Tab never reaches '+x)}
}catch(e){no(`STOPPED at ${where}: ${e.message.split('\n')[0]}`);await p.screenshot({path:`${out}/${l}-${w}-STOP.png`})}
console.log(tag,part||'',Math.round((Date.now()-T0)/1000)+'s',bad?`${bad} problem(s)`:'PASS');await b.close()})();
