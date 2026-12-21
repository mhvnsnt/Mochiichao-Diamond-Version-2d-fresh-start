import * as fs from "node:fs";
const manifestPath = process.argv[2];
const raw = fs.readFileSync(manifestPath, "utf-8");
const manifest = JSON.parse(raw);
const clips = manifest.clips;
function rank(c){ switch(c.verification){ case "verified-direct-preview": return 0; case "verified-joint-render": return 1; case "partial-direct-preview": return 2; case "family-verified": return 3; case "not-visually-verified": return 4; case "verified-fk-stick-render": return 5; default: return 6; } }
function playClip(character, action){
  const matches = clips.filter(c => c.characters.includes(character) && c.action === action);
  if(!matches.length) return null;
  matches.sort((a,b)=>rank(a)-rank(b));
  return matches[0];
}
function listActions(character){ const s=new Set(); for(const c of clips) if(c.characters.includes(character)) s.add(c.action); return [...s].sort(); }
console.log("total clips: " + clips.length);
console.log("distinct actions: " + new Set(clips.map(c=>c.action)).size);
for(const ch of ["human-player","human-npc"]){
  const acts=listActions(ch);
  let ok=0;
  for(const a of acts) if(playClip(ch,a)) ok++;
  console.log(ch + ": actions " + acts.length + ", resolve " + ok + "/" + acts.length);
  const g=playClip(ch,"guard");
  console.log(ch + " guard first-resolved: " + (g ? g.id+" | "+g.clip_name+" | "+(g.frames||"")+" | "+g.verification+" | "+(g.preview||"") : "null"));
}
const guards=clips.filter(c=>c.action==="guard");
console.log("guard clips ("+guards.length+"):");
for(const c of guards) console.log("  "+c.id+" | "+c.clip_name+" | "+(c.frames||"")+" | "+c.verification+" | "+(c.preview||""));
console.log("pending_not_wired: " + (manifest.pending_not_wired||[]).length);
for(const p of (manifest.pending_not_wired||[])){
  const r1=playClip("human-player", p.action);
  const r2=playClip("human-npc", p.action);
  console.log("  "+p.action+" resolve player="+r1+" npc="+r2+" reason_present="+(!!p.reason));
}
console.log("retarget pending: " + clips.filter(c=>c.retarget_status==="pending").length + "/" + clips.length);
