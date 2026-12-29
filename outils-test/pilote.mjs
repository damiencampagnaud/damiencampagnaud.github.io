// Pilote Google Chrome sans rien installer : les autres essais (*.mjs) s'en servent.
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os';
export async function pilote({ w = 1366, h = 650, reduit = true, tel = false, sans3d = false } = {}) {
 const prof = fs.mkdtempSync(os.tmpdir() + '/pil-'), port = 9400 + Math.floor(Math.random() * 500);
 const c = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', ...(sans3d ? ['--disable-gpu', '--disable-3d-apis'] : ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist']), `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, '--no-first-run', 'about:blank'], { stdio: 'ignore' }); process.on('exit', () => c.kill());
 const delai = setTimeout(() => { console.log('TEMPS DEPASSE'); process.exit(1); }, 170000); delai.unref();
 const dors = t => new Promise(r => setTimeout(r, t)); let L; for (let i = 0; i < 40 && !L; i++) { await dors(300); L = await fetch(`http://127.0.0.1:${port}/json`).then(r => r.json()).catch(() => null); }
 const ws = new WebSocket(L.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let n = 0; const att = {}, err = [];
 ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) return att[d.id](d.result ?? d.error); if (d.method === 'Runtime.exceptionThrown') err.push('EXC ' + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text).slice(0, 220)); else if (d.method === 'Network.responseReceived' && d.params.response.status >= 400) err.push(d.params.response.status + ' ' + d.params.response.url.replace(/.*8770/, '')); else if (d.method === 'Runtime.consoleAPICalled' && /error|warn/.test(d.params.type)) err.push(d.params.type + ' ' + d.params.args.map(a => a.value ?? a.description).join(' ').slice(0, 160)); };
 const cmd = (method, params = {}) => new Promise(r => { att[++n] = r; ws.send(JSON.stringify({ id: n, method, params })); });
 const js = async e => { const r = await cmd('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) err.push('JS ' + (r.exceptionDetails.exception?.description || '').slice(0, 200)); return r.result?.value; };
 for (const d of ['Runtime', 'Page', 'Network']) await cmd(d + '.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: tel });
 if (reduit) await cmd('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
 const va = async (hash = '', q = '', pause = 1500) => { await cmd('Page.navigate', { url: `http://localhost:8770/voyage-des-continents/index.html?p=${Date.now()}${q}${hash}` }); await dors(pause); };
 const photo = async f => fs.writeFileSync(f, Buffer.from((await cmd('Page.captureScreenshot', { format: 'png' })).data, 'base64'));
 const attend = async (e, t = 12000) => { const T = Date.now(); while (Date.now() - T < t) { if (await js(`!!(${e})`)) return true; await dors(120); } err.push('ATTENTE ' + e); return false; };
 const clic = async s => { const p = await js(`(()=>{const e=document.querySelector(${JSON.stringify(s)});if(!e)return null;const r=e.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})()`); if (!p) { err.push('ABSENT ' + s); return false; } for (const type of ['mousePressed', 'mouseReleased']) await cmd('Input.dispatchMouseEvent', { type, x: p[0], y: p[1], button: 'left', clickCount: 1 }); return true; };
 const fin = async () => { ws.close(); c.kill(); await dors(400); fs.rmSync(prof, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); };
 return { cmd, js, va, photo, attend, clic, dors, err, fin };
}
