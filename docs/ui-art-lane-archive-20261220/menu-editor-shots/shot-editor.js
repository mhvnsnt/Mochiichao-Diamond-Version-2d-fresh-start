/* Menu Editor proof drive (2026-10-26): headless Chromium CDP, 390x844.
 * Serves the built dist via file://, drives BOOT -> INTRO -> TITLE ->
 * MAIN_MENU -> SETTINGS -> MENU CREATOR -> MENU EDITOR, then captures:
 * editor-top, cloud panel, live-preview move (unsaved), symbols panel,
 * pause panel, mochioteka current/gen1/gen2, layers panel, library
 * save, and the round-trip main menu (edited label visible).
 * All paths under ~/workspace/mochiichao-work/menu-editor-shots/.
 */
const { spawn } = require("child_process");
const fs = require("fs");

const OUT = "/home/hatch/workspace/mochiichao-work/menu-editor-shots";
const DIST = "/home/hatch/workspace/mochiichao-work/menu-editor-tree/dist/index.html";
fs.mkdirSync(OUT, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function getWs(port) {
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/version`);
      const j = await res.json();
      return j.webSocketDebuggerUrl;
    } catch { await sleep(500); }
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
  const PORT = 9225;
  const chrome = spawn("/opt/meta-chromium/chrome", [
    "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
    "--no-proxy-server", "--allow-file-access-from-files",
    "--window-size=390,844", "--user-data-dir=/home/hatch/workspace/mochiichao-work/menu-editor-shots/chrome-profile",
    `--remote-debugging-port=${PORT}`, `file://${DIST}`,
  ], { stdio: "ignore" });
  try {
    const wsUrl = await getWs(PORT);
    const ws = new WebSocket(wsUrl);
    await new Promise((r) => ws.addEventListener("open", r, { once: true }));
    const pages = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
    const page = pages.find((p) => p.type === "page" && p.url.startsWith("file:"));
    if (!page) throw new Error("no page target");
    const session = await send(ws, "Target.attachToTarget", { targetId: page.id, flatten: true });
    const sid = session.sessionId;
    await send(ws, "Page.enable", {}, sid);
    await send(ws, "Runtime.enable", {}, sid);
    await send(ws, "Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 1, mobile: true }, sid);
    const ev = async (expr) => {
      const r = await send(ws, "Runtime.evaluate", { expression: expr, returnByValue: true }, sid);
      if (r.exceptionDetails) throw new Error("eval failed: " + JSON.stringify(r.exceptionDetails).slice(0, 300));
      return r.result.value;
    };
    const key = async (keyName, code, vk) => {
      await send(ws, "Input.dispatchKeyEvent", { type: "keyDown", key: keyName, code, windowsVirtualKeyCode: vk }, sid);
      await send(ws, "Input.dispatchKeyEvent", { type: "keyUp", key: keyName, code, windowsVirtualKeyCode: vk }, sid);
    };
    const pressEnter = () => key("Enter", "Enter", 13);
    const pressEsc = () => key("Escape", "Escape", 27);
    const pressRight = () => key("ArrowRight", "ArrowRight", 39);
    const clickBtn = async (substr) => {
      const out = await ev(`(()=>{ const b=[...document.querySelectorAll('button')].find(x=>(x.innerText||'').includes('${substr}')); if(b){b.click(); return 'clicked ${substr}';} return 'NOT-FOUND ${substr}'; })()`);
      console.log("CLICK:", out);
      return out;
    };
    const shot = async (name) => {
      const s = await send(ws, "Page.captureScreenshot", { format: "png" }, sid);
      fs.writeFileSync(`${OUT}/${name}.png`, Buffer.from(s.data, "base64"));
      console.log("SHOT:", name, fs.statSync(`${OUT}/${name}.png`).size, "bytes");
    };
    const buttons = async () => ev(`(()=>[...document.querySelectorAll('button')].map(b=>(b.innerText||'').replace(/\\s+/g,' ').slice(0,50)).slice(0,25).join(' | '))()`);

    await sleep(3000);
    for (let i = 0; i < 20; i++) {
      const found = await ev(`[...document.querySelectorAll('button')].some(x=>(x.innerText||'').includes('NEXT SCENE'))`);
      if (found) break;
      await sleep(500);
    }
    for (let i = 0; i < 3; i++) { await clickBtn("NEXT SCENE"); await sleep(600); }
    await clickBtn("TO TITLE"); await sleep(600);
    await pressEnter(); await sleep(1200);
    console.log("MAIN MENU BTNS:", await buttons());
    await clickBtn("SETTINGS"); await sleep(800);
    console.log("SETTINGS BTNS:", await buttons());
    await clickBtn("MENU CREATOR"); await sleep(800);
    console.log("CREATOR BTNS:", await buttons());
    await clickBtn("MENU EDITOR"); await sleep(1000);
    console.log("EDITOR BTNS:", await buttons());
    await shot("menu-editor-top-20261026");

    await clickBtn("MAIN — CLOUD"); await sleep(800);
    await shot("menu-editor-cloud-20261026");
    // Live-preview proof: move FRAME X +30 (3x ArrowRight) WITHOUT saving.
    await clickBtn("FRAME X"); await sleep(300);
    for (let i = 0; i < 3; i++) { await pressRight(); await sleep(300); }
    await shot("menu-editor-live-preview-moved-20261026");
    await pressEsc(); await sleep(500);

    await clickBtn("MAIN — SYMBOLS"); await sleep(800);
    await shot("menu-editor-symbols-20261026");
    await pressEsc(); await sleep(500);

    await clickBtn("PAUSE MENU"); await sleep(800);
    await shot("menu-editor-pause-20261026");
    await pressEsc(); await sleep(500);

    await clickBtn("MOCHIOTEKA"); await sleep(800);
    await shot("menu-editor-mochioteka-current-20261026");
    await clickBtn("DEX LOOK"); await sleep(300);
    await pressRight(); await sleep(800);
    await shot("menu-editor-mochioteka-gen1-20261026");
    await pressRight(); await sleep(800);
    await shot("menu-editor-mochioteka-gen2-20261026");
    await pressEsc(); await sleep(500);

    await clickBtn("MAIN — LAYERS"); await sleep(800);
    await shot("menu-editor-layers-20261026");
    await pressEsc(); await sleep(500);

    await clickBtn("LIBRARY"); await sleep(800);
    await ev(`(()=>{ const inp=[...document.querySelectorAll('input')].find(x=>x.value==='My Menu 1'); if(!inp) return 'name-input-not-found'; const set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set; set.call(inp,'Proof Theme 1'); inp.dispatchEvent(new Event('input',{bubbles:true})); return 'name-set'; })()`);
    await sleep(300);
    await clickBtn("SAVE AS TEMPLATE"); await sleep(800);
    await shot("menu-editor-library-saved-20261026");
    await pressEsc(); await sleep(500);

    // Round-trip proof: edit the CONTINUE label, SAVE + BACK, and
    // screenshot the real main menu showing the edited label.
    await clickBtn("TEXT STRINGS"); await sleep(800);
    await ev(`(()=>{ const inp=[...document.querySelectorAll('input')].find(x=>x.value==='CONTINUE'); if(!inp) return 'no-continue-input'; const set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set; set.call(inp,'CONTINUE (EDITED)'); inp.dispatchEvent(new Event('input',{bubbles:true})); return 'label-set:'+inp.value; })()`);
    await sleep(300);
    await pressEsc(); await sleep(500);
    await clickBtn("SAVE + BACK TO MAIN MENU"); await sleep(800);
    console.log("AFTER EDITOR BACK BTNS:", await buttons());
    await pressEsc(); await sleep(800);
    console.log("AFTER CREATOR BACK BTNS:", await buttons());
    await clickBtn("CANCEL"); await sleep(800);
    console.log("FINAL BTNS:", await buttons());
    await shot("menu-editor-roundtrip-main-menu-20261026");
    ws.close();
  } finally {
    chrome.kill("SIGKILL");
  }
})().catch((e) => { console.error("SHOT-FAIL:", e.message); process.exit(1); });
