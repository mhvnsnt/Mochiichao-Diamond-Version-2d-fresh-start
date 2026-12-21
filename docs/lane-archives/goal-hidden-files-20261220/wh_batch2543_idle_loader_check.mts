import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("idle =>", JSON.stringify(playClip(m, "human-player", "idle")));
console.log("pendingReason idle =>", JSON.stringify(pendingReason(m, "idle")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
for (const id of ["quat-idle", "quat-talk", "quat-crouch", "quat-idle-hold", "ual2-idle-foldarms", "ual2-idle-lantern", "ual2-idle-zombie", "cj-idle-140-06", "cj-idle-140-07"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| bytes:", c.bytes, "| preview:", c.preview, "| verification:", c.verification);
}
