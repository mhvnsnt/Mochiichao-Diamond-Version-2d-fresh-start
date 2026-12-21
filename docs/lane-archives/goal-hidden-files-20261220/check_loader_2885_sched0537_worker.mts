// Loader check for batch 2885 WALK, scheduled run sched0537 (2026-12-05).
// Imports the staging loader + manifest firsthand; prints JSON facts only.
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";

const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");

const total = manifest.clips.length;
const hpActions = listActions(manifest, "human-player");
const hnActions = listActions(manifest, "human-npc");

let hpResolved = 0;
let hnResolved = 0;
for (const a of hpActions) if (playClip(manifest, "human-player", a)) hpResolved++;
for (const a of hnActions) if (playClip(manifest, "human-npc", a)) hnResolved++;

const walkHp = playClip(manifest, "human-player", "walk");
const walkHn = playClip(manifest, "human-npc", "walk");

const strictWalk = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => x.c.action === "walk")
  .map((x) => ({ index: x.i, id: x.c.id, clip_name: x.c.clip_name, frames: x.c.frames ?? null, preview: x.c.preview, verification: x.c.verification }));

const familyWalk = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => (x.c.action ?? "").toLowerCase().includes("walk") || (x.c.id ?? "").toLowerCase().includes("walk") || (x.c.clip_name ?? "").toLowerCase().includes("walk"))
  .map((x) => ({ index: x.i, id: x.c.id, action: x.c.action, clip_name: x.c.clip_name, frames: x.c.frames ?? null, preview: x.c.preview, verification: x.c.verification }));

const pending = (manifest.pending_not_wired ?? []).map((p) => ({
  action: p.action,
  reason_len: p.reason.length,
  reason_head: p.reason.slice(0, 200),
  pendingReason_fn: pendingReason(manifest, p.action)?.slice(0, 120) ?? null,
}));

const retargetPending = manifest.clips.filter((c) => c.retarget_status === "pending").length;

console.log(JSON.stringify({
  total_clips: total,
  human_player_actions: hpActions.length,
  human_player_resolved: hpResolved,
  human_npc_actions: hnActions.length,
  human_npc_resolved: hnResolved,
  walk_first_human_player: walkHp ? { id: walkHp.clip.id, clip_name: walkHp.clip.clip_name, frames: walkHp.clip.frames ?? null, preview: walkHp.clip.preview, verification: walkHp.clip.verification, path: walkHp.path } : null,
  walk_first_human_npc: walkHn ? { id: walkHn.clip.id, clip_name: walkHn.clip.clip_name, frames: walkHn.clip.frames ?? null, preview: walkHn.clip.preview, verification: walkHn.clip.verification, path: walkHn.path } : null,
  strict_walk_count: strictWalk.length,
  strict_walk: strictWalk,
  family_walk_count: familyWalk.length,
  family_walk: familyWalk,
  pending_count: pending.length,
  pending: pending,
  retarget_pending: retargetPending,
  retarget_total: total,
}, null, 2));
