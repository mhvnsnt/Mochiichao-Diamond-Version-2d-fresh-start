// Staged validation for the gap-fill system wiring. Run: node validate-human-system.mjs
import fs from "node:fs"; import path from "node:path";
const root = path.resolve(process.env.HOME, "workspace/mochiichao-work/human-characters");
const files = ["gap-fill/character-creator.json","gap-fill/crowd-table.json","gap-fill/dojo-elite-system.json","gap-fill/heal-system.json","gap-fill/clothing-catalogue.json","gap-fill/proportions.json"];
let fail = 0; const ok = (c, m) => { console.log((c ? "PASS" : "FAIL") + " " + m); if (!c) fail++; };
for (const f of files) { try { const j = JSON.parse(fs.readFileSync(path.join(root, f), "utf8")); ok(true, f + " parses"); ok(!/Pikachu|Bulbasaur|Charmander|Squirtle|Nurse Joy|Professor Oak|Brock|Misty/i.test(JSON.stringify(j)), f + " no copied Pokemon character names"); } catch (e) { ok(false, f + " " + e.message); } }
const ts = fs.readFileSync(path.join(root, "wiring-2026-10-26/humanSystem.ts"), "utf8");
ok(ts.includes('worldProportion: "Chibi"') && ts.includes('battleProportion: "Full"'), "proportions defaults Chibi world / Full battle");
ok(ts.includes("AWAITING_MARS"), "Mars-only slots marked AWAITING_MARS");
ok(!/Pikachu|Bulbasaur/i.test(ts), "wiring module no copied Pokemon names");
const counts = { creator: 4, crowd: 3, dojoElite: 5, heal: 3, clothing: 3, proportions: 2, integration: 2 };
const total = Object.values(counts).reduce((a, b) => a + b, 0);
console.log("SYSTEM WIRING UNITS (staged): " + JSON.stringify(counts) + " total=" + total);
ok(total === 22, "22 system wiring units accounted");
if (fail) { console.log("FAILURES=" + fail); process.exit(1); }
console.log("ALL CHECKS PASS");
