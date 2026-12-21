// Loader check batch 2895 DANCE, parent 0615 - written firsthand
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a) !== null) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
  const d = playClip(manifest, slot, "dance");
  if (d) console.log(slot + " DANCE first-resolved id=" + d.clip.id + " clip_name=" + d.clip.clip_name + " frames=" + (d.clip.frames ?? "") + " preview=" + (d.clip.preview ?? "") + " verification=" + d.clip.verification + " path=" + d.path);
  else console.log(slot + " DANCE first-resolved NULL");
  const r = playClip(manifest, slot, "run");
  if (r) console.log(slot + " RUN first-resolved id=" + r.clip.id + " clip_name=" + r.clip.clip_name + " frames=" + (r.clip.frames ?? "") + " preview=" + (r.clip.preview ?? "") + " verification=" + r.clip.verification);
  else console.log(slot + " RUN first-resolved NULL");
}
const strict = manifest.clips.map((c, i) => ({ c, i })).filter(x => x.c.action === "dance");
console.log("strict_dance_count=" + strict.length);
for (const x of strict) console.log("strict index=" + x.i + " id=" + x.c.id + " clip_name=" + x.c.clip_name + " frames=" + (x.c.frames ?? "") + " preview=" + (x.c.preview ?? "") + " verification=" + x.c.verification);
const fam = manifest.clips.map((c, i) => ({ c, i })).filter(x => (x.c.action + " " + x.c.id + " " + x.c.clip_name).toLowerCase().includes("dance"));
console.log("family_dance_count=" + fam.length);
for (const x of fam) console.log("family index=" + x.i + " id=" + x.c.id + " action=" + x.c.action + " clip_name=" + x.c.clip_name + " frames=" + (x.c.frames ?? "") + " preview=" + (x.c.preview ?? "") + " verification=" + x.c.verification);
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
for (const p of manifest.pending_not_wired) { const r = pendingReason(manifest, p.action) ?? ""; console.log("pending action=" + p.action + " reason_len=" + r.length + " reason_head=" + r.slice(0, 120).replace(/\n/g, " ")); }
const retargetPending = manifest.clips.filter(c => c.retarget_status === "pending").length;
console.log("retarget_pending=" + retargetPending + "/" + manifest.clips.length);
