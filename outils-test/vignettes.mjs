// Les images des écosystèmes sur la carte : node vignettes.mjs [vitrine ou vitrine:animal ...]   Sans nom : toutes. Avec un animal : vue rapprochée de lui. Écrit milieux/v-<vitrine>.webp (960 x 540)
// Cadrée sans le socle ni sa règle. À relancer pour une vitrine dont le décor ou les animaux changent. Il faut Google Chrome et le serveur site-principal.
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os';
const ici = import.meta.dirname, prof = fs.mkdtempSync(os.tmpdir() + '/vignettes-'), port = 9400 + Math.floor(Math.random() * 400), base = 'http://localhost:8770/voyage-des-continents/index.html';
const c = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, '--no-first-run', 'about:blank'], { stdio: 'ignore' }); process.on('exit', () => c.kill());
const dors = t => new Promise(r => setTimeout(r, t)); let L; for (let i = 0; i < 40 && !L; i++) { await dors(300); L = await fetch(`http://127.0.0.1:${port}/json`).then(r => r.json()).catch(() => null); }
const ws = new WebSocket(L.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let n = 0; const att = {};
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) att[d.id](d.result); };
const cmd = (method, params = {}) => new Promise(r => { att[++n] = r; ws.send(JSON.stringify({ id: n, method, params })); }), js = async e => (await cmd('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true })).result?.value;
await cmd('Page.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
await cmd('Page.navigate', { url: base }); await dors(1500);
const ids = process.argv.length > 2 ? process.argv.slice(2) : await js('ETAPES.flatMap(e => (e.vitrines || []).map(v => v.id))'); let ko = 0;
for (const [id, bete] of ids.map(x => (x === 'baltique' ? 'baltique:orthoceras' : x).split(':'))) { await cmd('Page.navigate', { url: `${base}?v=${Date.now()}#vitrine-${id}` }); let ok = false; for (let i = 0; i < 40 && !ok; i++) { await dors(400); ok = await js(`!!document.querySelector('.repere3d') && !document.querySelector('#montage')`); }
  if (!ok) { ko++; console.log('KO', id); continue; }
  if (bete) await js(`document.querySelector('.bornes [data-v="${bete}"]').click()`);
  await js(`document.head.insertAdjacentHTML('beforeend', '<style>.vitrine>:not(.verre),.reperes3d,.fermer{visibility:hidden!important}</style>')`); await dors(2600);
  const f = `${ici}/../voyage-des-continents/milieux/v-${id}.webp`, clip = { x: 160, y: 30, width: 960, height: 540, scale: 1 };
  fs.writeFileSync(f, Buffer.from((await cmd('Page.captureScreenshot', { format: 'webp', quality: 78, clip })).data, 'base64')); console.log(id, Math.round(fs.statSync(f).size / 1024) + ' Ko'); }
ws.close(); c.kill(); await dors(500); fs.rmSync(prof, { recursive: true, force: true }); process.exit(ko);
