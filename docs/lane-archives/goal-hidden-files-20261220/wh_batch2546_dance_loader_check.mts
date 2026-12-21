import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
console.log("dance =>", JSON.stringify(playClip(m, "human-player", "dance")));
console.log("pendingReason dance =>", JSON.stringify(pendingReason(m, "dance")));
console.log("actions human-player vocab size:", m.action_vocabulary.length);
for (const id of ["quat-dance", "cmu-dance-lambada", "cj-dance-15-04"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| bytes:", c.bytes, "| preview:", c.preview, "| verification:", c.verification, "| staged_path:", c.staged_path);
}
// Dance family in the manifest
const fam = m.clips.filter((x: any) => (x.action || "").startsWith("dance"));
console.log("dance family count:", fam.length, fam.map((x: any) => x.id).join(", "));
