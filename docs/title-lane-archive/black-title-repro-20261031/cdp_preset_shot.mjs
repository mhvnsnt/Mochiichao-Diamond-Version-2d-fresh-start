// Preset title screenshot only: set Snow preset, reload, screenshot WITHOUT pressing any key.
import { writeFileSync } from 'node:fs';
const [url, outdir] = process.argv.slice(2);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const targets = await (await fetch('http://127.0.0.1:9223/json/list')).json();
const page = targets.find((t) => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
let seq = 0;
const pending = new Map();
ws.onmessage = (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { res, rej } = pending.get(msg.id);
    pending.delete(msg.id);
    msg.error ? rej(new Error(JSON.stringify(msg.error))) : res(msg.result);
  }
};
function send(method, params = {}) {
  const id = ++seq;
  ws.send(JSON.stringify({ id, method, params }));
  return new Promise((res, rej) => pending.set(id, { res, rej }));
}
await send('Page.enable');
await send('Runtime.enable');
await send('Page.navigate', { url });
await sleep(3500);
await send('Runtime.evaluate', { expression: `localStorage.setItem('mochiichao_player_title_screen_preset','title-snow-yogiferno')`, returnByValue: true });
await send('Page.navigate', { url });
await sleep(5500);
const probe = await send('Runtime.evaluate', { expression: `(() => {
  const imgs = [...document.querySelectorAll('img')].map(i => ({src: (i.currentSrc||i.src||'').slice(-60), complete: i.complete, naturalWidth: i.naturalWidth}));
  const vids = [...document.querySelectorAll('video')].map(v => ({src: (v.currentSrc||v.src||'').slice(-60), readyState: v.readyState, error: v.error ? v.error.code : null, paused: v.paused}));
  const canvases = [...document.querySelectorAll('canvas')].length;
  return {imgs, vids, canvases, preset: localStorage.getItem('mochiichao_player_title_screen_preset'), hasReset: !!document.querySelector('button[aria-label*="Reset title"]'), fallback: document.body.innerText.includes('Preset failed to load')};
})()`, returnByValue: true });
const shot = await send('Page.captureScreenshot', { format: 'png' });
writeFileSync(`${outdir}/preset-title.png`, Buffer.from(shot.data, 'base64'));
writeFileSync(`${outdir}/preset-title.json`, JSON.stringify(probe.result.value, null, 2));
console.log('preset-title probe:', JSON.stringify(probe.result.value));
ws.close();
process.exit(0);
