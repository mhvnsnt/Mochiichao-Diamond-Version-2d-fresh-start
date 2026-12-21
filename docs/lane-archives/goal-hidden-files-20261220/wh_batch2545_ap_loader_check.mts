import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("attack-punch =>", JSON.stringify(playClip(m, "human-player", "attack-punch")));
console.log("attack-punch-cross =>", JSON.stringify(playClip(m, "human-player", "attack-punch-cross")));
console.log("pendingReason attack-punch =>", JSON.stringify(pendingReason(m, "attack-punch")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
for (const id of ["quat-attack-punch", "quat-attack-punch-cross"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| bytes:", c.bytes, "| preview:", c.preview, "| verification:", c.verification, "| staged_path:", c.staged_path);
}
// Spot checks (must match 2509/2545-check-only exactly)
for (const a of ["idle", "walk", "run", "guard", "dance", "sit", "intro", "attack-kick"]) {
  const r = playClip(m, "human-player", a);
  console.log(a, "=>", r ? `${r.id} ${r.clip_name} ${JSON.stringify(r.frames)}` : "null");
}
// Attack-punch family in the manifest
const fam = m.clips.filter((x: any) => (x.action || "").startsWith("attack-punch"));
console.log("attack-punch family count:", fam.length, fam.map((x: any) => x.id).join(", "));
