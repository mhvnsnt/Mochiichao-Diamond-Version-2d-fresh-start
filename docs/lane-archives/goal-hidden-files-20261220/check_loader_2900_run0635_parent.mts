// Loader check batch 2900 GUARD, parent run0635 - written firsthand
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a) !== null) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
  const r = playClip(manifest, slot, "guard");
  if (r) console.log(slot + " GUARD first-resolved id=" + r.clip.id + " clip_name=" + r.clip.clip_name + " frames=" + (r.clip.frames ?? "") + " preview=" + (r.clip.preview ?? "") + " verification=" + r.clip.verification + " path=" + r.path);
  else console.log(slot + " GUARD first-resolved NULL");
  const w = playClip(manifest, slot, "dance");
  if (w) console.log(slot + " DANCE first-resolved id=" + w.clip.id + " clip_name=" + w.clip.clip_name + " frames=" + (w.clip.frames ?? "") + " preview=" + (w.clip.preview ?? "") + " verification=" + w.clip.verification + " path=" + w.path);
  else console.log(slot + " DANCE first-resolved NULL");
}
const strict = manifest.clips.map((c, i) => ({ c, i })).filter(x => x.c.action === "guard");
console.log("strict_guard_count=" + strict.length);
for (const x of strict) console.log("strict index=" + x.i + " id=" + x.c.id + " clip_name=" + x.c.clip_name + " frames=" + (x.c.frames ?? "") + " preview=" + (x.c.preview ?? "") + " verification=" + x.c.verification);
const fam = manifest.clips.map((c, i) => ({ c, i })).filter(x => (x.c.action + " " + x.c.id + " " + x.c.clip_name).toLowerCase().includes("guard"));
console.log("family_guard_count=" + fam.length);
for (const x of fam) console.log("family index=" + x.i + " id=" + x.c.id + " action=" + x.c.action + " clip_name=" + x.c.clip_name + " frames=" + (x.c.frames ?? "") + " preview=" + (x.c.preview ?? "") + " verification=" + x.c.verification);
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
for (const p of manifest.pending_not_wired) { const r = pendingReason(manifest, p.action) ?? ""; console.log("pending action=" + p.action + " reason_len=" + r.length); }
const retargetPending = manifest.clips.filter(c => c.retarget_status === "pending").length;
console.log("retarget_pending=" + retargetPending + "/" + manifest.clips.length);
