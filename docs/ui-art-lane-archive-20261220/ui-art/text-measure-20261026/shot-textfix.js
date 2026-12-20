/* Seeded main-menu screenshot for the panel-text fix, 2026-10-26.
 * Seeds mochii_saves_1 so CONTINUE renders, drives BOOT -> INTRO
 * (button clicks) -> TITLE -> MAIN_MENU, screenshots 390x844 and
 * probes button + label + sublabel rects for margin measurement.
 * Usage: node shot-textfix.js  (writes to /tmp/textfix/)
 */
const { spawn } = require("child_process");
const fs = require("fs");
const OUT = "/home/hatch/workspace/mochiichao-work/ui-art/text-measure-20261026/shot-out";
fs.mkdirSync(OUT, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getWs() {
  for (let i = 0; i < 30; i++) {
    try { const j = await (await fetch("http://127.0.0.1:9225/json/version")).json(); return j.webSocketDebuggerUrl; }
    catch { await sleep(500); }
  }
  throw new Error("no debugger endpoint");
}
let seq = 0;
function send(ws, method, params = {}, sessionId) {
  return new Promise((resolve, reject) => {
    const id = ++seq;
    const onMsg = (ev) => {
      const m = JSON.parse(ev.data.toString());
      if (m.id === id) { ws.removeEventListener("message", onMsg); m.error ? reject(new Error(JSON.stringify(m.error))) : resolve(m.result); }
    };
    ws.addEventListener("message", onMsg);
    ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
  });
}
(async () => {
  const chrome = spawn("/opt/meta-chromium/chrome", [
    "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
    "--no-proxy-server", "--allow-file-access-from-files",
    "--window-size=390,844", "--user-data-dir=/home/hatch/workspace/mochiichao-work/ui-art/text-measure-20261026/chrome-profile",
    "--remote-debugging-port=9225", "file:///home/hatch/workspace/mochiichao-work/text-fix-tree/dist/index.html",
  ], { stdio: "ignore" });
  try {
    const wsUrl = await getWs();
    const ws = new WebSocket(wsUrl);
    await new Promise((r) => ws.addEventListener("open", r, { once: true }));
    const pages = await (await fetch("http://127.0.0.1:9225/json/list")).json();
    const page = pages.find((p) => p.type === "page" && p.url.startsWith("file:"));
    if (!page) throw new Error("no page");
    const session = await send(ws, "Target.attachToTarget", { targetId: page.id, flatten: true });
    const sid = session.sessionId;
    await send(ws, "Page.enable", {}, sid);
    await send(ws, "Runtime.enable", {}, sid);
    await send(ws, "Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 1, mobile: true }, sid);
    await sleep(2500);
    // Seed a save, then reload so the menu reads it.
    await send(ws, "Runtime.evaluate", { expression: `localStorage.setItem('mochii_saves_1', JSON.stringify([{timestamp: Date.now(), data:{playerName:'Mars', dex:{mochii:'caught'}, party:[{species:'mochii'}], pc:[], badges:[], wallet:100, currentMap:'Sector 0'}}])); 'seeded'`, returnByValue: true }, sid);
    await send(ws, "Page.reload", {}, sid);
    await sleep(3000);
    const clickBtn = async (substr) => {
      await send(ws, "Runtime.evaluate", { expression: `(()=>{ const b=[...document.querySelectorAll('button')].find(x=>(x.innerText||'').includes('${substr}')); if(b){b.click(); return 'clicked';} return 'NOT-FOUND'; })()`, returnByValue: true }, sid);
    };
    for (let i = 0; i < 20; i++) {
      const found = await send(ws, "Runtime.evaluate", { expression: "[...document.querySelectorAll('button')].some(x=>(x.innerText||'').includes('NEXT SCENE'))", returnByValue: true }, sid);
      if (found.result.value) break;
      await sleep(500);
    }
    for (let i = 0; i < 3; i++) { await clickBtn("NEXT SCENE"); await sleep(600); }
    await clickBtn("TO TITLE"); await sleep(600);
    await send(ws, "Input.dispatchKeyEvent", { type: "keyDown", key: "Enter", code: "Enter", windowsVirtualKeyCode: 13 }, sid);
    await send(ws, "Input.dispatchKeyEvent", { type: "keyUp", key: "Enter", code: "Enter", windowsVirtualKeyCode: 13 }, sid);
    await sleep(1200);
    const probe = async () => {
      const r = await send(ws, "Runtime.evaluate", { expression: `(()=>{ const menu = document.querySelector('[role="menu"]'); if(!menu) return 'NO-MENU'; const textRect=(el)=>{ const tn=[...el.childNodes].filter(n=>n.nodeType===3 && n.textContent.trim()); if(!tn.length) return null; const rg=document.createRange(); rg.setStart(tn[0],0); const last=tn[tn.length-1]; rg.setEnd(last, last.textContent.length); const q=rg.getBoundingClientRect(); return {text: tn.map(n=>n.textContent).join(''), x:Math.round(q.x*10)/10, y:Math.round(q.y*10)/10, w:Math.round(q.width*10)/10, h:Math.round(q.height*10)/10}; }; const out=[]; for(const b of menu.querySelectorAll('button')){ const br=b.getBoundingClientRect(); const divs=[...b.querySelectorAll('div')]; const label=divs[0]; const subs=divs.slice(1).map(d=>textRect(d)).filter(Boolean); const cs=getComputedStyle(label); out.push({text:(b.innerText||'').replace(/\\s+/g,' ').slice(0,60), bx:Math.round(br.x), by:Math.round(br.y), bw:Math.round(br.width), bh:Math.round(br.height), label: label?textRect(label):null, font: cs.fontSize+'/'+cs.fontWeight+'/'+cs.letterSpacing, subs}); } return JSON.stringify(out); })()`, returnByValue: true }, sid);
      return r.result.value;
    };
    const p1 = await probe();
    const s1 = await send(ws, "Page.captureScreenshot", { format: "png" }, sid);
    fs.writeFileSync(`${OUT}/textfix-seeded-20261026.png`, Buffer.from(s1.data, "base64"));
    console.log("PROBE:", p1);
    ws.close();
  } finally { chrome.kill("SIGKILL"); }
})().catch((e) => { console.error("SHOT-FAIL:", e.message); process.exit(1); });
