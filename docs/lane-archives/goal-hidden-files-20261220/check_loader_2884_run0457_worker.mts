// Loader check for batch 2884 GUARD, worker run run0457 (2026-12-05).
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

const guardHp = playClip(manifest, "human-player", "guard");
const guardHn = playClip(manifest, "human-npc", "guard");

const strictGuard = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => x.c.action === "guard")
  .map((x) => ({ index: x.i, id: x.c.id, clip_name: x.c.clip_name, frames: x.c.frames ?? null, preview: x.c.preview, verification: x.c.verification }));

const familyGuard = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => (x.c.action ?? "").toLowerCase().includes("guard") || (x.c.id ?? "").toLowerCase().includes("guard") || (x.c.clip_name ?? "").toLowerCase().includes("guard"))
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
  guard_first_human_player: guardHp ? { id: guardHp.clip.id, clip_name: guardHp.clip.clip_name, frames: guardHp.clip.frames ?? null, preview: guardHp.clip.preview, verification: guardHp.clip.verification, path: guardHp.path } : null,
  guard_first_human_npc: guardHn ? { id: guardHn.clip.id, clip_name: guardHn.clip.clip_name, frames: guardHn.clip.frames ?? null, preview: guardHn.clip.preview, verification: guardHn.clip.verification, path: guardHn.path } : null,
  strict_guard_count: strictGuard.length,
  strict_guard: strictGuard,
  family_guard_count: familyGuard.length,
  family_guard: familyGuard,
  pending_count: pending.length,
  pending: pending,
  retarget_pending: retargetPending,
  retarget_total: total,
}, null, 2));
