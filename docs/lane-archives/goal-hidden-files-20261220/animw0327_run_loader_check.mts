// animw0327 (2026-11-28 03:27 CST animation-wiring-continue) — RUN-family loader check, read-only.
// Adapted from wh_batch2748_run0320_loader_check.mts with RUN-family filter. Does not write manifest/loader.
import { loadManifest, playClip, pendingReason, listActions } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("clips:", m.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(m, slot);
  let ok = 0;
  for (const a of acts) { if (playClip(m, slot, a)) ok++; }
  console.log(slot, "actions:", acts.length, "resolve:", ok + "/" + acts.length);
}
function check(action: string) {
  const r = playClip(m, "human-player", action);
  if (!r) { console.log(action + " => null | pendingReason: " + JSON.stringify(pendingReason(m, action))); return; }
  const c = r.clip;
  console.log(action + " => " + c.id + " | " + c.clip_name + " | frames " + (c.frames ?? "?") + " | " + c.verification + " | " + (c.preview ?? "no-preview"));
}
for (const a of ["run","jog","walk","guard","dance","idle","intro","attack-kick (from 143_24)","A_TPose"]) check(a);
const runActs = [...new Set(m.clips.map((c:any)=>c.action).filter((a:string)=>/run|jog|sprint/i.test(a)))].sort();
console.log("run-family actions in clips:", JSON.stringify(runActs));
for (const a of runActs) {
  const matches = m.clips.filter((c:any)=>c.action===a);
  for (const c of matches) console.log("  clip " + c.id + " action=" + c.action + " clip_name=" + c.clip_name + " preview=" + c.preview + " verification=" + c.verification + " frames=" + (c.frames??"?") + " staged=" + c.staged_path);
}
