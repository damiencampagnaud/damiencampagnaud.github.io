const {chromium}=require('playwright-core');const fs=require('fs'),os=require('os');
const dir=os.homedir()+'/Library/Caches/ms-playwright/';
const find=d=>{for(const f of fs.readdirSync(d,{withFileTypes:true})){const p=d+'/'+f.name;if(f.isDirectory()){const r=find(p);if(r)return r}else if(/^(Chromium|Google Chrome for Testing|chrome-headless-shell|headless_shell)$/.test(f.name))return p}};
const exe=find(dir+fs.readdirSync(dir).filter(x=>/^chromium(_headless_shell)?-/.test(x)).sort().pop());
(async()=>{const b=await chromium.launch({executablePath:exe});await Promise.all(['strates'].map(async l=>{const p=await b.newPage();await p.goto('http://localhost:8770/voyage-des-continents/'+l+'.html');
const r=await p.evaluate(()=>{const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
const rgb=(v,h)=>{const e=document.createElement('i');e.style.color=`var(${v})`;h.append(e);const c=getComputedStyle(e).color;e.remove();cv.clearRect(0,0,1,1);cv.fillStyle=c;cv.fillRect(0,0,1,1);return cv.getImageData(0,0,1,1).data};
const L=c=>[0,1,2].map(i=>c[i]/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0);
const d=document.querySelector('dialog'),out=[];
for(const [n,h] of [['page',document.body],['dialog',d]])for(const [f,g] of [['--encre','--fond'],['--doux','--fond'],['--encre','--carte'],['--doux','--carte'],['--encre','--champ'],['--accent','--carte'],['--sur-accent','--accent'],['--sur-jeton','--jeton'],['--ok','--ok-fond'],['--essai','--essai-fond'],['--alerte','--alerte-fond'],['--encre-plaque','--plaque']]){
if(n=='dialog'&&g=='--fond'||n=='page'&&g=='--carte'&&getComputedStyle(h).getPropertyValue('--encre')!==getComputedStyle(d).getPropertyValue('--encre'))continue;
const a=L(rgb(f,h)),z=L(rgb(g,h)),c=(Math.max(a,z)+.05)/(Math.min(a,z)+.05);if(c<4.5)out.push(`${n} ${f} on ${g} ${c.toFixed(2)}`)}return out});
console.log(l,r.length?r.join(' | '):'all pairs >= 4.5')}));await b.close()})();
