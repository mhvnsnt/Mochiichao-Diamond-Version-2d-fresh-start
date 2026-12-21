import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("guard =>", JSON.stringify(playClip(m, "human-player", "guard")));
console.log("guard-sword =>", JSON.stringify(playClip(m, "human-player", "guard-sword")));
console.log("pendingReason guard =>", JSON.stringify(pendingReason(m, "guard")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
