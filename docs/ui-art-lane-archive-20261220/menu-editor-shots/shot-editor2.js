/* Menu Editor proof drive 2 (2026-10-26): after the font fix.
 * 1) Editor open -> minimize EDITOR panel -> screenshot the live
 *    preview unobstructed. 2) Restore EDITOR -> TEXT panel -> NEW
 *    GAME label to 'NEW GAME (EDITED)' -> SAVE + BACK -> main menu
 *    screenshot showing the edited label (visible on a fresh
 *    profile, unlike CONTINUE which needs a save).
 */
const { spawn } = require("child_process");
const fs = require("fs");

const OUT = "/home/hatch/workspace/mochiichao-work/menu-editor-shots";
const DIST = "/home/hatch/workspace/mochiichao-work/menu-editor-tree/dist/index.html";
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
  const PORT = 9226;
  const chrome = spawn("/opt/meta-chromium/chrome", [
    "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
    "--no-proxy-server", "--allow-file-access-from-files",
    "--window-size=390,844", "--user-data-dir=/home/hatch/workspace/mochiichao-work/menu-editor-shots/chrome-profile2",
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

    await sleep(3000);
    for (let i = 0; i < 20; i++) {
      const found = await ev(`[...document.querySelectorAll('button')].some(x=>(x.innerText||'').includes('NEXT SCENE'))`);
      if (found) break;
      await sleep(500);
    }
    for (let i = 0; i < 3; i++) { await clickBtn("NEXT SCENE"); await sleep(600); }
    await clickBtn("TO TITLE"); await sleep(600);
    await key("Enter", "Enter", 13); await sleep(1200);
    await clickBtn("SETTINGS"); await sleep(800);
    await clickBtn("MENU CREATOR"); await sleep(800);
    await clickBtn("MENU EDITOR"); await sleep(1000);
    await shot("menu-editor-top-fixedfont-20261026");
    // Minimize the EDITOR panel (first Minimize button in DOM) so
    // the live preview shows unobstructed, with the dock bar visible.
    await ev(`(()=>{ const b=document.querySelector('button[aria-label="Minimize panel"]'); if(b){b.click(); return 'minimized';} return 'no-min-btn'; })()`);
    await sleep(800);
    await shot("menu-editor-preview-visible-20261026");
    // Restore EDITOR from the dock, then edit NEW GAME label.
    await ev(`(()=>{ const b=[...document.querySelectorAll('button')].find(x=>(x.innerText||'').includes('MENU EDITOR') && (x.innerText||'').startsWith('▢')); if(b){b.click(); return 'restored';} return 'no-dock-btn'; })()`);
    await sleep(800);
    await clickBtn("TEXT STRINGS"); await sleep(800);
    await shot("menu-editor-text-fixedfont-20261026");
    await ev(`(()=>{ const inp=[...document.querySelectorAll('input')].find(x=>x.value==='NEW GAME'); if(!inp) return 'no-newgame-input'; const set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set; set.call(inp,'NEW GAME (EDITED)'); inp.dispatchEvent(new Event('input',{bubbles:true})); return 'label-set:'+inp.value; })()`);
    await sleep(300);
    await key("Escape", "Escape", 27); await sleep(500);
    await clickBtn("SAVE + BACK TO MAIN MENU"); await sleep(800);
    await key("Escape", "Escape", 27); await sleep(800);
    await clickBtn("CANCEL"); await sleep(800);
    await shot("menu-editor-roundtrip-v2-20261026");
    ws.close();
  } finally {
    chrome.kill("SIGKILL");
  }
})().catch((e) => { console.error("SHOT-FAIL:", e.message); process.exit(1); });
