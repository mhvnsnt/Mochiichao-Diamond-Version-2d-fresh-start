// Settings path probe: default title -> menu -> SETTINGS -> dump rows -> try TITLE SCREEN cycle -> back to title -> screenshot.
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
const t0 = await ev(`document.body.innerText.slice(0,200)`);
await ev(`window.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter'}))`);
await sleep(1500);
const menuText = await ev(`document.body.innerText.slice(0,300)`);
const clickedSettings = await ev(`(() => {
  const els = [...document.querySelectorAll('button, [role="button"], div')].filter(e => (e.innerText||'').trim() === 'SETTINGS');
  if (!els.length) return 'SETTINGS element not found';
  els[0].click();
  return 'clicked ' + els[0].tagName;
})()`);
await sleep(1500);
const settingsText = await ev(`document.body.innerText.slice(0,2000)`);
const titleRow = await ev(`(() => {
  const all = [...document.querySelectorAll('*')].filter(e => (e.innerText||'').includes('TITLE SCREEN') && e.children.length < 6);
  return all.slice(0,4).map(e => e.tagName + ' :: ' + (e.innerText||'').replace(/\\n/g,' | ').slice(0,160));
})()`);
const cycle = await ev(`(() => {
  const btns = [...document.querySelectorAll('button')];
  const t = btns.find(b => (b.innerText||'').includes('►') || (b.innerText||'').includes('>'));
  // Prefer a button inside/near a TITLE SCREEN row: click the first ►/▶ button on the page if any
  if (t) { t.click(); return 'clicked cycle button: ' + (t.innerText||'').slice(0,60); }
  return 'no cycle button found; buttons: ' + btns.map(b=>(b.innerText||'').slice(0,40)).join(' || ').slice(0,500);
})()`);
await sleep(1200);
const storedAfter = await ev(`localStorage.getItem('mochiichao_player_title_screen_preset')`);
const back = await ev(`(() => {
  const els = [...document.querySelectorAll('button, [role="button"]')].filter(e => /BACK/i.test(e.innerText||''));
  if (!els.length) return 'no BACK button';
  els[0].click();
  return 'clicked BACK: ' + (els[0].innerText||'').slice(0,60);
})()`);
await sleep(1500);
const menuText2 = await ev(`document.body.innerText.slice(0,300)`);
const backToTitle = await ev(`(() => {
  const els = [...document.querySelectorAll('button, [role="button"], div')].filter(e => (e.innerText||'').trim().startsWith('BACK TO TITLE'));
  if (!els.length) return 'no BACK TO TITLE';
  els[0].click();
  return 'clicked BACK TO TITLE';
})()`);
await sleep(2500);
const titleProbe = await ev(`(() => {
  const imgs = [...document.querySelectorAll('img')].map(i => ({src: (i.currentSrc||i.src||'').slice(-60), complete: i.complete, naturalWidth: i.naturalWidth}));
  const vids = [...document.querySelectorAll('video')].map(v => ({src: (v.currentSrc||v.src||'').slice(-60), readyState: v.readyState, paused: v.paused}));
  return {imgs, vids, preset: localStorage.getItem('mochiichao_player_title_screen_preset'), text: document.body.innerText.slice(0,200)};
})()`);
const shot = await send('Page.captureScreenshot', { format: 'png' });
writeFileSync(`${outdir}/settings-swap-title.png`, Buffer.from(shot.data, 'base64'));
const report = { t0, menuText, clickedSettings, settingsText, titleRow, cycle, storedAfter, back, menuText2, backToTitle, titleProbe };
writeFileSync(`${outdir}/settings-swap.json`, JSON.stringify(report, null, 2));
console.log(JSON.stringify(report, null, 2));
ws.close();
process.exit(0);
