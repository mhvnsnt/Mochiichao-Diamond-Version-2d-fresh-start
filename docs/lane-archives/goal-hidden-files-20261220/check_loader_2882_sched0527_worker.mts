// Loader check for batch 2882 RUN, scheduled run sched0527 (2026-12-05).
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

const runHp = playClip(manifest, "human-player", "run");
const runHn = playClip(manifest, "human-npc", "run");

const strictRun = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => x.c.action === "run")
  .map((x) => ({ index: x.i, id: x.c.id, clip_name: x.c.clip_name, frames: x.c.frames ?? null, preview: x.c.preview, verification: x.c.verification }));

const familyRun = manifest.clips
  .map((c, i) => ({ i, c }))
  .filter((x) => (x.c.action ?? "").toLowerCase().includes("run") || (x.c.id ?? "").toLowerCase().includes("run") || (x.c.clip_name ?? "").toLowerCase().includes("run"))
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
  run_first_human_player: runHp ? { id: runHp.clip.id, clip_name: runHp.clip.clip_name, frames: runHp.clip.frames ?? null, preview: runHp.clip.preview, verification: runHp.clip.verification, path: runHp.path } : null,
  run_first_human_npc: runHn ? { id: runHn.clip.id, clip_name: runHn.clip.clip_name, frames: runHn.clip.frames ?? null, preview: runHn.clip.preview, verification: runHn.clip.verification, path: runHn.path } : null,
  strict_run_count: strictRun.length,
  strict_run: strictRun,
  family_run_count: familyRun.length,
  family_run: familyRun,
  pending_count: pending.length,
  pending: pending,
  retarget_pending: retargetPending,
  retarget_total: total,
}, null, 2));
