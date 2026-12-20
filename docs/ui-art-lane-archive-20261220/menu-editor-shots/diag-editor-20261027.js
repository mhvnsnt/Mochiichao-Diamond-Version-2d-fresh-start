/* Diagnostic: navigate to the Menu Editor and dump console errors + body text. */
const { spawn } = require("child_process");
const fs = require("fs");
const DIST = "/home/hatch/workspace/mochiichao-work/menu-editor-tree/dist/index.html";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getWs(port) {
  for (let i = 0; i < 40; i++) {
    try { const j = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); return j.webSocketDebuggerUrl; }
    catch { await sleep(500); }
  }
  throw new Error("no debugger endpoint");
}
let seq = 0;
const msgs = [];
function send(ws, method, params = {}, sessionId) {
  return new Promise((resolve, reject) => {
    const id = ++seq;
    const onMsg = (ev) => {
      const m = JSON.parse(ev.data.toString());
      if (m.method === "Runtime.consoleAPICalled") {
        const args = (m.params.args || []).map((a) => a.value ?? a.description ?? a.type).join(" ");
        msgs.push(`CONSOLE.${m.params.type}: ${args.slice(0, 500)}`);
      }
      if (m.method === "Runtime.exceptionThrown") {
        msgs.push(`EXCEPTION: ${JSON.stringify(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text || "").slice(0, 500)}`);
      }
      if (m.id === id) { ws.removeEventListener("message", onMsg); m.error ? reject(new Error(JSON.stringify(m.error))) : resolve(m.result); }
    };
    ws.addEventListener("message", onMsg);
    ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
  });
}
(async () => {
  const PORT = 9229;
  const chrome = spawn("/opt/meta-chromium/chrome", [
    "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
    "--no-proxy-server", "--allow-file-access-from-files",
    "--window-size=390,844", "--user-data-dir=/home/hatch/workspace/mochiichao-work/menu-editor-shots/chrome-profile-diag2",
    `--remote-debugging-port=${PORT}`, `file://${DIST}`,
  ], { stdio: "ignore" });
  try {
    const wsUrl = await getWs(PORT);
    const ws = new WebSocket(wsUrl);
    await new Promise((r) => ws.addEventListener("open", r, { once: true }));
    const pages = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
    const page = pages.find((p) => p.type === "page" && p.url.startsWith("file:"));
    const session = await send(ws, "Target.attachToTarget", { targetId: page.id, flatten: true });
    const sid = session.sessionId;
    await send(ws, "Page.enable", {}, sid);
    await send(ws, "Runtime.enable", {}, sid);
    await send(ws, "Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 1, mobile: true }, sid);
    const ev = async (expr) => {
      const r = await send(ws, "Runtime.evaluate", { expression: expr, returnByValue: true }, sid);
      if (r.exceptionDetails) return "EVAL-EX: " + JSON.stringify(r.exceptionDetails).slice(0, 300);
      return r.result.value;
    };
    const key = async (keyName, code, vk) => {
      await send(ws, "Input.dispatchKeyEvent", { type: "keyDown", key: keyName, code, windowsVirtualKeyCode: vk }, sid);
      await send(ws, "Input.dispatchKeyEvent", { type: "keyUp", key: keyName, code, windowsVirtualKeyCode: vk }, sid);
    };
    const clickBtn = async (substr) => ev(`(()=>{ const b=[...document.querySelectorAll('button')].find(x=>(x.innerText||'').includes('${substr}')); if(b){b.click(); return 'clicked ${substr}';} return 'NOT-FOUND ${substr}'; })()`);
    await sleep(3000);
    for (let i = 0; i < 20; i++) {
      if (await ev(`[...document.querySelectorAll('button')].some(x=>(x.innerText||'').includes('NEXT SCENE'))`)) break;
      await sleep(500);
    }
    for (let i = 0; i < 3; i++) { await clickBtn("NEXT SCENE"); await sleep(600); }
    await clickBtn("TO TITLE"); await sleep(600);
    await key("Enter", "Enter", 13); await sleep(1200);
    await clickBtn("SETTINGS"); await sleep(800);
    await clickBtn("MENU CREATOR"); await sleep(800);
    console.log("BEFORE EDITOR body:", await ev(`document.body.innerText.replace(/\\s+/g,' ').slice(0,300)`));
    await clickBtn("MENU EDITOR"); await sleep(1500);
    console.log("AFTER EDITOR body:", await ev(`document.body.innerText.replace(/\\s+/g,' ').slice(0,500)`));
    console.log("AFTER EDITOR html len:", await ev(`document.body.innerHTML.length`));
    console.log("AFTER EDITOR buttons:", await ev(`[...document.querySelectorAll('button')].length`));
    console.log("ROOT html:", await ev(`(document.getElementById('root')?.innerHTML || 'NO-ROOT').slice(0,500)`));
    console.log("=== MESSAGES ===");
    msgs.forEach((m) => console.log(m));
    ws.close();
  } finally { chrome.kill("SIGKILL"); }
})().catch((e) => { console.error("DIAG-FAIL:", e.message); process.exit(1); });
