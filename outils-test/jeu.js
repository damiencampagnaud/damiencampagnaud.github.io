// node jeu.js <base> <out dir> <WxH> <looks,comma> <steps,comma> : screenshots of the redesigned game
const {chromium}=require('playwright-core');const fs=require('fs'),os=require('os');
const dir=os.homedir()+'/Library/Caches/ms-playwright/';
const find=d=>{for(const f of fs.readdirSync(d,{withFileTypes:true})){const p=d+'/'+f.name;if(f.isDirectory()){const r=find(p);if(r)return r}else if(/^(Chromium|Google Chrome for Testing|chrome-headless-shell|headless_shell)$/.test(f.name))return p}};
const exe=process.env.CHROME||find(dir+fs.readdirSync(dir).filter(x=>/^chromium(_headless_shell)?-/.test(x)).sort().pop());
(async()=>{const [,,base,out,size,looks,steps]=process.argv;const [w,h]=size.split('x').map(Number);const S=steps.split(',');
const b=await chromium.launch({executablePath:exe});
for(const l of looks.split(',')){const c=await b.newContext({viewport:{width:w,height:h},hasTouch:w<800,reducedMotion:'reduce'});const p=await c.newPage();
p.on('pageerror',e=>console.log(l,'PAGEERROR',e.message));p.on('response',r=>r.status()>399&&console.log(l,r.status(),r.url()));
p.on('requestfailed',r=>/abort/i.test(r.failure().errorText)||console.log(l,'FAILED',r.url()));
const root=require('path').resolve(__dirname,'..');
await p.route(u=>!/\.(webm|mp4)$/.test(u.pathname),r=>r.fulfill({path:root+decodeURIComponent(new URL(r.request().url()).pathname)}));
const s=async n=>{if(!S.includes(n))return;await p.waitForTimeout(600);await p.screenshot({path:`${out}/${l}-${w}-${n}.png`});
const o=await p.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,document.documentElement.scrollHeight-innerHeight]);console.log(l,n,'overflow x/y',o.join('/'))};
const go=async k=>{const ok=await p.evaluate(k=>{const e=document.querySelector(k);if(e)e.click();return !!e},k);if(!ok)console.log(l,'MISSING',k);await p.waitForTimeout(500)};
await p.goto(`${base}/voyage-des-continents/index.html#prof`);await p.waitForTimeout(700);await s('accueil');await go('#demarrer');await p.waitForTimeout(500);await s('carte');
await go('[data-p="car"]');await p.waitForTimeout(900);await s('car');await go('[data-p="jur"]');await p.waitForTimeout(900);await s('jur');
await go('.site:not(.eco)');await s('espece');await go('#fermer');await go('.site.eco');await s('eco');await go('#fermer');
await go('#quiz');await s('quiz');await go('#fermer');await go('#carnet');await s('carnet');await go('#fermer');
await c.close()}
await b.close()})();
