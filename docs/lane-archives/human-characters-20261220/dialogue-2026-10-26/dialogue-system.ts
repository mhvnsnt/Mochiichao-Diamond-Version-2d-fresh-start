// DRAFT / SHOW-FIRST ONLY -- STAGED, NOT IN REPO, NOT WIRED TO THE GAME, NOT LIVE.
// Human-lane dialogue system, 2026-10-26. Structure/rules/data shapes pulled from
// Pokemon decomp files only (FireRed FLAG_BADGE01_GET..08_GET + NUM_BADGES 8;
// Black 2 trainer record shape {class, battle_style, items, ai_flags, heals, money,
// reward, party[], messages[]}, rebuilt here with Mochiichao field names).
// NO Pokemon character names, species names, town names, or exact dialogue lines
// are copied into this file. All spoken lines live in dialogue-drafts.json and are
// DRAFTS until Mars approves them line by line. Champion-after-Elite is UNRESOLVED
// and is deliberately NOT decided here: the Elite 4 after-text points only at the
// Plateau road, never at a named champion.

export type DialogueSlot = "intro" | "aboutToWin" | "defeat" | "after";

export const SPEECH_ORDER: DialogueSlot[] = ["intro", "aboutToWin", "defeat", "after"];

export interface SpeechSet {
  intro: string[];
  aboutToWin: string[];
  defeat: string[];
  after: string[];
}

export type LeaderKind = "dojo" | "elite";

export interface LeaderDialogue {
  id: string;
  name: string;
  kind: LeaderKind;
  dojoNumber?: number;
  eliteSeat?: number;
  theme: string;
  town: string;
  fragmentName: string | null;
  badgeFlag: string | null;
  voiceNote: string;
  speeches: SpeechSet;
}

// Locked names, Mars 2026-10-26. Dojo 5 is PHANTOM (samurai oni mask look).
// Iwao (rock mould) has placement open, so he has NO dialogue slot here yet.
export const LOCKED_DIALOGUE_IDS = [
  "dojo_3_tetsu",
  "dojo_4_kenji",
  "dojo_5_phantom",
  "dojo_6_shizuku",
  "dojo_7_homura",
  "elite_1_umi",
  "elite_2_gin",
  "elite_3_hono",
  "elite_4_yoru",
] as const;

export const DOJO_IDS = [
  "dojo_1",
  "dojo_2",
  "dojo_3",
  "dojo_4",
  "dojo_5",
  "dojo_6",
  "dojo_7",
  "dojo_8",
] as const;
export type DojoId = (typeof DOJO_IDS)[number];

export function badgeFlagFor(dojoNumber: number): string {
  return `dojo_${dojoNumber}_defeated`;
}

// Exit / flag checks. These mirror the decomp badge-flag pattern: a flag is set
// only on defeat, and gates read flags, never dialogue text.
export function canChallengeDojo(defeated: DojoId[], dojoNumber: number): boolean {
  if (dojoNumber <= 1) return true;
  const prev = `dojo_${dojoNumber - 1}` as DojoId;
  return defeated.includes(prev);
}

export function canEnterEliteFour(defeated: DojoId[]): boolean {
  return DOJO_IDS.every((d) => defeated.includes(d));
}

export function canEnterVictoryRoute(defeated: DojoId[]): boolean {
  return defeated.includes("dojo_8");
}

export function nextDojo(defeated: DojoId[]): DojoId | null {
  return DOJO_IDS.find((d) => !defeated.includes(d)) ?? null;
}

// Elite Four order check: seats run 1 -> 2 -> 3 -> 4, no skipping.
export function nextEliteSeat(defeatedSeats: number[]): number | null {
  for (let seat = 1; seat <= 4; seat++) {
    if (!defeatedSeats.includes(seat)) return seat;
  }
  return null;
}

// About-to-win trigger, modelled on the approved Falk pattern: the leader's
// about-to-win lines fire when the PLAYER is down to their last creature while
// the leader still has at least two standing. It never fires after defeat.
export function shouldShowAboutToWin(
  playerCreaturesLeft: number,
  leaderCreaturesLeft: number,
  battleOver: boolean,
): boolean {
  if (battleOver) return false;
  return playerCreaturesLeft <= 1 && leaderCreaturesLeft >= 2;
}

// Speech selection for one interaction.
// - First challenge, before battle: intro.
// - Mid-battle trigger: aboutToWin.
// - On defeat: defeat, then after (badge handover for dojos, next-seat
//   pointer for elites). The badge flag is set exactly once, on defeat.
// - Re-talking after defeat: after lines only, repeated. Never replays intro
//   as a fresh challenge, and never hands a second badge.
export function speechFor(
  leader: LeaderDialogue,
  state: "firstTalk" | "midBattle" | "defeated" | "revisit",
  flags: { defeatedFlagSet: boolean },
): { slot: DialogueSlot; lines: string[]; grantBadge: boolean } {
  switch (state) {
    case "firstTalk":
      return { slot: "intro", lines: leader.speeches.intro, grantBadge: false };
    case "midBattle":
      return { slot: "aboutToWin", lines: leader.speeches.aboutToWin, grantBadge: false };
    case "defeated":
      return {
        slot: "after",
        lines: leader.speeches.after,
        grantBadge: leader.kind === "dojo" && !flags.defeatedFlagSet,
      };
    case "revisit":
      return { slot: "after", lines: leader.speeches.after, grantBadge: false };
  }
}

// Badge handover gate: a dojo leader grants their fragment only when all of
// these hold. Elites never grant a fragment (fragmentName null, badgeFlag null).
export function handoverGate(leader: LeaderDialogue, battleWon: boolean, alreadyHasFlag: boolean): boolean {
  if (leader.kind !== "dojo") return false;
  if (!battleWon) return false;
  if (alreadyHasFlag) return false;
  return leader.fragmentName !== null && leader.badgeFlag !== null;
}

// Structural validation for a draft record. Spoken-line content rules
// (no em dash, no code/meta annotations inside a line) are enforced by
// validate-dialogue.mjs against the JSON file.
export function validateLeaderRecord(leader: LeaderDialogue): string[] {
  const errors: string[] = [];
  for (const slot of SPEECH_ORDER) {
    const lines = leader.speeches[slot];
    if (!lines || lines.length === 0) errors.push(`${leader.id}: empty slot ${slot}`);
    for (const line of lines ?? []) {
      if (!line.trim()) errors.push(`${leader.id}: blank line in ${slot}`);
      if (line.includes("—") || line.includes("–")) errors.push(`${leader.id}: em/en dash in ${slot}`);
      if (/[\[\]{}<>`]/.test(line)) errors.push(`${leader.id}: code/meta annotation in ${slot}`);
    }
  }
  if (leader.kind === "dojo") {
    if (!leader.fragmentName) errors.push(`${leader.id}: dojo leader needs a fragment name`);
    if (!leader.badgeFlag) errors.push(`${leader.id}: dojo leader needs a badge flag`);
  } else {
    if (leader.fragmentName !== null) errors.push(`${leader.id}: elite must not grant a fragment`);
    if (leader.badgeFlag !== null) errors.push(`${leader.id}: elite must not set a badge flag`);
  }
  return errors;
}
