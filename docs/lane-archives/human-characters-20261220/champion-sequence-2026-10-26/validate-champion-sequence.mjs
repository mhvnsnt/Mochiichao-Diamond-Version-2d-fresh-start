// Validator for the staged champion-sequence slice. Run: node validate-champion-sequence.mjs
// Exits non-zero on any failure. Does NOT edit the repo: it transpiles the
// staged TS to a temp dir with the work clone's tsc binary (read-only use)
// and runs behavioural tests against the compiled module, plus text checks.
import { readFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";

const dir = dirname(fileURLToPath(import.meta.url));
const tsPath = join(dir, "mythar-midbattle-dialogue-swap.ts");
const specPath = join(dir, "CHAMPION-SEQUENCE-SPEC-2026-10-26.md");
const artPath = join(dir, "MYTHAR-ART-NOTES-2026-10-26.md");
const ts = readFileSync(tsPath, "utf8");
const spec = readFileSync(specPath, "utf8");
const art = readFileSync(artPath, "utf8");

let failures = 0;
function check(name, ok, detail = "") {
  console.log(`${ok ? "PASS" : "FAIL"} ${name}${detail ? ` — ${detail}` : ""}`);
  if (!ok) failures++;
}

// --- text checks: sequence order, locked line, no shipped Pokemon names ---
const LOCKED = "I am Mythar. The end of all challengers.";
const orderNames = ["Umi", "Gin", "Hono", "Yoru", "Hex", "Mythar"];
const idxInTs = orderNames.map((n) => ts.indexOf(`name: "${n}"`));
check("sequence order in TS (Umi,Gin,Hono,Yoru,Hex,Mythar)",
  idxInTs.every((i) => i >= 0) && idxInTs.every((v, i, a) => i === 0 || v > a[i - 1]),
  idxInTs.join(","));
for (const n of orderNames) check(`sequence name in spec: ${n}`, spec.includes(n));
check("locked Mythar line verbatim in TS, exactly once",
  ts.split(LOCKED).length - 1 === 1, `count=${ts.split(LOCKED).length - 1}`);
check("locked Mythar line verbatim in spec", spec.includes(LOCKED));
check("only one locked:true dialogue row in TS",
  (ts.match(/locked: true/g) || []).length === 1);
check("Mythar team is roster 331 with level null (OPEN, not copied 003 Lv65)",
  ts.includes('rosterId: "331", level: null') && !ts.includes("Mythic Pulse"));
check("Hex lane team present (006/009/003/012/021/046 Lv55-57)",
  ["level: 55", "level: 56", "level: 57"].every((s) => ts.includes(s)));
const banned = ["Pikachu", "Charizard", "Mewtwo", "Arceus", "Bulbasaur", "Gengar", "Ash ", "Misty", "Brock"];
for (const f of [ts, art]) {
  for (const b of banned) check(`no Pokemon name shipped (${b.trim()})`, !f.includes(b));
}
check("art notes flag human face as DRAFT / eye-check", art.includes("DRAFT") && art.includes("eye-check"));
check("art notes carry locked mochi attributes (#f0eee4, six wings, three rings)",
  art.includes("#f0eee4") && art.includes("six") && art.includes("three floating"));
check("spec states decomp limit (no generic mid-battle table in decomp)",
  spec.includes("does not contain a generic") || spec.includes("does NOT contain") || spec.includes("none of the three decomp"));

// --- behavioural checks: transpile staged TS, run the state machine ---
const outDir = mkdtempSync(join(tmpdir(), "mythar-swap-"));
const tsc = "/home/hatch/workspace/mochiichao-work/fresh-start/node_modules/.bin/tsc";
execFileSync(tsc, [tsPath, "--outDir", outDir, "--module", "nodenext", "--target", "es2022", "--moduleResolution", "nodenext"]);
const m = await import(join(outDir, "mythar-midbattle-dialogue-swap.js"));

// Test dummy only — "Test Move" is not a Mythar move; Mythar's move list is OPEN.
const battler = { hp: 100, maxHp: 100, attack: 50, defense: 50, status: null, moves: ["Test Move"] };
const s = m.initialMytharState(battler);
const intro = m.startMytharEncounter(s);
check("intro returns locked line in human form", intro.text === LOCKED && s.form === "human" && s.dialogueOpen);
m.closeIntroTransformToBattle(s);
check("after intro, battle phase in mochi form", s.phase === "battle" && s.form === "mochi" && !s.dialogueOpen);
check("no trigger above 75%", m.checkMidBattleTriggers(s) === null);
s.battler.hp = 70;
const d75 = m.checkMidBattleTriggers(s);
check("75% trigger fires, human form, dialogue open", d75?.id === "mythar-hp75" && s.form === "human" && s.dialogueOpen);
const snap = JSON.stringify(s.battler);
m.closeMidBattleDialogue(s);
check("swap-back rule: battle resumes in mochi, battler unchanged", s.phase === "battle" && s.form === "mochi" && JSON.stringify(s.battler) === snap);
check("trigger fires once only", m.checkMidBattleTriggers(s) === null);
s.battler.hp = 40;
const d50 = m.checkMidBattleTriggers(s);
check("50% trigger fires next", d50?.id === "mythar-hp50");
m.closeMidBattleDialogue(s);
s.battler.hp = 20;
const d25 = m.checkMidBattleTriggers(s);
check("25% trigger fires next", d25?.id === "mythar-hp25");
m.closeMidBattleDialogue(s);
check("live-battle invariant holds", m.assertLiveBattleForm(s));
const defeat = m.onMytharDefeated(s);
check("defeat returns to human form, dialogue open", defeat.id === "mythar-defeat" && s.form === "human" && s.dialogueOpen);
m.closeDefeatDialogue(s);
check("encounter ends in human form", s.phase === "ended" && s.form === "human");
const s2 = m.initialMytharState(battler);
m.startMytharEncounter(s2); m.closeIntroTransformToBattle(s2);
const win = m.onPlayerDefeated(s2);
check("player defeat shows human win slot (draft)", win.id === "mythar-win" && s2.form === "human");

console.log(failures === 0 ? "\nALL CHECKS PASS" : `\n${failures} CHECK(S) FAILED`);
process.exit(failures === 0 ? 0 : 1);
