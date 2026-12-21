import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
const clips: any[] = (m as any).clips ?? [];
console.log("clips:", clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(m as any, slot as any);
  console.log(slot, "actions:", acts.length);
  const w = playClip(m as any, slot as any, "walk" as any);
  console.log(slot, "walk =>", JSON.stringify(w));
  const g = playClip(m as any, slot as any, "guard" as any);
  console.log(slot, "guard =>", JSON.stringify(g));
}
// strict walk = action === walk; family = action includes walk
const strict: any[] = [];
const family: any[] = [];
clips.forEach((c: any, i: number) => {
  const a = String(c.action ?? c.action_word ?? "");
  if (a === "walk") strict.push({ i, id: c.id ?? c.clip_id, action: a, frames: c.frames ?? c.frame_range ?? `${c.start_frame}-${c.end_frame}`, preview: c.preview ?? c.preview_path, status: c.verification ?? c.status });
  if (a.includes("walk")) family.push({ i, id: c.id ?? c.clip_id, action: a, frames: c.frames ?? c.frame_range ?? `${c.start_frame}-${c.end_frame}`, preview: c.preview ?? c.preview_path, status: c.verification ?? c.status });
});
console.log("strict walk:", strict.length, JSON.stringify(strict, null, 1));
console.log("family walk:", family.length, JSON.stringify(family, null, 1));
console.log("pending_not_wired:", JSON.stringify((m as any).pending_not_wired, null, 1));
for (const a of ["intro", "attack-kick", "A_TPose"]) console.log("pendingReason", a, "=>", pendingReason(m as any, a as any));
const pend = clips.filter((c: any) => c.retarget_status === "pending").length;
console.log("retarget pending:", pend, "/", clips.length);
// guard clips detail
clips.forEach((c: any, i: number) => { if (String(c.action ?? "").includes("guard")) console.log("guardclip", i, JSON.stringify(c)); });
