/**
 * Mythar mid-battle dialogue + sprite-swap module — STAGED ONLY.
 *
 * Not wired into the game, not committed, not pushed, no PR.
 * Pure TypeScript, no imports, no game-engine dependency: the battle loop
 * adopts it by calling the exported functions at the points named below.
 *
 * Adapted patterns (see CHAMPION-SEQUENCE-SPEC-2026-10-26.md §7 for the
 * decomp citations — structure only, no Pokemon species, characters,
 * cries, or exact dialogue shipped):
 *  - Dialogue lines are data rows pulled by trigger ID (FireRed battle
 *    string table shape; HeartGold / Black 2 trainer message slots
 *    INTRO / LOSE / AFTER / WIN), extended here with a NEW mid-battle
 *    slot family the original slot sets do not have.
 *  - The displayed sprite can differ from the underlying battler
 *    (FireRed transformSpecies: sprite coords follow the override while
 *    party data is untouched). Here the override is Mythar's form.
 *  - Form changes are explicit, reasoned function calls
 *    (Black 2 form-change function shape), recorded in the event log.
 *
 * Locked line: the Mythar INTRO row below carries Mars's own verbatim
 * line (2026-10-26 ~14:15 CDT), flagged as locked. Every other line
 * below is DRAFT and is flagged as unlocked — draft lines must be
 * replaced before ship. (The verbatim line appears once in this file,
 * in that row only, so the validator can count it.)
 */

// ---------------------------------------------------------------- sequence

export type BattleForm = "human" | "mochi";

export interface PartyMember {
  /** Mochiichao roster ID, e.g. "003". Never a Pokemon species. */
  rosterId: string;
  /** null = level OPEN / not decided, never ship as 0. */
  level: number | null;
}

export interface SequenceStep {
  order: number;
  kind: "elite" | "champion" | "final";
  name: string;
  theme: string;
  team: PartyMember[];
  reward: number | null; // null = OPEN, not zero
  /** Dialogue slot present in the staged data, text not locked unless noted. */
  dialogueLocked: boolean;
}

/** Locked order: Elite Four (Umi, Gin, Hono, Yoru) -> Champion Hex -> Mythar. */
export const CHAMPION_SEQUENCE: SequenceStep[] = [
  { order: 1, kind: "elite", name: "Umi", theme: "Water",
    team: [{ rosterId: "003", level: 50 }, { rosterId: "025", level: 50 }, { rosterId: "028", level: 51 }],
    reward: 5000, dialogueLocked: false },
  { order: 2, kind: "elite", name: "Gin", theme: "Chrome",
    team: [{ rosterId: "006", level: 51 }, { rosterId: "034", level: 51 }, { rosterId: "023", level: 52 }],
    reward: 5500, dialogueLocked: false },
  { order: 3, kind: "elite", name: "Hono", theme: "Flame",
    team: [{ rosterId: "012", level: 52 }, { rosterId: "046", level: 52 }, { rosterId: "045", level: 53 }],
    reward: 6000, dialogueLocked: false },
  { order: 4, kind: "elite", name: "Yoru", theme: "Umbral",
    team: [{ rosterId: "009", level: 53 }, { rosterId: "043", level: 53 }, { rosterId: "028", level: 54 }],
    reward: 6500, dialogueLocked: false },
  // Hex team is the LANE team (trainer-teams row R1-061); final confirmation OPEN.
  { order: 5, kind: "champion", name: "Hex", theme: "Rival",
    team: [
      { rosterId: "006", level: 55 }, { rosterId: "009", level: 55 },
      { rosterId: "003", level: 56 }, { rosterId: "012", level: 56 },
      { rosterId: "021", level: 57 }, { rosterId: "046", level: 57 },
    ],
    reward: 10000, dialogueLocked: false },
  // Mythar fight: the battler IS creature #331. Level / reward OPEN (null),
  // deliberately NOT copied from the old human-Mythar 003 Lv65 entry or
  // from the separate Region 5 Grand Champion entry.
  { order: 6, kind: "final", name: "Mythar", theme: "Mythic",
    team: [{ rosterId: "331", level: null }],
    reward: null, dialogueLocked: true },
];

// ------------------------------------------------------------- dialogue rows

export type DialogueSlot =
  | "INTRO" | "LOSE" | "AFTER" | "WIN"
  | "MIDBATTLE_HP_75" | "MIDBATTLE_HP_50" | "MIDBATTLE_HP_25"
  | "MIDBATTLE_DEFEAT";

export interface DialogueRow {
  id: string;
  slot: DialogueSlot;
  speakerForm: BattleForm; // form visible while this line shows
  text: string;
  locked: boolean; // true ONLY for Mars's verbatim line
}

/** Mythar dialogue. Only the INTRO row is locked. */
export const MYTHAR_DIALOGUE: DialogueRow[] = [
  { id: "mythar-intro", slot: "INTRO", speakerForm: "human",
    text: "I am Mythar. The end of all challengers.", locked: true },
  // DRAFT rows — trigger points staged, wording NOT locked, replace before ship.
  { id: "mythar-hp75", slot: "MIDBATTLE_HP_75", speakerForm: "human",
    text: "[DRAFT — Mars eye-check: Mythar speaks at 75% HP.]", locked: false },
  { id: "mythar-hp50", slot: "MIDBATTLE_HP_50", speakerForm: "human",
    text: "[DRAFT — Mars eye-check: Mythar speaks at 50% HP.]", locked: false },
  { id: "mythar-hp25", slot: "MIDBATTLE_HP_25", speakerForm: "human",
    text: "[DRAFT — Mars eye-check: Mythar speaks at 25% HP.]", locked: false },
  { id: "mythar-defeat", slot: "MIDBATTLE_DEFEAT", speakerForm: "human",
    text: "[DRAFT — Mars eye-check: Mythar defeat line, spoken in human form.]", locked: false },
  { id: "mythar-win", slot: "WIN", speakerForm: "human",
    text: "[DRAFT — Mars eye-check: Mythar win line, spoken in human form.]", locked: false },
];

// ------------------------------------------------------------ trigger table

export type TriggerCondition =
  | { type: "hpAtOrBelow"; fraction: number }
  | { type: "onDefeat" }
  | { type: "onPlayerCreatureFaint"; enabled: boolean };

export interface MidBattleTrigger {
  id: string;
  dialogueId: string;
  condition: TriggerCondition;
  /** Dialogue is shown in human form, then the sprite swaps BACK to mochi. */
  formDuringDialogue: BattleForm;
  formAfterDialogue: BattleForm;
  once: true;
}

export const MYTHAR_MIDBATTLE_TRIGGERS: MidBattleTrigger[] = [
  { id: "t-hp75", dialogueId: "mythar-hp75",
    condition: { type: "hpAtOrBelow", fraction: 0.75 },
    formDuringDialogue: "human", formAfterDialogue: "mochi", once: true },
  { id: "t-hp50", dialogueId: "mythar-hp50",
    condition: { type: "hpAtOrBelow", fraction: 0.5 },
    formDuringDialogue: "human", formAfterDialogue: "mochi", once: true },
  { id: "t-hp25", dialogueId: "mythar-hp25",
    condition: { type: "hpAtOrBelow", fraction: 0.25 },
    formDuringDialogue: "human", formAfterDialogue: "mochi", once: true },
  { id: "t-defeat", dialogueId: "mythar-defeat",
    condition: { type: "onDefeat" },
    formDuringDialogue: "human", formAfterDialogue: "human", once: true },
  // Slot exists but NOT enabled for Mythar in this slice (Mars decides).
  { id: "t-player-faint", dialogueId: "mythar-win",
    condition: { type: "onPlayerCreatureFaint", enabled: false },
    formDuringDialogue: "human", formAfterDialogue: "mochi", once: true },
];

// -------------------------------------------------------------- state machine

export type EncounterPhase =
  | "notStarted"
  | "introDialogue"   // human form, locked line
  | "introTransform"  // human -> mochi, battle about to start
  | "battle"          // mochi form, moves resolve
  | "midBattleDialogue" // human form, fight paused
  | "midBattleSwapBack" // human -> mochi, about to resume
  | "defeatDialogue"  // human form, Mythar defeated
  | "playerDefeatDialogue" // human form, player defeated
  | "ended";

export interface BattlerSnapshot {
  /** These persist unchanged across EVERY sprite swap. */
  hp: number;
  maxHp: number;
  attack: number;
  defense: number;
  status: string | null;
  moves: string[];
}

export interface MytharBattleState {
  phase: EncounterPhase;
  form: BattleForm;
  battler: BattlerSnapshot;
  firedTriggers: string[];
  dialogueOpen: boolean;
  currentDialogueId: string | null;
  /** Human-readable audit trail: every form change carries its reason. */
  events: string[];
}

export function initialMytharState(battler: BattlerSnapshot): MytharBattleState {
  return {
    phase: "notStarted", form: "human", battler: { ...battler, moves: [...battler.moves] },
    firedTriggers: [], dialogueOpen: false, currentDialogueId: null, events: [],
  };
}

function swapForm(state: MytharBattleState, to: BattleForm, reason: string): void {
  // Swap-back rule: visual only. The battler snapshot is never touched here.
  state.form = to;
  state.events.push(`swap:${state.phase}:${to}:${reason}`);
}

/** Start the encounter: human form, intro dialogue open, locked line showing. */
export function startMytharEncounter(state: MytharBattleState): DialogueRow {
  if (state.phase !== "notStarted") throw new Error("encounter already started");
  state.phase = "introDialogue";
  state.form = "human";
  state.dialogueOpen = true;
  const intro = MYTHAR_DIALOGUE.find((d) => d.id === "mythar-intro");
  if (!intro) throw new Error("locked Mythar intro line missing");
  state.currentDialogueId = intro.id;
  state.events.push("start:introDialogue:human");
  return intro;
}

/** Close the intro line: transform human -> mochi, then battle starts. */
export function closeIntroTransformToBattle(state: MytharBattleState): void {
  if (state.phase !== "introDialogue" || !state.dialogueOpen) {
    throw new Error("closeIntro called outside intro dialogue");
  }
  state.dialogueOpen = false;
  state.currentDialogueId = null;
  state.phase = "introTransform";
  swapForm(state, "mochi", "intro-transform");
  state.phase = "battle";
  state.events.push("battle:start:mochi");
}

/**
 * Check mid-battle triggers. Call ONLY after damage resolution / at a turn
 * boundary — never mid-animation. Returns the dialogue row to show, or null.
 * Firing a trigger pauses the fight in human form; the caller MUST call
 * closeMidBattleDialogue() before the next move resolves.
 */
export function checkMidBattleTriggers(
  state: MytharBattleState,
): DialogueRow | null {
  if (state.phase !== "battle" || state.dialogueOpen) return null;
  const hpFraction = state.battler.maxHp > 0 ? state.battler.hp / state.battler.maxHp : 0;
  for (const trigger of MYTHAR_MIDBATTLE_TRIGGERS) {
    if (state.firedTriggers.includes(trigger.id)) continue;
    if (trigger.condition.type === "onPlayerCreatureFaint" && !trigger.condition.enabled) continue;
    if (trigger.condition.type === "onDefeat") continue; // handled by onMytharDefeated()
    if (trigger.condition.type === "hpAtOrBelow" && hpFraction > trigger.condition.fraction) continue;
    // Fire: swap to human, open dialogue, record once.
    state.firedTriggers.push(trigger.id);
    state.phase = "midBattleDialogue";
    swapForm(state, trigger.formDuringDialogue, `trigger:${trigger.id}`);
    state.dialogueOpen = true;
    state.currentDialogueId = trigger.dialogueId;
    state.events.push(`trigger:${trigger.id}:dialogue:${trigger.dialogueId}`);
    const row = MYTHAR_DIALOGUE.find((d) => d.id === trigger.dialogueId);
    if (!row) throw new Error(`dialogue row missing for trigger ${trigger.id}`);
    return row;
  }
  return null;
}

/**
 * Swap-back rule, enforced: closing mid-battle dialogue ALWAYS returns the
 * sprite to mochi form before the battle phase resumes. A live battle
 * never ends a turn in human form.
 */
export function closeMidBattleDialogue(state: MytharBattleState): void {
  if (state.phase !== "midBattleDialogue" || !state.dialogueOpen) {
    throw new Error("closeMidBattleDialogue called outside mid-battle dialogue");
  }
  state.dialogueOpen = false;
  state.currentDialogueId = null;
  state.phase = "midBattleSwapBack";
  swapForm(state, "mochi", "swap-back-after-dialogue");
  state.phase = "battle";
  state.events.push("battle:resume:mochi");
}

/** Mythar defeated: close any open dialogue first, then human defeat line. */
export function onMytharDefeated(state: MytharBattleState): DialogueRow {
  if (state.dialogueOpen && state.phase === "midBattleDialogue") {
    // Rule: battle never ends with a dialogue box open mid-fight.
    state.dialogueOpen = false;
    state.currentDialogueId = null;
  }
  if (!state.firedTriggers.includes("t-defeat")) state.firedTriggers.push("t-defeat");
  state.phase = "defeatDialogue";
  swapForm(state, "human", "defeat-return-human");
  state.dialogueOpen = true;
  const row = MYTHAR_DIALOGUE.find((d) => d.id === "mythar-defeat");
  if (!row) throw new Error("Mythar defeat row missing");
  state.currentDialogueId = row.id;
  state.events.push("defeat:dialogue:human");
  return row;
}

/** Close the defeat line: encounter ends in human form. */
export function closeDefeatDialogue(state: MytharBattleState): void {
  if (state.phase !== "defeatDialogue" || !state.dialogueOpen) {
    throw new Error("closeDefeatDialogue called outside defeat dialogue");
  }
  state.dialogueOpen = false;
  state.currentDialogueId = null;
  state.phase = "ended";
  state.events.push("ended:human");
}

/** Player defeated: human win line slot (DRAFT text). */
export function onPlayerDefeated(state: MytharBattleState): DialogueRow {
  if (state.dialogueOpen && state.phase === "midBattleDialogue") {
    state.dialogueOpen = false;
    state.currentDialogueId = null;
  }
  state.phase = "playerDefeatDialogue";
  swapForm(state, "human", "player-defeat-return-human");
  state.dialogueOpen = true;
  const row = MYTHAR_DIALOGUE.find((d) => d.id === "mythar-win");
  if (!row) throw new Error("Mythar win row missing");
  state.currentDialogueId = row.id;
  return row;
}

/** Guard the swap-back invariant for any state: live battle => mochi form. */
export function assertLiveBattleForm(state: MytharBattleState): boolean {
  if (state.phase === "battle") return state.form === "mochi" && !state.dialogueOpen;
  if (state.phase === "midBattleDialogue") return state.form === "human" && state.dialogueOpen;
  return true;
}
