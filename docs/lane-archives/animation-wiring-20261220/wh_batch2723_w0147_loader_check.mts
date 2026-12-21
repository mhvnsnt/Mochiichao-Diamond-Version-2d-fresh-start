// Batch 2723 GUARD w0147 run — loader check (fresh for this run).
import { loadManifest, playClip, pendingReason, listActions } from "./wiring-loader.ts";
const m = loadManifest("./wiring-manifest.json");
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
for (const a of ["guard","guard-sword","run","jog","walk","walk-formal","walk-carry","walk-zombie","dance","idle","sit","attack-punch","sit-enter","sit-exit","talk","attack-pistol-shoot","intro","attack-kick (from 143_24)","A_TPose"]) check(a);
