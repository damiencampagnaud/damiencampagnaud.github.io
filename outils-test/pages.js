// Vérifie les pages du site telles qu'elles seront servies par GitHub Pages : node pages.js <dossier du dépôt>
const s=require('fs').readFileSync(__dirname+'/jeu.js','utf8');eval(s.slice(s.indexOf('const {chromium}'),s.indexOf('(async')).replace(/const /g,'var '));
(async()=>{const root=require('path').resolve(process.argv[2]),b=await chromium.launch({executablePath:exe}),p=await b.newPage({viewport:{width:1366,height:700}});let bad=0;const no=(...a)=>{bad++;console.log('PROBLEM',...a)};
await p.route(u=>u.hostname==='site.test',r=>{const u=new URL(r.request().url());let f=root+decodeURIComponent(u.pathname);if(f.endsWith('/'))f+='index.html';fs.existsSync(f)&&fs.statSync(f).isFile()?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
p.on('pageerror',e=>no('PAGEERROR',e.message));p.on('response',r=>r.status()>399&&!/\/3d\/(vitrines|especes3d)\/\w+\.js$/.test(r.url())&&no(r.status(),r.url()));
await p.goto('http://site.test/v2/');await p.waitForURL('http://site.test/');
for(const page of ['','ressources/','publications/','contact/']){await p.goto(`http://site.test/${page}`);await p.waitForLoadState('networkidle');
 for(const h of await p.evaluate(()=>[...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>h.startsWith('http://site.test')))){const f=root+decodeURIComponent(new URL(h).pathname);if(!fs.existsSync(f))no(page,'lien cassé',h)}
 console.log(page,await p.evaluate(()=>[document.title,document.querySelectorAll('a[href]').length,document.querySelector('meta[name=robots]')?.content,[...document.images].filter(i=>!i.complete||!i.naturalWidth).length].join(' | ')))}
await p.goto('http://site.test/voyage-des-continents/');await p.click('#demarrer');await p.waitForTimeout(4000);
console.log('jeu',await p.evaluate(()=>[document.title,document.querySelectorAll('.site').length,Object.keys(localStorage).join()].join(' | ')));
await p.screenshot({path:__dirname+'/captures/pages-jeu.png'});await b.close();console.log(bad?bad+' problem(s)':'PASS')})().catch(e=>{console.log('FAIL',e.message);process.exit(1)});
