import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
for (const a of ["climb", "drive", "pickup", "throw", "rise"]) {
  const c = playClip(m, "human-player", a);
  console.log(a, "=>", JSON.stringify(c));
}
for (const a of ["intro", "attack-kick"]) {
  console.log(a, "=>", JSON.stringify(playClip(m, "human-player", a)));
}
for (const a of ["Pistol_Shoot", "A_TPose", "climb"]) {
  console.log("pendingReason", a, "=>", JSON.stringify(pendingReason(m, a)));
}
