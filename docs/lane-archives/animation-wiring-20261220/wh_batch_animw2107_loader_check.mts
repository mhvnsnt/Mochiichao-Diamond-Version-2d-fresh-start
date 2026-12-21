// Batch animw-2107 ATTACK-KICK check run — loader check (fresh for this run).
// Resolves run + the settled spot-check set from wiring-loader.ts against
// wiring-manifest.json. Run with: bun wh_batchanimw2107_land_loader_check.mts
import { loadManifest, playClip, pendingReason, listActions } from "./wiring-loader.ts";

const m = loadManifest("./wiring-manifest.json");
console.log("clips:", m.clips.length, "actions human-player:", listActions(m, "human-player").length);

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
  "attack-front-kick",
  "attack-roundhouse-kick",
  "attack-karate-kick",
  "attack-spin-kick",
  "attack-jump-kick",
  "attack-knee",
  "sit-enter",
  "sit-exit",
  "talk",
  "intro",
  "attack-kick",
]) check(a);
