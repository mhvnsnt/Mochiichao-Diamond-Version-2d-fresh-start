// CDP repro for black start screen: default title + Snow preset title.
// Usage: node cdp_black.mjs <dist-index-file-url> <outdir> <mode>
// mode: default | preset | settings
// Assumes Chrome running with --remote-debugging-port=9223.
import { writeFileSync } from 'node:fs';

const [url, outdir, mode] = process.argv.slice(2);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const targets = await (await fetch('http://127.0.0.1:9223/json/list')).json();
const page = targets.find((t) => t.type === 'page');
if (!page) throw new Error('no page target');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
let seq = 0;
const pending = new Map();
const consoleLogs = [];
const failedReqs = [];
ws.onmessage = (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { res, rej } = pending.get(msg.id);
    pending.delete(msg.id);
    msg.error ? rej(new Error(JSON.stringify(msg.error))) : res(msg.result);
  }
  if (msg.method === 'Runtime.consoleAPICalled') {
    consoleLogs.push(msg.params.args.map((a) => a.value ?? a.description ?? a.type).join(' '));
  }
  if (methodIs(msg, 'Runtime.exceptionThrown')) {
    consoleLogs.push('EXCEPTION: ' + (msg.params.exceptionDetails?.exception?.description ?? JSON.stringify(msg.params.exceptionDetails).slice(0, 500)));
  }
  if (msg.method === 'Network.requestFailed') {
    failedReqs.push(msg.params.request.url + ' :: ' + msg.params.errorText);
  }
};
function methodIs(msg, m) { return msg.method === m; }
function send(method, params = {}) {
  const id = ++seq;
  ws.send(JSON.stringify({ id, method, params }));
  return new Promise((res, rej) => pending.set(id, { res, rej }));
}
await send('Page.enable');
await send('Runtime.enable');
await send('Network.enable');
await send('Page.navigate', { url });
await sleep(4000); // BOOT 2500ms auto-advance + render

async function evaluate(expression) {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true });
  return r.result?.value;
}

if (mode === 'preset') {
  // Set preset BEFORE the title renders: set key, reload, wait for TITLE.
  await evaluate(`localStorage.setItem('mochiichao_player_title_screen_preset','title-snow-yogiferno')`);
  await send('Page.navigate', { url });
  await sleep(5000);
}

const probe = await evaluate(`(() => {
  const imgs = [...document.querySelectorAll('img')].map(i => ({src: (i.currentSrc||i.src||'').slice(-80), complete: i.complete, naturalWidth: i.naturalWidth, rect: (()=>{const r=i.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];})()}));
  const vids = [...document.querySelectorAll('video')].map(v => ({src: (v.currentSrc||v.src||'').slice(-80), readyState: v.readyState, error: v.error ? v.error.code : null, paused: v.paused}));
  const canvases = [...document.querySelectorAll('canvas')].map(c => { const r=c.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height), Math.round(r.x), Math.round(r.y)]; });
  const bodyBg = getComputedStyle(document.body).backgroundColor;
  const text = document.body.innerText.slice(0, 400);
  const hasReset = !!document.querySelector('button[aria-label*="Reset title"]');
  const hasFallbackNote = document.body.innerText.includes('Preset failed to load');
  const preset = localStorage.getItem('mochiichao_player_title_screen_preset');
  return {imgs, vids, canvases, bodyBg, text, hasReset, hasFallbackNote, preset, url: location.href};
})()`);

if (mode === 'preset') {
  // Press a key to confirm advance still works, then capture state after.
  await evaluate(`window.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter'}))`);
  await sleep(1500);
  const after = await evaluate(`document.body.innerText.slice(0,200)`);
  probe.afterKeyText = after;
}

const shot = await send('Page.captureScreenshot', { format: 'png' });
writeFileSync(`${outdir}/${mode}.png`, Buffer.from(shot.data, 'base64'));
writeFileSync(`${outdir}/${mode}.json`, JSON.stringify({ probe, consoleLogs, failedReqs }, null, 2));
console.log(mode, 'probe:', JSON.stringify(probe).slice(0, 2000));
console.log(mode, 'console:', consoleLogs.length, 'failedReqs:', failedReqs.length);
ws.close();
process.exit(0);
