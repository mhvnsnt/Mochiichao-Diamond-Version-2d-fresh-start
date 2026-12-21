import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("idle =>", JSON.stringify(playClip(m, "human-player", "idle")));
console.log("pendingReason idle =>", JSON.stringify(pendingReason(m, "idle")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
const w = m.clips.find((c: any) => c.id === "quat-idle");
console.log("quat-idle clip_name:", w.clip_name, "| frames:", JSON.stringify(w.frames), "| bytes:", w.bytes);
