// Targeted TITLE SCREEN row cycle: menu -> SETTINGS -> click TITLE SCREEN row -> ArrowRight -> read stored -> BACK -> BACK TO TITLE -> screenshot.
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
async function ev(expression) {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true });
  return r.result?.value;
}
await send('Page.enable');
await send('Runtime.enable');
await send('Page.navigate', { url });
await sleep(3500);
await ev(`localStorage.removeItem('mochiichao_player_title_screen_preset')`);
await send('Page.navigate', { url });
await sleep(3500);
await ev(`window.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter'}))`);
await sleep(1200);
await ev(`([...document.querySelectorAll('button, [role="button"], div')].find(e => (e.innerText||'').trim() === 'SETTINGS')||{}).click?.()`);
await sleep(1500);
// Find the TITLE SCREEN row: smallest element whose text starts with TITLE SCREEN and contains Locked Default / a preset name.
const rowInfo = await ev(`(() => {
  const cands = [...document.querySelectorAll('div, li, tr')].filter(e => {
    const t = (e.innerText||'').trim();
    return t.startsWith('TITLE SCREEN') && t.length < 120;
  });
  if (!cands.length) return 'TITLE SCREEN row not found';
  const row = cands[cands.length-1];
  row.click();
  row.dispatchEvent(new MouseEvent('mousedown', {bubbles:true}));
  return 'row: ' + row.tagName + ' :: ' + (row.innerText||'').replace(/\\n/g,' | ');
})()`);
await sleep(600);
await ev(`window.dispatchEvent(new KeyboardEvent('keydown', {key: 'ArrowRight', bubbles: true}))`);
await sleep(800);
await ev(`window.dispatchEvent(new KeyboardEvent('keydown', {key: 'ArrowRight', bubbles: true}))`);
await sleep(800);
const stored = await ev(`localStorage.getItem('mochiichao_player_title_screen_preset')`);
const rowAfter = await ev(`(() => {
  const cands = [...document.querySelectorAll('div, li, tr')].filter(e => {
    const t = (e.innerText||'').trim();
    return t.startsWith('TITLE SCREEN') && t.length < 120;
  });
  return cands.length ? cands[cands.length-1].innerText.replace(/\\n/g,' | ') : 'row gone';
})()`);
await ev(`([...document.querySelectorAll('button, [role="button"]')].find(e => /SAVE \\+ BACK/i.test(e.innerText||''))||{}).click?.()`);
await sleep(1200);
await ev(`([...document.querySelectorAll('button, [role="button"], div')].find(e => (e.innerText||'').trim().startsWith('BACK TO TITLE'))||{}).click?.()`);
await sleep(3000);
const titleProbe = await ev(`(() => {
  const imgs = [...document.querySelectorAll('img')].map(i => ({src: (i.currentSrc||i.src||'').slice(-60), complete: i.complete, naturalWidth: i.naturalWidth}));
  const vids = [...document.querySelectorAll('video')].map(v => ({src: (v.currentSrc||v.src||'').slice(-60), readyState: v.readyState, paused: v.paused}));
  return {imgs, vids, preset: localStorage.getItem('mochiichao_player_title_screen_preset'), hasReset: !!document.querySelector('button[aria-label*="Reset title"]'), fallback: document.body.innerText.includes('Preset failed to load')};
})()`);
const shot = await send('Page.captureScreenshot', { format: 'png' });
writeFileSync(`${outdir}/settings-cycle-title.png`, Buffer.from(shot.data, 'base64'));
const report = { rowInfo, stored, rowAfter, titleProbe };
writeFileSync(`${outdir}/settings-cycle.json`, JSON.stringify(report, null, 2));
console.log(JSON.stringify(report, null, 2));
ws.close();
process.exit(0);
