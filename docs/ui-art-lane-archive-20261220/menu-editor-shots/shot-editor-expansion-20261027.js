/* Menu Editor EXPANSION proof drive (2026-10-27): headless Chromium CDP, 390x844.
 * Serves the built dist via file://, drives BOOT -> INTRO -> TITLE ->
 * MAIN_MENU -> SETTINGS -> MENU CREATOR -> MENU EDITOR, then captures:
 * 1. editor-depth-pinch-scale-20261027: control bar scale readout (150%),
 *    ghosted PANELS panel, live preview behind.
 * 2. editor-mid-drag-20261027: PANELS panel MID-DRAG (pointerdown +
 *    pointermove dispatched, screenshot BEFORE pointerup, then released).
 * 3. editor-library-depth-20261027: search + kind chips + rename /
 *    duplicate / update + piece rows on a saved entry.
 * 4. editor-per-line-style-20261027: new PANELS rows (label color /
 *    outline / font / align / margins) + left-aligned preview.
 * 5. editor-retro-access-20261027: RETRO_OPTIONS panel rows.
 * 6. editor-access-20261027 (bonus): ACCESSIBILITY panel rows.
 * All paths under ~/workspace/mochiichao-work/menu-editor-shots/.
 * Fresh chrome profile (expansion-profile) so no preset residue.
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
  const PORT = 9226;
  const chrome = spawn("/opt/meta-chromium/chrome", [
    "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
    "--no-proxy-server", "--allow-file-access-from-files",
    "--window-size=390,844", "--user-data-dir=/home/hatch/workspace/mochiichao-work/menu-editor-shots/chrome-profile-expansion2",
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
    await clickBtn("SETTINGS"); await sleep(800);
    await clickBtn("MENU CREATOR"); await sleep(800);
    await clickBtn("MENU EDITOR"); await sleep(1000);
    console.log("EDITOR BTNS:", await buttons());

    // --- Shot 1: pinch-scale. Open PANELS, ghost it, set preview scale 150%.
    await clickBtn("MAIN — PANELS"); await sleep(800);
    console.log("GHOST:", await ev(`(()=>{ const gs=[...document.querySelectorAll('button[aria-label*="Ghost panel"]')]; if(!gs.length) return 'no-ghost-btn'; gs[gs.length-1].click(); return 'ghosted-last-panel'; })()`));
    await sleep(400);
    console.log("SCALE:", await ev(`(()=>{ const r=document.querySelector('input[aria-label="Preview scale"]'); if(!r) return 'no-range'; const set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set; set.call(r,'150'); r.dispatchEvent(new Event('input',{bubbles:true})); r.dispatchEvent(new Event('change',{bubbles:true})); return 'scale-set:'+r.value; })()`));
    await sleep(600);
    await shot("editor-depth-pinch-scale-20261027");

    // --- Shot 2: mid-drag. Pointerdown on PANELS header, move, shot BEFORE up.
    console.log("DRAG:", await ev(`(()=>{
      const headers=[...document.querySelectorAll('div')].filter(d=>d.className.includes('cursor-grab') && (d.innerText||'').includes('☰ PANELS'));
      if(!headers.length) return 'no-panels-header';
      const h=headers[headers.length-1]; const r=h.getBoundingClientRect();
      const cx=r.left+r.width/2, cy=r.top+r.height/2;
      window.__dragStart={x:cx,y:cy};
      h.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,clientX:cx,clientY:cy,pointerId:1,buttons:1}));
      window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,clientX:cx+60,clientY:cy+80,pointerId:1,buttons:1}));
      window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,clientX:cx+60,clientY:cy+80,pointerId:1,buttons:1}));
      return 'drag-moved-to '+(cx+60)+','+(cy+80);
    })()`));
    await sleep(400);
    await shot("editor-mid-drag-20261027");
    // Release the drag now that the mid-drag frame is captured.
    await ev(`(()=>{ const s=window.__dragStart||{x:200,y:200}; window.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,clientX:s.x+60,clientY:s.y+80,pointerId:1,buttons:0})); return 'released'; })()`);
    await sleep(500);
    await pressEsc(); await sleep(500);

    // --- Shot 3: library depth. Save a template, then search + filter it.
    await clickBtn("LIBRARY"); await sleep(800);
    await ev(`(()=>{ const inp=[...document.querySelectorAll('input')].find(x=>x.placeholder==='' && x.value==='My Menu 1'); const t=inp||[...document.querySelectorAll('input')].find(x=>x.value==='My Menu 1'); if(!t) return 'name-input-not-found'; const set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set; set.call(t,'Depth Theme 1'); t.dispatchEvent(new Event('input',{bubbles:true})); return 'name-set'; })()`);
    await sleep(300);
    await clickBtn("SAVE AS TEMPLATE"); await sleep(800);
    await ev(`(()=>{ const s=document.querySelector('input[placeholder*="Search library"]'); if(!s) return 'no-search'; const set=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set; set.call(s,'Depth'); s.dispatchEvent(new Event('input',{bubbles:true})); return 'search-set'; })()`);
    await sleep(300);
    await ev(`(()=>{ const chip=[...document.querySelectorAll('button')].find(b=>(b.innerText||'').trim()==='TEMPLATE'); if(!chip) return 'no-chip'; chip.click(); return 'chip-template'; })()`);
    await sleep(500);
    // Scroll the library panel body so entry rows (RENAME/DUPLICATE/UPDATE) show.
    await ev(`(()=>{ const panels=[...document.querySelectorAll('div')].filter(d=>d.className.includes('overflow-y-auto') && (d.innerText||'').includes('SAVE AS PIECE')); if(!panels.length) return 'no-lib-scroll'; panels[0].scrollTop=panels[0].scrollHeight; return 'scrolled'; })()`);
    await sleep(400);
    await shot("editor-library-depth-20261027");
    await pressEsc(); await sleep(500);

    // --- Shot 4: per-line style. PANELS rows incl. LABEL COLOR / ALIGN.
    await clickBtn("MAIN — PANELS"); await sleep(800);
    await ev(`(()=>{ const panels=[...document.querySelectorAll('div')].filter(d=>d.className.includes('overflow-y-auto') && (d.innerText||'').includes('CONTINUE LABEL COLOR')); if(!panels.length) return 'no-panels-scroll'; panels[0].scrollTop=260; return 'panels-scrolled-to-align'; })()`);
    await sleep(400);
    await shot("editor-per-line-style-20261027");
    await pressEsc(); await sleep(500);

    // --- Shot 5: retro options.
    await clickBtn("RETRO OPTIONS"); await sleep(800);
    await shot("editor-retro-access-20261027");
    await pressEsc(); await sleep(500);

    // --- Bonus: accessibility panel.
    await clickBtn("ACCESSIBILITY"); await sleep(800);
    await shot("editor-access-20261027");
    await pressEsc(); await sleep(500);

    ws.close();
  } finally {
    chrome.kill("SIGKILL");
  }
})().catch((e) => { console.error("SHOT-FAIL:", e.message); process.exit(1); });
