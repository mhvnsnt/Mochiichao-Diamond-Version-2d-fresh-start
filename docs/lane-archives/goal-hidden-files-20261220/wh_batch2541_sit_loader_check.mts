import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("sit =>", JSON.stringify(playClip(m, "human-player", "sit")));
console.log("pendingReason sit =>", JSON.stringify(pendingReason(m, "sit")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
for (const id of ["quat-sit", "quat-sit-enter", "quat-sit-exit", "quat-talk-seated", "cj-sit-13-05", "cj-sit-stand-13-01", "cj-sit-stand-13-29", "cj-sit-couch-113-15"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| bytes:", c.bytes, "| preview:", c.preview, "| verification:", c.verification);
}
