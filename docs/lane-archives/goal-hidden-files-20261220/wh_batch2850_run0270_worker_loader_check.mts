// Batch 2850 RUN loader check (run0270 worker)
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
import * as fs from "node:fs";

const m = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("clips_total=" + m.clips.length);
console.log("pending_not_wired=" + m.pending_not_wired.length + " actions=" + m.pending_not_wired.map(p=>p.action).join(","));
const rt = JSON.parse(fs.readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/retarget-manifest.json","utf-8"));
console.log("retarget_keys=" + Object.keys(rt).join(","));
if (Array.isArray(rt)) console.log("retarget_len=" + rt.length);
else if (Array.isArray(rt.clips)) console.log("retarget_clips=" + rt.clips.length);
else if (rt.entries) console.log("retarget_entries=" + Object.keys(rt.entries).length);
const counts: Record<string,number> = {};
for (const c of m.clips) counts[c.retarget_status]=(counts[c.retarget_status]||0)+1;
console.log("wiring_retarget_status=" + JSON.stringify(counts));
for (const slot of ["human-player","human-npc"]) {
  const acts = listActions(m, slot);
  let resolved = 0;
  for (const a of acts) if (playClip(m, slot, a)) resolved++;
  console.log(slot + " actions=" + acts.length + " resolved=" + resolved + " list=" + acts.join(","));
}
for (const slot of ["human-player","human-npc"]) {
  const r = playClip(m, slot, "run");
  console.log("RUN first-resolved " + slot + "=" + (r ? r.clip.id + " | " + r.clip.clip_name + " | " + r.path + " | preview=" + r.clip.preview + " | verif=" + r.clip.verification : "null"));
}
const strict = m.clips.filter(c=>c.action==="run");
console.log("strict_run_clips=" + strict.length);
for (const c of strict) console.log("  RUNCLIP " + c.id + " | " + c.clip_name + " | chars=" + c.characters.join("+") + " | staged=" + c.staged_path + " | preview=" + c.preview + " | verif=" + c.verification + " | frames=" + (c.frames||""));
for (const a of ["intro","attack-kick","A_TPose","attack-kick (from 143_24)"]) {
  console.log("pending[" + a + "]=" + (pendingReason(m,a) ?? "null"));
  console.log("playClip human-player[" + a + "]=" + (playClip(m,"human-player",a) ? "RESOLVED" : "null"));
}
