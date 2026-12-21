// Batch 2772 WALK run0517 CHECK-ONLY — loader check (fresh for this run, WALK-family filter).
// Batch 2772 land is owned by parallel run0515 worker; this check creates no land file.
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
for (const a of ["walk","crouch-walk","walk-formal","walk-carry","walk-zombie","run","jog","sprint","guard","dance","idle","sit","intro","attack-kick (from 143_24)","A_TPose"]) check(a);
// WALK family exhaustive
const walkActs = [...new Set(m.clips.map((c:any)=>c.action).filter((a:string)=>/walk/i.test(a)))].sort();
console.log("walk-family actions in clips:", JSON.stringify(walkActs));
for (const a of walkActs) {
  const matches = m.clips.filter((c:any)=>c.action===a);
  for (const c of matches) console.log("  clip " + c.id + " action=" + c.action + " clip_name=" + c.clip_name + " preview=" + c.preview + " verification=" + c.verification + " frames=" + (c.frames??"?") + " retarget_status=" + (c.retarget_status??"?"));
}
// pending + retarget counts
console.log("pending_not_wired:", JSON.stringify(m.pending_not_wired ?? "field-absent"));
const retargetCounts: Record<string, number> = {};
for (const c of m.clips as any[]) { const k = c.retarget_status ?? "unknown"; retargetCounts[k] = (retargetCounts[k]||0)+1; }
console.log("retarget_status counts:", JSON.stringify(retargetCounts));
console.log("retarget_pending_creatures:", JSON.stringify((m as any).retarget_pending_creatures ?? "field-absent"));
