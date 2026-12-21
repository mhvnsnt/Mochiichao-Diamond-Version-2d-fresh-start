// Batch animw-0447 FARM/INTERACT/CAST check run — loader check (fresh for this run).
// Resolves farm/interact/cast family + settled spot-check set from wiring-loader.ts against
// wiring-manifest.json. Run with: bun wh_batch_animw0447_loader_check.mts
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
  "farm-harvest",
  "farm-plant",
  "farm-water",
  "farm-chop",
  "interact",
  "interact-chest",
  "pickup",
  "consume",
  "climb",
  "push",
  "attack-spell-enter",
  "attack-spell-idle",
  "attack-spell-shoot",
  "attack-spell-exit",
  "call",
  "talk-phone",
  "rise",
  "throw",
  "slide",
  "run",
  "walk",
  "idle",
  "dance",
  "guard",
  "intro",
  "attack-kick (from 143_24)",
  "A_TPose",
]) check(a);
// FARM/INTERACT/CAST family exhaustive
const famActs = [...new Set(m.clips.map((c:any)=>c.action).filter((a:string)=>/farm|interact|spell|pickup|consume|climb|push|call|talk-phone|rise|throw|slide/i.test(a)))].sort();
console.log("farm-interact-cast actions in clips:", JSON.stringify(famActs));
for (const a of famActs) {
  for (const c of m.clips.filter((c:any)=>c.action===a)) console.log("  clip " + c.id + " action=" + c.action + " clip_name=" + c.clip_name + " preview=" + c.preview + " verification=" + c.verification + " frames=" + (c.frames??"?"));
}

// Full sweep: every action for both slots must resolve or be a documented pending.
let okP = 0, okN = 0;
for (const a of listActions(m, "human-player")) if (playClip(m, "human-player", a)) okP++;
for (const a of listActions(m, "human-npc")) if (playClip(m, "human-npc", a)) okN++;
console.log(`sweep human-player: ${okP}/${listActions(m, "human-player").length}`);
console.log(`sweep human-npc: ${okN}/${listActions(m, "human-npc").length}`);
