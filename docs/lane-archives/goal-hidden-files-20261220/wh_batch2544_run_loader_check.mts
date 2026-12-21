import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("run =>", JSON.stringify(playClip(m, "human-player", "run")));
console.log("pendingReason run =>", JSON.stringify(pendingReason(m, "run")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
for (const id of ["quat-run", "cj-run-02-03"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| bytes:", c.bytes, "| preview:", c.preview, "| verification:", c.verification);
}
