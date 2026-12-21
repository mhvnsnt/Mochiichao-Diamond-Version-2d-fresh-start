import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
for (const a of ["farm-harvest", "farm-plant", "farm-water", "farm-chop"]) {
  const c = playClip(m, "human-player", a);
  console.log(a, "=>", JSON.stringify(c));
}
for (const a of ["intro", "attack-kick"]) {
  console.log(a, "=>", JSON.stringify(playClip(m, "human-player", a)));
}
for (const a of ["Pistol_Shoot", "A_TPose", "farm-harvest"]) {
  console.log("pendingReason", a, "=>", JSON.stringify(pendingReason(m, a)));
}
console.log("actions human-player:", Object.keys(m.action_vocabulary ? {} : {}).length, "(vocab size)", m.action_vocabulary.length);
