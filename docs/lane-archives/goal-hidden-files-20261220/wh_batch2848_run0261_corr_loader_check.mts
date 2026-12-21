import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
import * as fs from "node:fs";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log(`clips_total=${manifest.clips.length}`);
console.log(`pending_not_wired_count=${manifest.pending_not_wired?.length ?? 0}`);
console.log(`pending_not_wired_actions=${(manifest.pending_not_wired||[]).map((p:any)=>p.action).join(",")}`);
const retarget = JSON.parse(fs.readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/retarget-manifest.json","utf-8"));
if (Array.isArray(retarget.clips)) console.log(`retarget_clips=${retarget.clips.length}`);
console.log(`retarget_counts=${JSON.stringify(retarget.counts||{})}`);
const rtCounts:any={};
for (const c of manifest.clips) rtCounts[c.retarget_status]=(rtCounts[c.retarget_status]||0)+1;
console.log(`wiring_retarget_status=${JSON.stringify(rtCounts)}`);
for (const slot of ["human-player","human-npc"]) {
  const actions=listActions(manifest, slot);
  let resolved=0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(`slot=${slot} actions=${actions.length} resolved=${resolved}`);
}
for (const slot of ["human-player","human-npc"]) {
  const r=playClip(manifest, slot, "guard");
  if (!r) console.log(`GUARD slot=${slot} result=null`);
  else console.log(`GUARD slot=${slot} id=${r.clip.id} clip_name=${r.clip.clip_name} frames=${r.clip.frames??""} verification=${r.clip.verification} preview=${r.clip.preview} path=${r.path}`);
}
manifest.clips.forEach((c:any, idx:number)=>{
  if (c.action==="guard") console.log(`strict_guard index=${idx} id=${c.id} clip_name=${c.clip_name} frames=${c.frames??""} verification=${c.verification} preview=${c.preview} characters=${c.characters.join(",")}`);
});
for (const act of ["intro","attack-kick","attack-kick (from 143_24)","A_TPose"]) {
  const reason=pendingReason(manifest, act);
  const p1=playClip(manifest,"human-player",act);
  const p2=playClip(manifest,"human-npc",act);
  console.log(`pending action=${act} play_human-player=${p1? p1.clip.id:"null"} play_human-npc=${p2? p2.clip.id:"null"} reason_present=${reason!==null} reason_len=${reason? reason.length:0}`);
}
for (const p of manifest.pending_not_wired||[]) console.log(`pending_entry action=${p.action} source=${p.source_path} staged=${p.staged_path} reason_len=${p.reason?.length}`);
