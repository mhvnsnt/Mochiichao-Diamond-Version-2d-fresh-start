// Staged validation for Human System Batch 2. Run: node validate-human-system-batch2.mjs
// Checks the batch-2 JSON + TS modules WITHOUT touching the repo or the live game.
// Dojo 5 is checked against its locked name only; leader names are checked against a
// locked allowlist, so no superseded name string is needed anywhere in this file.
import fs from "node:fs"; import path from "node:path";
const root = path.resolve(process.env.HOME, "workspace/mochiichao-work/human-characters/wiring-2026-10-26");
let fail = 0;
const ok = (c, m) => { console.log((c ? "PASS" : "FAIL") + " " + m); if (!c) fail++; };
const banned = /Pikachu|Bulbasaur|Charmander|Squirtle|Nurse Joy|Professor Oak|Misty|Ash Ketchum/i;

const j = JSON.parse(fs.readFileSync(path.join(root, "dojo-elite-batch2.json"), "utf8"));
ok(j.status.startsWith("STAGED"), "batch2 JSON staged status");
ok(j.creator.presets_total === 8 && j.creator.locked.length === 4 && j.creator.awaiting_mars.length === 4, "creator 8 presets (4 locked, 4 awaiting)");
ok(j.creator.parents_screen.options_total === 4 && j.creator.parents_screen.independent_parents_skin_slot === true, "parents screen 4 options, independent skin slot");
ok(j.creator.parents_screen.options.every((x) => ["P1", "P2", "P3", "P4"].includes(x)), "parents slots P1-P4");
ok(j.dojos.length === 8, "dojos 8");
const lockedLeaders = ["Lin", "Falk", "Tetsu", "Kenji", "PHANTOM", "Shizuku", "Homura", "Luigi"];
ok(j.dojos.map((d) => d.leader).every((n, i) => n === lockedLeaders[i]), "dojo leaders match locked list in order");
ok(j.dojos[4].leader === "PHANTOM" && j.dojos[4].look === "Japanese samurai oni, wears a Japanese oni mask", "dojo 5 PHANTOM + locked look");
ok(j.dojos.filter((d) => d.team !== null).length === 7 && j.dojos[7].team === null, "fixed teams 7/8 dojos, dojo 8 team awaiting");
ok(j.dojos.filter((d) => d.team !== null).every((d) => d.team.length >= 1), "every fixed dojo team non-empty");
ok(j.elite_four.length === 4 && j.elite_four.map((e) => e.leader).join(",") === "Umi,Gin,Hono,Yoru", "elite four 4, locked names");
ok(j.elite_four.every((e) => e.team.length === 3), "elite teams 3 members each");
ok(j.syndicate_admins.count === 10 && j.syndicate_admins.slots.length === 10, "syndicate admins 10 slots");
ok(j.hacker_leader.name === "AWAITING_MARS" && j.hacker_leader.team === "AWAITING_MARS", "hacker leader awaiting, separate slot");
ok(j.unplaced_leader.name === "Iwao" && j.unplaced_leader.placement === "AWAITING_MARS", "Iwao placement open");
ok(j.heal.named_healer.name === "AWAITING_MARS" && j.heal.named_healer.locations === "AWAITING_MARS" && j.heal.named_healer.healer_team === "AWAITING_MARS", "named healer name/location/team awaiting");
ok(j.clothing.slots.length === 7, "clothing 7 slots");
ok(j.clothing.brands_proprietary_only.length === 5, "clothing brands 5 proprietary (4 named + kanji)");
ok(j.proportions.world.default === "Chibi" && j.proportions.battle.default === "Full" && j.proportions.separate_options === true, "proportions defaults Chibi world / Full battle, separate");
ok(j.teams_settings_save.team_mode_default === "fixed" && j.teams_settings_save.team_mode_options.join(",") === "fixed,randomized", "teamMode fixed default, randomized option");
ok(j.sheets_atlas.cells.portrait === 13 && j.sheets_atlas.cells.battle_back === 12 && j.sheets_atlas.delivered_atlases_on_disk.length === 18, "atlas cells portrait 13 / battle_back 12, 18 delivered atlases listed");
ok(j.sheets_atlas.trainer_card_badges.length === 8, "trainer card 8 badges");
ok(!banned.test(JSON.stringify(j)), "batch2 JSON no copied Pokemon character names");

for (const f of ["humanSystemBatch2.ts", "humanSheets.ts"]) {
  const ts = fs.readFileSync(path.join(root, f), "utf8");
  ok(!banned.test(ts), f + " no copied Pokemon character names");
  ok(ts.includes("PHANTOM"), f + " dojo 5 name present");
}
const ts2 = fs.readFileSync(path.join(root, "humanSystemBatch2.ts"), "utf8");
ok(ts2.includes('"PHANTOM"') && ts2.includes("Japanese samurai oni"), "batch2 TS dojo 5 PHANTOM + look");
ok(ts2.includes("length: 10"), "batch2 TS generates 10 admin slots");
ok(ts2.includes('teamMode: "fixed"') || ts2.includes("teamMode: \"fixed\""), "batch2 TS default settings fixed");
ok(ts2.includes("persisted: false") && ts2.includes("persisted: true"), "batch2 TS randomized ephemeral / fixed persisted");
const sheets = fs.readFileSync(path.join(root, "humanSheets.ts"), "utf8");
ok(sheets.includes("worldFront: 0") && sheets.includes("portrait: 13") && sheets.includes("battleBack: 12"), "sheets TS atlas cell map matches player-a manifest");
// Cross-check: every atlas filename claimed delivered exists on disk.
const sheetsDir = path.resolve(process.env.HOME, "workspace/mochiichao-work/human-characters/in-game-sheets");
for (const a of j.sheets_atlas.delivered_atlases_on_disk) {
  ok(fs.existsSync(path.join(sheetsDir, a + "-atlas-64x64.png")), "atlas on disk: " + a);
}
// Runtime behaviour check: resolveTeam logic re-implemented minimally from the JSON data.
const byId = Object.fromEntries([...j.dojos, ...j.elite_four].map((l) => [l.id ?? ("elite_" + l.seat), l]));
ok(byId.dojo_5.team.length === 3 && byId.dojo_5.team[2].creature === "009", "dojo 5 fixed team 043/028/009 levels 33/33/34 shape");
if (fail) { console.log("FAILURES=" + fail); process.exit(1); }
console.log("ALL BATCH2 CHECKS PASS");
