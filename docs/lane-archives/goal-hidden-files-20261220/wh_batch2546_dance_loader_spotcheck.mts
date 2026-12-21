import { readFileSync } from "node:fs";
import { playClip, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const m = JSON.parse(readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json", "utf8"));
// playClip returns {path, clip} — spot checks must read r.clip, not r directly.
for (const a of ["idle", "walk", "run", "guard", "dance", "sit", "attack-punch"]) {
  const r: any = playClip(m, "human-player", a);
  const c = r ? r.clip : null;
  console.log(a, "=>", c ? `${c.id} ${c.clip_name} frames=${JSON.stringify(c.frames)} verification=${c.verification} preview=${c.preview}` : "null");
}
for (const id of ["quat-idle", "quat-walk", "quat-run", "cmu-guard-13-17", "cmu-dance-lambada", "quat-dance", "cj-dance-15-04", "quat-sit"]) {
  const c = m.clips.find((x: any) => x.id === id);
  console.log(id, "clip_name:", c.clip_name, "| frames:", JSON.stringify(c.frames), "| preview:", c.preview, "| verification:", c.verification);
}
console.log("pendingReason dance =>", JSON.stringify(pendingReason(m, "dance")));
console.log("pendingReason intro =>", JSON.stringify(pendingReason(m, "intro")));
console.log("pendingReason attack-kick =>", JSON.stringify(pendingReason(m, "attack-kick")));
