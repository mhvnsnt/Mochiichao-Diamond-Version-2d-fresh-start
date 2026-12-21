import * as fs from "node:fs";
import * as path from "node:path";
const wh = path.resolve(process.env.HOME, "workspace/mochiichao-work/western-heart-anims");
const manifest = JSON.parse(fs.readFileSync(path.join(wh,"wiring-manifest.json"),"utf-8"));
// replicate loader playClip ranking (verified-direct-preview first)
function playClip(character, action){
  const matches = manifest.clips.filter(c=>c.characters.includes(character)&&c.action===action);
  if(!matches.length) return null;
  const rank=c=>({"verified-direct-preview":0,"verified-joint-render":1,"partial-direct-preview":2,"family-verified":3,"not-visually-verified":4,"verified-fk-stick-render":5}[c.verification]??6);
  matches.sort((a,b)=>rank(a)-rank(b));
  return {path: matches[0].staged_path, clip: matches[0], total: matches.length};
}
for(const ch of ["human-player","human-npc"]){
  const r=playClip(ch,"run");
  console.log(ch+" run =>", r? r.clip.id+" "+r.clip.clip_name+" frames="+r.clip.frames+" staged="+r.path+" matches="+r.total : "NULL");
  const full=path.join(wh, r.path);
  console.log("  exists="+fs.existsSync(full)+" disk_bytes="+(fs.existsSync(full)?fs.statSync(full).size:-1)+" manifest_bytes="+r.clip.bytes+" verification="+r.clip.verification);
}
console.log("total clips="+manifest.clips.length);
console.log("run clips total="+manifest.clips.filter(c=>c.action==="run").length);
for(const c of manifest.clips.filter(c=>c.action==="run")){
  const full=path.join(wh,c.staged_path);
  console.log("RUN "+c.id+" exists="+fs.existsSync(full)+" size="+(fs.existsSync(full)?fs.statSync(full).size:-1));
}
