import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("run =>", JSON.stringify(playClip(m, "human-player", "attack-punch")));
console.log("pendingReason run =>", JSON.stringify(pendingReason(m, "attack-punch")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
const r = m.clips.find((c: any) => c.id === "quat-attack-punch");
console.log("quat-attack-punch clip_name:", r.clip_name, "| frames:", JSON.stringify(r.frames), "| bytes:", r.bytes);
