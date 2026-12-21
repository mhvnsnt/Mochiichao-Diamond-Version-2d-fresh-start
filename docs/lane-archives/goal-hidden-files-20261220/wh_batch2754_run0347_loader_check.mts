// Batch 2754 DANCE run0347 independent re-check (this run, 03:47 scheduled animation-wiring-continue).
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
  if (!r) { console.log(action + " => null | pendingReason present: " + (pendingReason(m, action) ? "yes" : "no")); return; }
  const c = r.clip;
  console.log(action + " => " + c.id + " | " + c.clip_name + " | frames " + (c.frames ?? "?") + " | " + c.verification + " | " + (c.preview ?? "no-preview"));
}
for (const a of ["dance","run","walk","guard","intro","attack-kick (from 143_24)","A_TPose"]) check(a);
const danceActs = [...new Set(m.clips.map((c:any)=>c.action).filter((a:string)=>/dance/i.test(a)))].sort();
console.log("dance-family actions in clips:", JSON.stringify(danceActs));
for (const a of danceActs) {
  const matches = m.clips.filter((c:any)=>c.action===a);
  for (const c of matches) console.log("  clip " + c.id + " action=" + c.action + " clip_name=" + c.clip_name + " preview=" + c.preview + " verification=" + c.verification + " frames=" + (c.frames??"?"));
}
