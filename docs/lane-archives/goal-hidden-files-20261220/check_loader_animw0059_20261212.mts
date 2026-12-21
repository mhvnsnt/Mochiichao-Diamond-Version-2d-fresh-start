import { loadManifest, playClip, listActions } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
const acts = ["attack-pistol-aim","attack-pistol-idle","attack-pistol-reload","attack-pistol-shoot","attack-sword","attack-sword-idle","attack-sword-dash","attack-sword-heavy","attack-sword-recover","attack-sword-combo","guard-sword","attack-spell-enter","attack-spell-exit","attack-spell-idle","attack-spell-shoot","idle-shield","shield-break","shield-dash","attack-shield-bash"];
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
  for (const act of acts) {
    const r = playClip(manifest, slot, act);
    console.log(slot + " " + act + "_first=" + JSON.stringify(r ? { id: r.clip.id, clip_name: r.clip.clip_name, frames: r.clip.frames, preview: r.clip.preview, verification: r.clip.verification } : null));
  }
}
const family = manifest.clips.filter(c => acts.includes(c.action));
console.log("family_weapon_spell_shield_count=" + family.length);
for (const c of family) console.log("family id=" + c.id + " action=" + c.action + " frames=" + c.frames + " preview=" + c.preview + " verification=" + c.verification);
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
console.log("retarget_pending=" + manifest.clips.filter(c => c.retarget_status === "pending").length + "/" + manifest.clips.length);
