import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
import * as fs from "node:fs";
const base = "/home/hatch/workspace/mochiichao-work/western-heart-anims";
const m = loadManifest(base + "/wiring-manifest.json");
const r = JSON.parse(fs.readFileSync(base + "/retarget-manifest.json", "utf-8"));
console.log("clips_total=" + m.clips.length);
console.log("pending_not_wired=" + m.pending_not_wired.length + " (" + m.pending_not_wired.map(p => p.action).join(", ") + ")");
console.log("retarget-manifest: clips=" + (r.clips ? r.clips.length : "?"));
const vc: Record<string, number> = {};
const rs: Record<string, number> = {};
for (const c of m.clips) { vc[c.verification] = (vc[c.verification] || 0) + 1; rs[c.retarget_status] = (rs[c.retarget_status] || 0) + 1; }
console.log("verification counts: " + JSON.stringify(vc));
console.log("wiring retarget_status " + JSON.stringify(rs));
for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(m, slot);
  let resolved = 0;
  for (const a of acts) if (playClip(m, slot, a)) resolved++;
  console.log(slot + ": " + acts.length + " actions, " + resolved + " resolved");
}
for (const slot of ["human-player", "human-npc"]) {
  const c = playClip(m, slot, "walk");
  console.log("WALK first-resolved (" + slot + "): " + (c ? c.clip.id + " | " + c.clip.clip_name + " | frames " + (c.clip.frames || "?") + " | " + c.path + " | preview " + c.clip.preview + " | " + c.clip.verification : "null"));
}
const strict = m.clips.map((c, i) => ({ c, i })).filter(x => x.c.action === "walk");
console.log("strict action==\"walk\" clips: " + strict.length);
for (const x of strict) console.log("  index " + x.i + " " + x.c.id + " | " + x.c.clip_name + " | frames " + (x.c.frames || "?") + " | " + x.c.verification + " | preview " + x.c.preview + " | characters [" + x.c.characters.join(", ") + "]");
for (const act of ["crouch-walk", "walk-formal", "walk-carry", "walk-zombie"]) {
  const v = m.clips.map((c, i) => ({ c, i })).filter(x => x.c.action === act);
  console.log(act + " variant clips: " + v.length);
  for (const x of v) console.log("  index " + x.i + " " + x.c.id + " | " + x.c.clip_name + " | frames " + (x.c.frames || "?") + " | " + x.c.verification + " | preview " + x.c.preview + " | characters [" + x.c.characters.join(", ") + "]");
  for (const slot of ["human-player", "human-npc"]) {
    const c = playClip(m, slot, act);
    console.log(act.toUpperCase() + " first-resolved (" + slot + "): " + (c ? c.clip.id + " | " + c.clip.clip_name + " | frames " + (c.clip.frames || "?") + " | " + c.path + " | preview " + c.clip.preview + " | " + c.clip.verification : "null"));
  }
}
const fam = m.clips.map((c, i) => ({ c, i })).filter(x => (x.c.action + " " + x.c.id + " " + x.c.clip_name).toLowerCase().includes("walk"));
console.log("WALK family derived firsthand (action/id/clip_name contains walk): " + fam.length + " clips");
for (const x of fam) console.log("  index " + x.i + " action=" + x.c.action + " " + x.c.id + " | " + x.c.clip_name + " | frames " + (x.c.frames || "?") + " | " + x.c.verification + " | preview " + x.c.preview + " | characters [" + x.c.characters.join(", ") + "]");
const famActs: Record<string, number> = {};
for (const x of fam) famActs[x.c.action] = (famActs[x.c.action] || 0) + 1;
console.log("WALK family by action: " + JSON.stringify(famActs));
for (const a of ["intro", "attack-kick", "A_TPose", "attack-kick (from 143_24)"]) {
  const reason = pendingReason(m, a);
  console.log("pending check " + a + " -> reason " + (reason ? "present (len " + reason.length + ")" : "absent (exact-match)") + ", playClip human-player=" + JSON.stringify(playClip(m, "human-player", a)) + ", human-npc=" + JSON.stringify(playClip(m, "human-npc", a)));
}
let missP = 0, missS = 0;
for (const c of m.clips) {
  if (c.preview && !fs.existsSync(base + "/" + c.preview)) { missP++; console.log("MISSING preview " + c.id + " " + c.preview); }
  if (!fs.existsSync(base + "/" + c.staged_path)) { missS++; console.log("MISSING staged " + c.id + " " + c.staged_path); }
}
console.log("missing previews=" + missP + " missing staged=" + missS);
