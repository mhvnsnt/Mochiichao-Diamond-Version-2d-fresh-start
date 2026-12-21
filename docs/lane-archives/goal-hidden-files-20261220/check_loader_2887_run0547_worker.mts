// Loader check for batch 2887 DANCE, worker run0547 (2026-12-05).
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

const danceHp = playClip(manifest, "human-player", "dance");
const danceHn = playClip(manifest, "human-npc", "dance");

const strictDance = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => x.c.action === "dance")
  .map((x) => ({ index: x.i, id: x.c.id, clip_name: x.c.clip_name, frames: x.c.frames ?? null, preview: x.c.preview, verification: x.c.verification }));

const familyDance = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => (x.c.action ?? "").toLowerCase().includes("dance") || (x.c.id ?? "").toLowerCase().includes("dance") || (x.c.clip_name ?? "").toLowerCase().includes("dance") || (x.c.clip_name ?? "").toLowerCase().includes("lambada"))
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
  dance_first_human_player: danceHp ? { id: danceHp.clip.id, clip_name: danceHp.clip.clip_name, frames: danceHp.clip.frames ?? null, preview: danceHp.clip.preview, verification: danceHp.clip.verification, path: danceHp.path } : null,
  dance_first_human_npc: danceHn ? { id: danceHn.clip.id, clip_name: danceHn.clip.clip_name, frames: danceHn.clip.frames ?? null, preview: danceHn.clip.preview, verification: danceHn.clip.verification, path: danceHn.path } : null,
  strict_dance_count: strictDance.length,
  strict_dance: strictDance,
  family_dance_count: familyDance.length,
  family_dance: familyDance,
  pending_count: pending.length,
  pending: pending,
  retarget_pending: retargetPending,
  retarget_total: total,
}, null, 2));
