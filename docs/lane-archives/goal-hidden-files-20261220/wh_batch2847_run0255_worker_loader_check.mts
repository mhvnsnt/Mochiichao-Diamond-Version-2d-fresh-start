import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log(`clips_total=${manifest.clips.length}`);
console.log(`pending_not_wired_count=${manifest.pending_not_wired?.length ?? 0}`);
console.log(`pending_not_wired_actions=${(manifest.pending_not_wired||[]).map((p:any)=>p.action).join(",")}`);
// retarget manifest counts via fs
import * as fs from "node:fs";
const retargetRaw = fs.readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/retarget-manifest.json","utf-8");
const retarget = JSON.parse(retargetRaw);
console.log(`retarget_keys=${Object.keys(retarget).join(",")}`);
if (Array.isArray(retarget.entries)) console.log(`retarget_entries=${retarget.entries.length}`);
else if (Array.isArray(retarget.clips)) console.log(`retarget_clips=${retarget.clips.length}`);
else if (Array.isArray(retarget)) console.log(`retarget_array=${retarget.length}`);
else {
  // try count values
  let counts:any={};
  for (const [k,v] of Object.entries(retarget)) { counts[k]= Array.isArray(v)? v.length : typeof v; }
  console.log(`retarget_shape=${JSON.stringify(counts)}`);
}
// retarget_status in wiring manifest
const rtCounts:any={};
for (const c of manifest.clips) rtCounts[c.retarget_status]=(rtCounts[c.retarget_status]||0)+1;
console.log(`wiring_retarget_status=${JSON.stringify(rtCounts)}`);

for (const slot of ["human-player","human-npc"]) {
  const actions=listActions(manifest, slot);
  let resolved=0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(`slot=${slot} actions=${actions.length} resolved=${resolved}`);
  console.log(`slot=${slot} actions_list=${actions.join(",")}`);
}
// DANCE first-resolved per slot
for (const slot of ["human-player","human-npc"]) {
  const r=playClip(manifest, slot, "dance");
  if (!r) console.log(`DANCE slot=${slot} result=null`);
  else console.log(`DANCE slot=${slot} id=${r.clip.id} clip_name=${r.clip.clip_name} frames=${r.clip.frames??""} verification=${r.clip.verification} preview=${r.clip.preview} path=${r.path}`);
}
// strict action=="dance"
manifest.clips.forEach((c:any, idx:number)=>{
  if (c.action==="dance") console.log(`strict_dance index=${idx} id=${c.id} clip_name=${c.clip_name} frames=${c.frames??""} verification=${c.verification} preview=${c.preview} characters=${c.characters.join(",")}`);
});
// pending checks
for (const act of ["intro","attack-kick","A_TPose"]) {
  const reason=pendingReason(manifest, act);
  // also try playClip for both slots
  const p1=playClip(manifest,"human-player",act);
  const p2=playClip(manifest,"human-npc",act);
  console.log(`pending action=${act} play_human-player=${p1? p1.clip.id:"null"} play_human-npc=${p2? p2.clip.id:"null"} reason_present=${reason!==null} reason=${reason??""}`);
}
// specific: attack-kick from 143_24 - check pending entry details
for (const p of manifest.pending_not_wired||[]) console.log(`pending_entry action=${p.action} source=${p.source_path} staged=${p.staged_path} reason_len=${p.reason?.length}`);
