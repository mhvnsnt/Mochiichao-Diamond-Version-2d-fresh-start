import { loadManifest, playClip, pendingReason, listActions } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
const wave = playClip(m, "human-player", "crouch-walk");
console.log("crouch-walk:", JSON.stringify({id: wave?.clip?.id ?? wave?.id, path: wave?.path ?? wave?.clip?.path}));
console.log("faint:", JSON.stringify(playClip(m, "human-player", "faint")?.clip?.id));
console.log("intro playClip:", playClip(m, "human-player", "intro"));
console.log("attack-kick playClip:", playClip(m, "human-player", "attack-kick"));
for (const a of ["intro", "attack-kick (from 143_24)", "Pistol_Shoot", "A_TPose"]) {
  const r = pendingReason(m, a);
  console.log("pendingReason", a, "->", r ? String(r).slice(0, 80) + "..." : r);
}
console.log("pendingReason crouch-walk:", pendingReason(m, "crouch-walk"));
console.log("actions human-player:", listActions(m, "human-player").length);
