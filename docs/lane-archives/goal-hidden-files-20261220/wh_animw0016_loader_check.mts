// animw0016 scheduled check 2026-12-05 01:47 CST — GUARD family loader check.
import { loadManifest, playClip, pendingReason, listActions } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("clips:", m.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(m, slot);
  let ok = 0;
  for (const a of acts) { if (playClip(m, slot, a)) ok++; }
  console.log(slot, "actions:", acts.length, "resolve:", ok + "/" + acts.length);
}
function check(slot: string, action: string) {
  const r = playClip(m, slot, action);
  if (!r) { console.log(slot + " " + action + " => null | pendingReason: " + JSON.stringify(pendingReason(m, action))); return; }
  const c = r.clip;
  console.log(slot + " " + action + " => " + c.id + " | " + c.clip_name + " | frames " + (c.frames ?? "?") + " | " + c.verification + " | " + (c.preview ?? "no-preview"));
}
for (const slot of ["human-player", "human-npc"]) {
  for (const a of ["guard","guard-sword","walk","run","dance","idle","sit","attack-punch","intro","attack-kick (from 143_24)","A_TPose"]) check(slot, a);
}
for (const c of m.clips.filter((c: any) => c.action === "guard" || c.action === "guard-sword")) {
  console.log("clip " + c.action + " => " + c.id + " | " + c.clip_name + " | frames " + (c.frames ?? "?") + " | " + c.verification + " | " + (c.preview ?? "no-preview"));
}
console.log("retarget: pending=" + m.clips.filter((c: any) => c.retarget_status === "pending").length);
