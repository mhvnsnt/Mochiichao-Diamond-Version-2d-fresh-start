import fs from 'node:fs';
const manifest = JSON.parse(fs.readFileSync('/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json','utf8'));
function rank(c){ const m={'verified-direct-preview':0,'verified-joint-render':1,'partial-direct-preview':2,'family-verified':3,'not-visually-verified':4,'verified-fk-stick-render':5}; return m[c.verification] ?? 6; }
function playClip(character, action){ const matches=manifest.clips.filter(c=>c.characters.includes(character)&&c.action===action); if(!matches.length) return null; matches.sort((a,b)=>rank(a)-rank(b)); return matches[0]; }
function listActions(character){ return [...new Set(manifest.clips.filter(c=>c.characters.includes(character)).map(c=>c.action))].sort(); }
const clips=manifest.clips;
const actions=[...new Set(clips.map(c=>c.action))].sort();
console.log('total clips', clips.length);
console.log('distinct actions', actions.length);
for (const slot of ['human-player','human-npc']){
  const acts=listActions(slot);
  let resolved=0;
  for (const a of acts){ if(playClip(slot,a)) resolved++; }
  console.log(slot, 'resolve', resolved+'/'+acts.length, 'actions', acts.length);
  const sit=playClip(slot,'sit');
  console.log(slot, 'sit first-resolved', sit? sit.id+' | '+sit.clip_name+' | '+sit.verification+' | '+sit.staged_path : 'null');
}
console.log('--- sit exhaustive ---');
clips.forEach((c,i)=>{ if(c.action==='sit') console.log(i, c.id, c.clip_name, c.frames, c.verification, c.preview, c.characters.join(','), c.retarget_status, c.retarget_target, c.staged_path, c.bytes, c.license); });
console.log('--- pending_not_wired ---');
for (const p of manifest.pending_not_wired||[]){
  const r1=playClip('human-player', p.action);
  console.log(p.action, 'resolve', r1? r1.id : 'null', 'reason:', (p.reason||'').slice(0,120));
}
console.log('retarget pending', clips.filter(c=>c.retarget_status==='pending').length);
