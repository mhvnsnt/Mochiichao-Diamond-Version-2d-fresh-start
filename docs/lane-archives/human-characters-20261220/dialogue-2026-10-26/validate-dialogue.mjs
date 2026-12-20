// DRAFT / SHOW-FIRST ONLY -- validator for dialogue-drafts.json. Staged, not in repo.
// Checks: 9 leaders, 4 speech slots each, no blank lines, no em/en dash in spoken
// lines, no code/meta annotations inside spoken lines, dojo leaders carry a fragment
// + badge flag, elites carry neither, seat/dojo order intact, locked names present.
// Run: node validate-dialogue.mjs
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const dir = dirname(fileURLToPath(import.meta.url));
const data = JSON.parse(readFileSync(join(dir, "dialogue-drafts.json"), "utf8"));
const errors = [];
const SLOTS = ["intro", "aboutToWin", "defeat", "after"];
const EXPECTED = [
  ["dojo_3_tetsu", "Tetsu", "dojo", 3, null],
  ["dojo_4_kenji", "Kenji", "dojo", 4, null],
  ["dojo_5_phantom", "Phantom", "dojo", 5, null],
  ["dojo_6_shizuku", "Shizuku", "dojo", 6, null],
  ["dojo_7_homura", "Homura", "dojo", 7, null],
  ["elite_1_umi", "Umi", "elite", null, 1],
  ["elite_2_gin", "Gin", "elite", null, 2],
  ["elite_3_hono", "Hono", "elite", null, 3],
  ["elite_4_yoru", "Yoru", "elite", null, 4],
];

if (data.status && !data.status.includes("DRAFT")) errors.push("file status must say DRAFT");
if (data.leaders.length !== 9) errors.push(`expected 9 leaders, got ${data.leaders.length}`);
const byId = new Map(data.leaders.map((l) => [l.id, l]));
let totalSpeeches = 0;
let totalLines = 0;
for (const [id, name, kind, dojoNumber, eliteSeat] of EXPECTED) {
  const l = byId.get(id);
  if (!l) { errors.push(`missing leader ${id}`); continue; }
  if (l.name !== name) errors.push(`${id}: name mismatch, got ${l.name}`);
  if (l.kind !== kind) errors.push(`${id}: kind mismatch`);
  if (dojoNumber !== null && l.dojoNumber !== dojoNumber) errors.push(`${id}: dojo number mismatch`);
  if (eliteSeat !== null && l.eliteSeat !== eliteSeat) errors.push(`${id}: elite seat mismatch`);
  if (kind === "dojo") {
    if (!l.fragmentName) errors.push(`${id}: dojo needs fragmentName`);
    if (l.badgeFlag !== `dojo_${dojoNumber}_defeated`) errors.push(`${id}: badge flag mismatch, got ${l.badgeFlag}`);
  } else {
    if (l.fragmentName !== null) errors.push(`${id}: elite must not grant a fragment`);
    if (l.badgeFlag !== null) errors.push(`${id}: elite must not set a badge flag`);
  }
  for (const slot of SLOTS) {
    const lines = l.speeches?.[slot];
    if (!Array.isArray(lines) || lines.length === 0) { errors.push(`${id}: empty slot ${slot}`); continue; }
    totalSpeeches += 1;
    for (const line of lines) {
      totalLines += 1;
      if (!line || !line.trim()) errors.push(`${id} ${slot}: blank line`);
      if (line.includes("\u2014") || line.includes("\u2013")) errors.push(`${id} ${slot}: em/en dash in spoken line`);
      if (/[\[\]{}<>`]/.test(line)) errors.push(`${id} ${slot}: code/meta annotation in spoken line`);
      if (/TODO|AWAITING|FLAG_/.test(line)) errors.push(`${id} ${slot}: meta placeholder in spoken line`);
    }
  }
}
const extra = data.leaders.map((l) => l.id).filter((id) => !EXPECTED.some((e) => e[0] === id));
if (extra.length) errors.push(`unexpected leaders: ${extra.join(", ")}`);
console.log(`leaders: ${data.leaders.length}/9`);
console.log(`speeches: ${totalSpeeches}/36`);
console.log(`lines: ${totalLines}`);
console.log(`open slots noted (not drafted): ${(data.openSlotsNotDrafted ?? []).length}`);
if (errors.length) {
  console.log("FAIL:");
  for (const e of errors) console.log(` - ${e}`);
  process.exit(1);
}
console.log("ALL CHECKS PASS");
