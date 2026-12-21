import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
for (const a of ["swim", "swim-idle", "drive", "attack-sword", "faint"]) {
  const c = playClip(m, "human-player", a);
  console.log(a, "=>", JSON.stringify(c));
}
