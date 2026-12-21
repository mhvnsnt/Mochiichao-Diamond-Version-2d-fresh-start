import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
import * as fs from "node:fs";
const rt = JSON.parse(fs.readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/retarget-manifest.json","utf-8"));
console.log("clips_total="+m.clips.length);
console.log("pending_not_wired="+m.pending_not_wired.length+" actions="+m.pending_not_wired.map(p=>p.action).join("|"));
console.log("retarget_clips="+(rt.clips?rt.clips.length:Object.keys(rt).length));
const rs:any={}; for(const c of m.clips) rs[c.retarget_status]=(rs[c.retarget_status]||0)+1;
console.log("wiring_retarget_status="+JSON.stringify(rs));
const vs:any={}; for(const c of m.clips) vs[c.verification]=(vs[c.verification]||0)+1;
console.log("verification="+JSON.stringify(vs));
for(const slot of ["human-player","human-npc"]){
  const acts=listActions(m,slot);
  let res=0; for(const a of acts) if(playClip(m,slot,a)) res++;
  console.log(slot+" actions="+acts.length+" resolved="+res);
  const w=playClip(m,slot,"walk");
  console.log(slot+" walk_first="+(w?JSON.stringify({id:w.clip.id,clip_name:w.clip.clip_name,frames:w.clip.frames,preview:w.clip.preview,verification:w.clip.verification,path:w.path}):"null"));
}
m.clips.forEach((c,i)=>{ if(c.action==="walk") console.log("strict_walk index="+i+" id="+c.id+" clip_name="+c.clip_name+" frames="+(c.frames||"")+" verification="+c.verification+" preview="+c.preview+" characters="+JSON.stringify(c.characters)); });
for(const a of ["intro","attack-kick","A_TPose","attack-kick (from 143_24)"]){
  const r=pendingReason(m,a);
  console.log("pending_check "+JSON.stringify(a)+" reason_present="+(r!==null)+" len="+(r?r.length:0)+" play_player="+(playClip(m,"human-player",a)===null)+" play_npc="+(playClip(m,"human-npc",a)===null));
}
