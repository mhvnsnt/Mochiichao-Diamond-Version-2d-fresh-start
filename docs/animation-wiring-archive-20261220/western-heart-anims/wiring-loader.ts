// ============================================================================
// STAGING DRAFT — NOT game integration.
// wiring-loader.ts — draft loader for western-heart-anims/wiring-manifest.json
//
// What this is:
//   A plain-TypeScript helper that loads the Stage 2 Batch 1 + Batch 2
//   + Batch 3 + Batch 4 wiring manifest (local staging only, under
//   western-heart-anims/) and resolves a clip by generic character slot
//   + action vocabulary word.
//   Batch 2 added verified-joint-render clips (FBX skeletons rendered
//   joint-to-joint; see the manifest batch2 notes) and left only "intro"
//   (and a non-clean kick from 143_24) pending — see pendingReason().
//   Batch 3 upgraded the last four batch-1 FBX clips to verified-joint-render
//   on their own joint renders, wired 36 more Quaternius clips (the glTF
//   mirror is now fully enumerated: 46 animations, 44 wired incl. batch 1),
//   and added RETARGET-NOTES.md (prep only — nothing is retargeted).
//   Batch 4 closed the last family-verified gap (both CMU BVH punch takes
//   144_20/144_13 upgraded to verified-direct-preview on their OWN BVH
//   renders, side camera as the verification frame) and wired 41 Quaternius
//   UAL2 clips from AshLane-prototype (CC0, 43 animations; A_TPose and
//   Idle_No_Loop not wired as of batch 4 — Idle_No_Loop later wired in
//   batch 7 as ual2-reaction-no on motion-proof, see manifest batch7
//   notes). Total after batch 4: 114 clips, 84 actions,
//   0 family-verified, 0 not-visually-verified; all retarget_status pending.
//   Batch 6 closed the sit_couch long tail: cape-jones mocap-sit/113_15.fbx
//   (190,492 bytes, CMU via HuggingFace gbionics/cmu-fbx per that dir's
//   README.md — CMU/open motion, in scope; motion only, no baked GLB)
//   wired as sit-couch on its own joint render (frame 106 side, seated
//   hold ~71-150). Total after batch 6: 125 clips, 86 actions, 10
//   verified-joint-render, 111 verified-direct-preview, 4 partial,
//   0 family-verified, 0 not-visually-verified; all retarget_status
//   pending. Pending list is now complete and explicit (4 entries):
//   intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose.
//   (Idle_No_Loop was the 5th entry until batch 7 wired it as
//   ual2-reaction-no; batch4_not_wired in the manifest now lists only
//   A_TPose.)
//   Batch 5 pulled the remaining cape-jones motion BVHs (10 files, motion
//   only — no baked GLBs) and wired 10 clips: walk x2 (02_01, 07_01),
//   run (02_03), idle x2 (140_06, 140_07), sit (13_05), sit-exit (13_01,
//   mid-rise frame 951), sit (13_29, late-section seated hold 3951),
//   talk (18_08), drink (13_09, new action word). sit_couch stays unwired:
//   its only source is mocap-sit/113_15.fbx, not a BVH. Total after
//   batch 5: 124 clips, 85 actions, 0 family-verified,
//   0 not-visually-verified; all retarget_status pending.
//   Still pending after batch 5: "intro", the non-clean kick from 143_24,
//   Quaternius Pistol_Shoot (indistinguishable from Pistol_Aim_Neutral),
//   A_TPose (a bind pose, not a clip), and cape-jones sit_couch
//   (FBX-only source). (UAL2 Idle_No_Loop, listed pending here at the
//   time, was wired in batch 7 as ual2-reaction-no.)
//   Batch 1073 wired the first new upstream file since batch 1050's
//   re-list: cape-jones CMU take 15_04 (dance loop, source frames
//   12625-13100), staged as motion-only BVH, eye-checked at frame 12800
//   with a pure-Python FK stick render (no Blender on this VM — hence
//   the new "verified-fk-stick-render" class, ranked lowest). Total
//   after batch 1073: 127 clips, 87 actions, 58 staged files,
//   115,629,453 bytes, 205 previews; all retarget_status pending.
//   Batch 9 wired Quaternius Pistol_Shoot as the 128th clip
//   (quat-attack-pistol-shoot, action attack-pistol-shoot, frames 0-15),
//   overturning the batch-7 pending reason: fresh full-sampler proof
//   (b9_gltf_probe.py) shows a 16-keyframe 0-0.625s recoil impulse on 8
//   arm/head rotation channels (peak forearm.R 21.15 deg at t=0.0417),
//   not the 2-keyframe drift the endpoint-only batch-7 read saw.
//   Eye-checked on 4 pure-Python FK stick renders (b9_fk_render.py, no
//   Blender on this VM — verified-fk-stick-render, ranked lowest).
//   No new file pulled (source glTF already staged). Total after
//   batch 9: 128 clips, 88 actions, 58 staged files, 115,629,453
//   bytes, 209 previews; all retarget_status pending. Pending drops
//   4 -> 3: intro, attack-kick (from 143_24), A_TPose.
//   Still pending after batch 3: "intro", the non-clean kick from 143_24,
//   Quaternius Pistol_Shoot (indistinguishable from Pistol_Aim_Neutral),
//   and A_TPose (a bind pose, not a clip).
//
// What this is NOT:
//   - It does NOT import anything from the Mochiichao game tree.
//   - It does NOT play audio, render, retarget, or convert any clip.
//   - It does NOT claim any clip is retargeted onto WH-Canonical-22 or onto
//     Dorowani/Gabu. Every manifest entry has retarget_status "pending"
//     until a render on the target rig proves otherwise.
//   - It does NOT serve pending actions (intro, and the non-clean kick
//     from 143_24): those live in manifest.pending_not_wired, and
//     playClip() returns null for them with the reason in the manifest.
//     Guard, front-kick, wave, reactions, spin/spin-kick/jump-kick were
//     pending in Batch 1 and are wired as of Batch 2.
//   - It does NOT touch sprites-bake/rigged/ (owned by the rigging
//     coordinator) and it performs no push / git / src/assets changes.
//
// Usage (Node staging harness only):
//   const manifest = loadManifest("./wiring-manifest.json");
//   const clip = playClip(manifest, "human-player", "attack-punch");
//   // -> { path: "staging/assets/.../14_01.bvh", clip: { ...metadata } }
//   //    or null if no wired clip matches.
// ============================================================================

import * as fs from "node:fs";
import * as path from "node:path";

// --- Types (mirror wiring-manifest.json shape, kept loose on purpose) --------

export interface WiringClip {
  id: string;
  characters: string[];
  action: string;
  source_repo: string;
  source_path: string;
  staged_path: string;
  bytes: number;
  format: string;
  license: string;
  clip_name: string;
  verification:
    | "verified-direct-preview"
    | "verified-joint-render"
    | "partial-direct-preview"
    | "family-verified"
    | "not-visually-verified"
    // Batch 1073: pure-Python FK stick render (analyze_bvh.py) when no
    // Blender binary is available on the staging VM. Ranked lowest, so
    // it never displaces a directly-previewed or Blender joint-rendered
    // clip for the same action.
    | "verified-fk-stick-render";
  preview: string | null;
  retarget_status: string;
  retarget_target: string;
  notes: string;
  frames?: string;
  /** FBX-native frame range for Quaternius clips (batch 3), or "NO FBX TAKE". */
  fbx_frames?: string;
}

export interface PendingEntry {
  action: string;
  characters: string[];
  source_path: string;
  staged_path: string | null;
  reason: string;
}

export interface WiringManifest {
  format: string;
  batch: string;
  clips: WiringClip[];
  pending_not_wired: PendingEntry[];
  [key: string]: unknown;
}

export interface PlayResult {
  /** Path to the staged file, relative to the western-heart-anims/ dir. */
  path: string;
  /** Full clip metadata from the manifest (license, verification, preview). */
  clip: WiringClip;
}

// --- Loading -----------------------------------------------------------------

/**
 * Load a wiring manifest from disk (staging harness use).
 * Throws if the file is missing or is not valid JSON — fail loudly here
 * rather than silently serving a wrong clip in a later stage.
 */
export function loadManifest(manifestPath: string): WiringManifest {
  const absolute = path.resolve(manifestPath);
  const raw = fs.readFileSync(absolute, "utf-8");
  const parsed: unknown = JSON.parse(raw);
  if (
    typeof parsed !== "object" ||
    parsed === null ||
    !Array.isArray((parsed as WiringManifest).clips)
  ) {
    throw new Error(`Not a wiring manifest (no clips array): ${absolute}`);
  }
  return parsed as WiringManifest;
}

// --- Lookup ------------------------------------------------------------------

/**
 * Resolve a clip by generic character slot + action vocabulary word.
 *
 * Returns the FIRST wired clip for that character+action, preferring
 * directly-previewed clips over joint-rendered ones, joint-rendered over
 * partial, partial over family-verified, and family-verified over
 * not-visually-verified ones. That preference order is a staging
 * convenience, not a quality claim: check `clip.verification` before
 * using a result in any later stage.
 *
 * Returns null when:
 *   - no wired clip matches (including pending actions such as "intro"
 *     — see manifest.pending_not_wired for why), or
 *   - the manifest was not loaded (caller passed an empty/invalid object).
 *
 * Never invents a path: every returned path comes verbatim from the
 * manifest's staged_path field.
 */
export function playClip(
  manifest: WiringManifest,
  character: string,
  action: string,
): PlayResult | null {
  if (!manifest || !Array.isArray(manifest.clips)) {
    return null;
  }
  const matches = manifest.clips.filter(
    (c) => c.characters.includes(character) && c.action === action,
  );
  if (matches.length === 0) {
    return null;
  }
  const rank = (c: WiringClip): number => {
    switch (c.verification) {
      case "verified-direct-preview":
        return 0;
      case "verified-joint-render":
        return 1;
      case "partial-direct-preview":
        return 2;
      case "family-verified":
        return 3;
      case "not-visually-verified":
        return 4;
      case "verified-fk-stick-render":
        return 5;
      default:
        return 6;
    }
  };
  matches.sort((a, b) => rank(a) - rank(b));
  const clip = matches[0];
  return { path: clip.staged_path, clip };
}

/** List every wired action available for a character slot. */
export function listActions(
  manifest: WiringManifest,
  character: string,
): string[] {
  if (!manifest || !Array.isArray(manifest.clips)) {
    return [];
  }
  const actions = new Set<string>();
  for (const c of manifest.clips) {
    if (c.characters.includes(character)) {
      actions.add(c.action);
    }
  }
  return [...actions].sort();
}

/** Explain why an action is NOT wired (pending list), or null if it is. */
export function pendingReason(
  manifest: WiringManifest,
  action: string,
): string | null {
  if (!manifest || !Array.isArray(manifest.pending_not_wired)) {
    return null;
  }
  const entry = manifest.pending_not_wired.find((p) => p.action === action);
  return entry ? entry.reason : null;
}
