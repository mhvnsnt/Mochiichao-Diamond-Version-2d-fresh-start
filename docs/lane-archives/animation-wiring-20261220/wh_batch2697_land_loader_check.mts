// Batch 2697 RUN land run — loader check (fresh for this run).
// Resolves the RUN slot + full action vocabulary from wiring-loader.ts
// against wiring-manifest.json. Run with: node wh_batch2697_land_loader_check.mts
import { loadManifest, playClip, pendingReason, listActions } from "./wiring-loader.ts";

const m = loadManifest("./wiring-manifest.json");
console.log("clips:", m.clips.length, "actions human-player:", listActions(m, "human-player").length, "actions human-npc:", listActions(m, "human-npc").length);

function check(action: string) {
  const r = playClip(m, "human-player", action);
  if (!r) {
    console.log(`${action} => null | pendingReason: ${JSON.stringify(pendingReason(m, action))}`);
    return;
  }
  const c = r.clip;
  console.log(
    `${action} => ${c.id} | ${c.clip_name} | frames ${c.frames ?? "?"} | ${c.verification} | ${c.preview ?? "no-preview"} | ${r.path} | pendingReason: ${JSON.stringify(pendingReason(m, action))}`,
  );
}

for (const a of [
  "run",
  "walk",
  "idle",
  "sit",
  "guard",
  "dance",
  "attack-punch",
  "sit-enter",
  "sit-exit",
  "talk",
  "intro",
  "attack-kick",
  "attack-pistol-shoot",
]) check(a);

// Full-vocabulary sweep: every listed action must resolve for both slots.
let fail = 0;
for (const ch of ["human-player", "human-npc"]) {
  for (const a of listActions(m, ch)) {
    if (!playClip(m, ch, a)) { console.log(`FAIL ${ch} ${a} => null`); fail++; }
  }
}
console.log(fail === 0 ? "FULL SWEEP PASS: every listed action resolves for both slots" : `FULL SWEEP FAIL: ${fail} nulls`);
// Pending entries must return null with a reason (exact pending action strings).
for (const p of (m as any).pending_not_wired) {
  console.log(`pending "${p.action}" => playClip=${JSON.stringify(playClip(m, "human-player", p.action))} reasonLen=${p.reason.length}`);
}
