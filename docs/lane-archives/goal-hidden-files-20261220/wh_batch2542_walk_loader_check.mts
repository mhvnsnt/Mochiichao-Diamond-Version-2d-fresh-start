import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("walk =>", JSON.stringify(playClip(m, "human-player", "walk")));
console.log("pendingReason walk =>", JSON.stringify(pendingReason(m, "walk")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
for (const id of ["quat-walk", "quat-crouch-walk", "quat-walk-formal", "ual2-walk-carry", "ual2-walk-zombie", "cj-walk-02-01", "cj-walk-07-01"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| bytes:", c.bytes, "| preview:", c.preview, "| verification:", c.verification);
}
