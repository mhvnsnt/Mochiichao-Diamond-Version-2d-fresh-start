// Batch animw-0427 GUARD check run — loader check (fresh for this run).
// Resolves guard family + settled spot-check set from wiring-loader.ts against
// wiring-manifest.json. Run with: bun wh_batch_animw0427_loader_check.mts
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
  "guard",
  "guard-sword",
  "attack-block",
  "run",
  "walk",
  "idle",
  "dance",
  "sit",
  "attack-punch",
  "attack-kick-front",
  "intro",
  "attack-kick",
]) check(a);

// Full sweep: every action for both slots must resolve or be a documented pending.
let okP = 0, okN = 0;
for (const a of listActions(m, "human-player")) if (playClip(m, "human-player", a)) okP++;
for (const a of listActions(m, "human-npc")) if (playClip(m, "human-npc", a)) okN++;
console.log(`sweep human-player: ${okP}/${listActions(m, "human-player").length}`);
console.log(`sweep human-npc: ${okN}/${listActions(m, "human-npc").length}`);
