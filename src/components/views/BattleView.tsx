import React, { useState, useEffect, useRef } from 'react';
import { useGameStore } from '../../store/gameStore';
import { playCue } from '../../lib/soundCues';
import { MochiiInstance } from '../../lib/types';
import { createMochii, evolveInstance } from '../../lib/engine';
import {
  planExpAward,
  commitRecipientExp,
  commitNextLevel,
  expProgressInLevel,
  type PayoffPlan,
} from '../../lib/battlePayoff';
import { useBattlePayoffSequence, PayoffStatWindow } from '../game/BattlePayoffSequence';
import { SPECIES_DB } from '../../lib/species';
import {
  buildMidFightPrompt,
  getSafeEvolutionRule,
  safeEvolutionReady,
  type MidFightEvolutionPrompt,
} from '../../lib/evolution-hook';
import { MOVES_DB } from '../../lib/moves';
import { getMoveAnimationProfile } from '../../lib/moveAnimation';
import { TYPES } from '../../lib/constants';
import {
  resolveTurn,
  type Action,
  type BattleEvent,
  type StageMap,
  type TurnResult,
} from '../../lib/battleResolver';
import {
  LEGACY_TYPE_CHART,
  buildLegacyMoveTable,
  carriedFromInstance,
  makeResolverBattler,
  type CarriedBattlerState,
} from '../../lib/battleWiring';
import { creatureDisplayName } from '../../lib/spriteSheets';
import { playCry } from '../../lib/cries';
import { playVictoryJingle, applyMusic } from '../../lib/musicPlacement';
import { fuseStats, fusionName } from '../../lib/monster-tamer-systems';
import CreaturePortrait from '../game/CreaturePortrait';
import HumanPortrait from '../game/HumanPortrait';
import { UiPanel } from '../game/UiArt';
import { UI_ART } from '../../lib/uiArt';
import { playerSlot, cellPos } from '../../lib/humanSheets';
import { resolveBattleScene } from '../../lib/battleBackground';
import { FULL_WORLD } from '../../world/FullWorldMaps';
import PixiBattleCanvas, { BattleAttack } from '../game/PixiBattleCanvas';
import {
  healthbarStyle, battleHudPositions, moveButtonContainerClass, ppTypeLine,
  messageWindowStyle, damageNumberStyle, menuPanelColor,
  type HealthbarStyle, type BattleHudLayout, type MoveButtonLayout,
  type PpTypeDisplay, type MessageWindowStyle, type DamageNumberStyle,
} from '../../lib/hudCustom';
import { isConfirmKey, shoulderKey } from '../../lib/buttonMode';
import { useMenuSkin, menuSkinVars, menuSkinPanelShadow } from '../../lib/menuSkins';
import { useMenuLayout } from '../../lib/menuLayoutLive';

type BattleState = 'START' | 'PLAYER_TURN' | 'ANIMATING' | 'ENEMY_TURN' | 'CAUGHT' | 'VICTORY' | 'DEFEAT' | 'FLED' | 'SWITCH_CHOICE' | 'EVOLUTION' | 'PAYOFF';

/**
 * Battle, mod layer: the turn-based logic from the previous BattleView is
 * kept (same damage, catch, EXP, wallet math), the presentation is now a
 * PixiJS arena canvas with the Arena-spec timeline (cue -> windup ->
 * lunge/projectile with both creatures on screen at impact -> HP drain
 * at the triggered frame -> return). HP bars and names are React, above
 * the canvas, and never move with the camera/shake. No Pokemon sprites
 * are fetched here anymore: creatures render from Mochiichao sheets or
 * the original silhouette fallback.
 */
export default function BattleView({ enemyId, onLeave }: { enemyId: string | null, onLeave: () => void }) {
  // Battle background context: the map the battle started on + the
  // tile under the player, resolved through lib/battleBackground
  // (HGSS: map header battleBg refined by standing tile). BattleView
  // has no clock reader, so phase stays the resolver's honest 'day'
  // default until worldClock.ts lands; the WorldEngine battle surface
  // passes its live phase through the same resolver.
  const currentMap = useGameStore(s => s.currentMap);
  const playerPos = useGameStore(s => s.playerPos);
  const battleBgScene = React.useMemo(() => {
    const mapRec = (FULL_WORLD as Record<string, any>)[currentMap];
    const tile = mapRec?.tiles?.[playerPos.y]?.[playerPos.x];
    return resolveBattleScene({
      mapId: currentMap,
      standingTile: typeof tile === 'number' ? tile : null,
      interior: mapRec?.interior ?? null,
    });
  }, [currentMap, playerPos]);
  const party = useGameStore(s => s.party);
  const addMochii = useGameStore(s => s.addMochii);
  const gainWallet = useGameStore(s => s.gainWallet);
  const inventory = useGameStore(s => s.inventory);
  const useItemState = useGameStore(s => s.useItem);
  const updatePartyMember = useGameStore(s => s.updatePartyMember);
  const updateDex = useGameStore(s => s.updateDex);

  const [activeIdx, setActiveIdx] = useState(0);
  const playerActive = party[activeIdx];
  const [enemy, setEnemy] = useState<MochiiInstance | null>(null);
  const [bState, setBState] = useState<BattleState>('START');
  const [log, setLog] = useState<string[]>([]);
  const [attack, setAttack] = useState<BattleAttack | null>(null);
  // Mid-fight evolution prompt (evolution-hook.ts): set when a level-up
  // meets a safe-chain rule; the victory tail waits behind it until the
  // player confirms or cancels. Null the rest of the time.
  const [evolutionPrompt, setEvolutionPrompt] = useState<MidFightEvolutionPrompt | null>(null);
  // Evolution prompt cursor (0 = confirm, 1 = cancel): the prompt
  // was button-only, so a keyboard-only player was stuck behind
  // it. Arrows/WASD step, Enter/Z confirm, Escape/X cancels when
  // the prompt allows it (same shape as the world battle prompt).
  const [evoCursor, setEvoCursor] = useState(0);
  const evoOpenedAtRef = useRef(0);
  // Selected move (hover/focus, not a turn action): its PP + TYPE stay
  // visible in a dedicated line, as in the decomp move-menu windows.
  const [selectedMove, setSelectedMove] = useState(0);
  // Data Fusion (monster-tamer spec step 1): temporary, one battle only.
  // This state lives in this component, so leaving the battle ends the
  // fusion; Data Revert (the Split button) ends it mid-battle. The two
  // creatures themselves are never merged in the store — only the
  // attacker used for this battle's damage math is the fused form.
  const [fusedPartnerIdx, setFusedPartnerIdx] = useState<number | null>(null);
  const fusionPartner = fusedPartnerIdx !== null ? party[fusedPartnerIdx] : undefined;
  const fusedAttacker = playerActive && fusionPartner
    ? { ...playerActive, nickname: fusionName(playerActive.nickname, fusionPartner.nickname), stats: fuseStats(playerActive.stats, fusionPartner.stats) }
    : null;
  const playerGender = useGameStore(s => s.playerGender);
  // Settings wiring: BATTLE SCENE (ON/OFF) and BATTLE STYLE (SHIFT/SET).
  const battleScene = useGameStore(s => s.settings.battleScene);
  const battleStyle = useGameStore(s => s.settings.battleStyle);
  // Batch A — HUD / border settings (Settings > Menu Creator > UI Creator).
  const settings = useGameStore(s => s.settings);
  const hbStyle = healthbarStyle(settings.hudHealthbar as HealthbarStyle);
  const hudPos = battleHudPositions(settings.hudBattleLayout as BattleHudLayout);
  const battleAccent = menuPanelColor('BATTLE', settings);
  // Y2K skin wiring (skins PR #151 battle presets via menuSkins.ts):
  // null = default look, untouched. When set, healthboxes + command
  // strip + switch panel restyle via menuSkins.css, the selected move
  // wears .skin-selected instead of the yellow ring, and the skin
  // frame colour wins over the BATTLE panel colour. HP thresholds,
  // move type colours, battle math and the Pixi canvas are untouched;
  // the message panel keeps its dialogue-box.svg art when set (see
  // menuSkins.css note), so the strip + healthboxes carry the skin.
  const skin = useMenuSkin('battle');
  // Menu-layout live wiring: the move-button container follows the
  // chosen catalogue arrangement. gen1/gen2 corner-panel-2x2 anchors
  // the panel to the right; gen4/gen5 bottom-screen-touch-2x2 uses
  // taller touch buttons; grid-2x2 keeps the current grid. The HUD
  // move-layout setting (GRID_2X2/LIST/ROW_4) still decides the
  // button arrangement inside the container — this layer only adds
  // the catalogue panel form. Moves, catch, flee and fusion actions
  // are unchanged.
  const battleMenuLayout = useMenuLayout('battle');
  const [lastDamage, setLastDamage] = useState<{ amount: number; target: 'enemy' | 'player'; nonce: number } | null>(null);
  useEffect(() => {
    if (!lastDamage) return;
    const t = setTimeout(() => setLastDamage(null), 1400);
    return () => clearTimeout(t);
  }, [lastDamage]);
  // Sound (2026-10-29): this view mounts once per battle session —
  // the encounter sting (the "!" voice) fires on mount. Win /
  // level-up jingles are NOT here: they belong to the battle-
  // payoff lane's post-battle sequence.
  useEffect(() => { playCue('encounter.sting'); }, []);
  // Sound-full-coverage: this view unmounts the world engine, so it
  // carries its own music placement — a wild battle interrupts the
  // field track here (previously nothing switched the music and the
  // field track, or silence, ran under the whole battle). Leaving
  // remounts WorldEngine, whose placement effect restores the field.
  useEffect(() => { applyMusic({ screen: 'battle', mapId: '', battleKind: 'wild' }); }, []);
  // BUTTON MODE (buttonMode.ts): battle had no keyboard handler
  // before this batch — this is its first, PLAYER_TURN only.
  const buttonMode = useGameStore(s => s.settings.buttonMode);
  const [switchOptions, setSwitchOptions] = useState<Array<{ idx: number; m: MochiiInstance }> | null>(null);
  const [switchCursor, setSwitchCursor] = useState(0);
  const pendingRef = useRef<{ damage: number; text: string; attacker: 'player' | 'enemy'; moveId: string; damageFraction: number; isCrit: boolean; typeMultiplier: number } | null>(null);
  const logRef = useRef<HTMLDivElement>(null);
  // Resolver wiring (PR #107 -> live BattleView): one resolveTurn call per
  // turn, played back event by event through the existing Pixi pipeline.
  // Per-battle carried state (stages/status/charging) lives in this ref
  // only — it is never written back to the store, so a battle's stages
  // reset when the battle ends. PP is likewise resolver-internal only.
  const battleCarriedRef = useRef<{ player: CarriedBattlerState; foe: CarriedBattlerState } | null>(null);
  const battleHpRef = useRef<{ player: number; foe: number }>({ player: 0, foe: 0 });
  interface QueuedTurn {
    events: BattleEvent[];
    idx: number;
    finalPlayerHp: number;
    finalFoeHp: number;
    finalPlayerStages: StageMap;
    finalFoeStages: StageMap;
    finalPlayerStatus: string | null;
    finalFoeStatus: string | null;
    finalPlayerVolatile: { chargingMoveId?: string | null };
    finalFoeVolatile: { chargingMoveId?: string | null };
    foeSpeciesId: string;
    foeLevel: number;
  }
  const queueRef = useRef<QueuedTurn | null>(null);
  const queueTimerRef = useRef<number | null>(null);
  useEffect(() => () => {
    if (queueTimerRef.current !== null) window.clearTimeout(queueTimerRef.current);
  }, []);

  const pushLog = (msg: string) => setLog(prev => [...prev.slice(-15), msg]);

  useEffect(() => {
    if (logRef.current) logRef.current.scrollTop = logRef.current.scrollHeight;
  }, [log]);

  useEffect(() => {
    if (!enemyId) { onLeave(); return; }
    const firstAlive = party.findIndex(p => p.hp > 0);
    if (firstAlive === -1) { onLeave(); return; }
    setActiveIdx(firstAlive);
    const level = Math.max(1, party[0].level + Math.floor(Math.random() * 3) - 1);
    const newEnemy = createMochii(enemyId, level);
    if (newEnemy) {
      setEnemy(newEnemy);
      // Resolver per-battle state starts from the instances as created
      // (stages 0, status null) and is carried in a ref for this battle.
      battleCarriedRef.current = {
        player: carriedFromInstance(party[firstAlive]),
        foe: carriedFromInstance(newEnemy),
      };
      battleHpRef.current = { player: party[firstAlive].hp, foe: newEnemy.hp };
      updateDex(enemyId, 'seen');
      pushLog(`A wild ${newEnemy.nickname} appeared!`);
      // Soundtrack lane: battle entry cries, both sides.
      void playCry(enemyId);
      void playCry(party[firstAlive].speciesId);
      // BATTLE SCENE OFF skips the intro delay; ON keeps 1000ms.
      setTimeout(() => setBState('PLAYER_TURN'), battleScene === 'OFF' ? 0 : 1000);
    } else {
      onLeave();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleRun = () => {
    playCue('battle.flee');
    pushLog('You fled the battle!');
    setBState('ANIMATING');
    setTimeout(onLeave, 1500);
  };

  const handleCatch = () => {
    if (!enemy) return;
    if (inventory['luigi_cube'] > 0) {
      useItemState('luigi_cube');
      // Sound (2026-10-29): throw, then the shake inside the
      // resolution window, then the lock click + success jingle —
      // or the break-free buzz. The window is the game's own
      // 1500 ms ANIMATING beat; with the scene OFF it collapses
      // and the cues simply land together.
      playCue('capture.throw');
      pushLog('You threw a Luigi Cube!');
      setBState('ANIMATING');
      const sceneOff = battleScene === 'OFF';
      if (!sceneOff) setTimeout(() => playCue('capture.shake'), 500);
      setTimeout(() => {
        const catchRate = SPECIES_DB[enemy.speciesId].catchRate;
        const hpFactor = (3 * enemy.maxHp - 2 * enemy.hp) / (3 * enemy.maxHp);
        const chance = (catchRate * hpFactor) / 255;
        // PERFECT CATCH cheat (same flag the WorldEngine catch site
        // reads; recorded in cheatLog when toggled): every throw
        // catches while on.
        if (useGameStore.getState().guaranteedCatch || Math.random() < chance + 0.3) {
          playCue('capture.click');
          setTimeout(() => playCue('capture.success'), 150);
          pushLog(`Gotcha! ${enemy.nickname} was caught!`);
          addMochii(enemy);
          setBState('CAUGHT');
          setTimeout(onLeave, 2000);
        } else {
          playCue('capture.fail');
          pushLog('Oh no! The Mochiichao broke free!');
          setBState('ENEMY_TURN');
        }
      }, sceneOff ? 0 : 1500);
    } else {
      playCue('ui.error');
      pushLog('You have no Luigi Cubes!');
    }
  };

  // NOTE: the old inline executeDamage is gone. Damage now comes from
  // battleResolver.calculateDamage via resolveTurn (see battleWiring.ts
  // for the verification note: identical base formula, legacy chart).
  // Reset the player side's per-battle carried state when a new creature
  // is sent in (SHIFT choice or SET auto-next): the incoming creature
  // starts from its own stages/status, never the fainted one's.
  const resetPlayerCarried = (idx: number) => {
    const m = useGameStore.getState().party[idx];
    if (!m) return;
    if (battleCarriedRef.current) battleCarriedRef.current.player = carriedFromInstance(m);
    battleHpRef.current.player = m.hp;
  };

  // Victory tail (shared by the plain win and the evolution prompt):
  // the VICTORY state and the 3s auto-leave. The 50-credit reward is
  // no longer granted here — it is the payoff sequence's money beat
  // (below), so the player SEES it land. The evolution prompt resolves
  // through this, so a level-up win never leaves before the player
  // answers the prompt.
  const finishVictory = () => {
    // Sound composition (2026-10-29): the win jingle
    // (MUS_VICTORY_WILD's slot — BattleView hosts wild battles
    // only; trainer wins resolve in WorldEngine). The 50-credit
    // reward is NOT re-granted here: the payoff sequence's
    // money beat owns it in this lineage.
    playVictoryJingle('wild');
    setBState('VICTORY');
    setTimeout(onLeave, 3000);
  };

  // Post-battle payoff (lib/battlePayoff.ts + BattlePayoffSequence):
  // when the foe faints, the battle pauses on the payoff ritual —
  // EXP text, gauge sweep, per-level fanfare + stat window, money
  // line — player-paced, exactly the beats the source games play
  // (pokeheartgold Task_GetExp). Commits land at the source's own
  // moments via these handlers; the sequence component owns pacing.
  const [payoff, setPayoff] = useState<PayoffPlan | null>(null);
  const payoffAfterRef = useRef<(() => void) | null>(null);
  const payoffCommitExp = (idx: number, amount: number) => {
    const cur = useGameStore.getState().party[idx];
    if (!cur) return;
    const next = { ...cur, stats: { ...cur.stats } };
    commitRecipientExp(next, amount);
    updatePartyMember(idx, next);
    const rec = payoff?.recipients.find(r => r.partyIndex === idx);
    if (rec) pushLog(`${next.nickname} gained ${rec.expAwarded} Exp. Points!`);
  };
  const payoffCommitLevel = (idx: number) => {
    const cur = useGameStore.getState().party[idx];
    if (!cur) return;
    const next = { ...cur, stats: { ...cur.stats } };
    const step = commitNextLevel(next);
    if (step) {
      updatePartyMember(idx, next);
      pushLog(`${next.nickname} grew to Lv. ${step.toLevel}!`);
    }
  };
  const handlePayoffDone = () => {
    setPayoff(null);
    const fn = payoffAfterRef.current;
    payoffAfterRef.current = null;
    if (fn) fn();
    else finishVictory();
  };

  // Payoff presentation (PRESENTATION-SPEC.md — a port, not a
  // design): the beat machine runs as a hook and this host renders
  // its display state inside its own battle scene — the text in the
  // standing message window below, the gauge sweep in the player
  // databox's own EXP gauge, and the summary window over the arena.
  // No covering layer, no second databox, no payoff screen.
  const payoffDisplay = useBattlePayoffSequence(payoff, {
    moneyText: 'You found 50 Credits.',
    instant: battleScene === 'OFF',
    onCommitExp: payoffCommitExp,
    onCommitLevel: payoffCommitLevel,
    onCommitMoney: () => { gainWallet(50); pushLog('You found 50 Credits.'); },
    onDone: handlePayoffDone,
  });

  // After the payoff: the mid-fight evolution check (evolution-hook.ts,
  // SAFE chains only) runs on the levels the payoff actually granted,
  // then the victory tail. A level-up that meets a safe-chain rule
  // pauses behind the cancellable prompt, as before; confirm evolves
  // the active member in place, cancel keeps the old species.
  const afterPayoff = (plan: PayoffPlan) => {
    const active = useGameStore.getState().party[activeIdx];
    const rec = plan.recipients.find(r => r.partyIndex === activeIdx);
    if (active && rec && rec.levelUps.length > 0) {
      const newLevel = rec.endLevel;
      const rule = getSafeEvolutionRule(active.speciesId);
      if (rule && safeEvolutionReady(active.speciesId, newLevel)) {
        const target = SPECIES_DB[rule.targetId];
        const fromName = active.nickname;
        const prompt = buildMidFightPrompt(
          { kind: 'levelUpInBattle', speciesId: active.speciesId, newLevel, rule },
          fromName,
          target ? target.name : rule.targetId,
          () => {
            if (evolveInstance(active, rule.targetId)) {
              updatePartyMember(activeIdx, active);
              playCue('ritual.evolve');
              pushLog(`${fromName} evolved into ${active.nickname}!`);
            }
            setEvolutionPrompt(null);
            finishVictory();
          },
          () => {
            pushLog(`${active.nickname} stopped evolving.`);
            setEvolutionPrompt(null);
            finishVictory();
          },
        );
        setEvolutionPrompt(prompt);
        setBState('EVOLUTION');
        return;
      }
    }
    finishVictory();
  };

  // End of a resolver turn: sync HP + carried state, then exactly one of
  // victory / switch-or-defeat / next player turn. Foe faint wins over
  // player faint (the resolver's outcome priority): if the foe fainted,
  // the battle is won even if the active member also fainted (e.g. a
  // recoil suicide) — in that edge case EXP is skipped (no living
  // active recipient) while the unchanged victory reward is kept.
  const finishTurnQueue = () => {
    const q = queueRef.current;
    if (!q) return;
    queueRef.current = null;
    battleCarriedRef.current = {
      player: { stages: q.finalPlayerStages, status: q.finalPlayerStatus, volatile: q.finalPlayerVolatile },
      foe: { stages: q.finalFoeStages, status: q.finalFoeStatus, volatile: q.finalFoeVolatile },
    };
    battleHpRef.current = { player: q.finalPlayerHp, foe: q.finalFoeHp };
    // Final HP sync: damage events already drained HP at impact, but
    // end-of-turn burn/poison ticks (events without a damage field)
    // only land here, so bars and store end exactly on resolver HPs.
    setEnemy(prev => prev ? { ...prev, hp: q.finalFoeHp } : null);
    const partyBefore = useGameStore.getState().party;
    const cur = partyBefore[activeIdx];
    if (cur) updatePartyMember(activeIdx, { ...cur, hp: q.finalPlayerHp });
    if (q.finalFoeHp <= 0) {
      // Payoff (lib/battlePayoff.ts): the foe's EXP pool is planned
      // against the live party — the active member is the participant
      // of record (this host runs single-active battles; no held
      // items exist, so no share split). The planner itself skips a
      // fainted recipient (the recoil edge: foe faints, active also
      // fainted — EXP is skipped, the victory reward is kept and is
      // now SEEN as the sequence's money beat). The sequence plays
      // player-paced; the evolution check + victory tail run after
      // it via afterPayoff. BATTLE SCENE OFF plays it instantly.
      const partyNow = useGameStore.getState().party;
      const plan = planExpAward(
        partyNow,
        { speciesId: q.foeSpeciesId, level: q.foeLevel },
        { participants: [activeIdx], activeIndex: activeIdx, trainerBattle: false, endsBattle: true, expMultiplier: useGameStore.getState().expMultiplier },
      );
      payoffAfterRef.current = () => afterPayoff(plan);
      setPayoff(plan);
      setBState('PAYOFF');
      return;
    }
    if (q.finalPlayerHp <= 0) {
      playCue('battle.faint');
      // BATTLE STYLE: SHIFT offers a switch choice; SET sends the
      // next alive creature automatically (pre-existing behaviour).
      const partyAfter = useGameStore.getState().party;
      const aliveOpts = partyAfter
        .map((p, idx) => ({ idx, m: idx === activeIdx ? { ...p, hp: q.finalPlayerHp } : p }))
        .filter(o => o.m.hp > 0);
      if (battleStyle === 'SHIFT' && aliveOpts.length > 0) {
        pushLog('Choose your next Mochiichao!');
        setSwitchCursor(0);
        setSwitchOptions(aliveOpts);
        setBState('SWITCH_CHOICE');
        return;
      }
      if (aliveOpts.length > 0) {
        pushLog(`Go! ${aliveOpts[0].m.nickname}!`);
        resetPlayerCarried(aliveOpts[0].idx);
        setActiveIdx(aliveOpts[0].idx);
        setBState('PLAYER_TURN');
        return;
      }
      pushLog('You have no more Mochiichao. You blacked out!');
      setBState('DEFEAT');
      setTimeout(onLeave, 3000);
      return;
    }
    setBState('PLAYER_TURN');
  };

  // Play the next queued resolver event. Damage events (including 0 for
  // a no-effect hit) and misses animate through the Pixi pipeline and
  // advance again from onAttackDone; every other event (flinch text,
  // status/stat application, faint text, charge text, end-of-turn
  // ticks) is log-only and advances after a readable pause.
  const advanceTurnQueue = () => {
    const q = queueRef.current;
    if (!q) return;
    if (q.idx >= q.events.length) { finishTurnQueue(); return; }
    const ev = q.events[q.idx];
    q.idx += 1;
    pushLog(ev.text);
    const isAnim = ev.damage !== undefined || ev.missed === true;
    if (isAnim && ev.actor && ev.moveId) {
      const mv = MOVES_DB[ev.moveId];
      const attacker = ev.actor === 'player' ? 'player' : 'enemy';
      const targetMax = ev.actor === 'player' ? (enemy?.maxHp ?? 1) : (playerActive?.maxHp ?? 1);
      const dmg = ev.damage ?? 0;
      pendingRef.current = { damage: dmg, text: ev.text, attacker, moveId: ev.moveId, damageFraction: dmg / targetMax, isCrit: !!ev.isCrit, typeMultiplier: ev.typeMultiplier ?? 1 };
      setBState('ANIMATING');
      setAttack({ nonce: Date.now(), attacker, category: mv?.cat || 'Physical', color: mv ? TYPES[mv.type]?.color || '#ffffff' : '#ffffff', damageFraction: dmg / targetMax, isCrit: !!ev.isCrit, moveId: ev.moveId, animProfile: getMoveAnimationProfile(ev.moveId) });
      return;
    }
    queueTimerRef.current = window.setTimeout(advanceTurnQueue, 650);
  };

  // Called by the Pixi canvas at the impact frame: HP drains here, not before.
  // HP is tracked in battleHpRef (authoritative mid-turn) so an impact
  // never double-subtracts from a stale closure value.
  const onAttackImpact = () => {
    const p = pendingRef.current;
    if (!p) return;
    pendingRef.current = null;
    // Sound-full-coverage: the hit sound lands AT the impact frame,
    // in the effectiveness voice the source uses (pokeemerald
    // battle_script_commands.c: SE_EFFECTIVE / SE_SUPER_EFFECTIVE /
    // SE_NOT_EFFECTIVE on every damaging hit). A 0-damage no-effect
    // hit stays silent, the way the source plays no hit voice for it.
    if (p.damage > 0) {
      if (p.typeMultiplier > 1) playCue('battle.hitSuper');
      else if (p.typeMultiplier < 1) playCue('battle.hitWeak');
      else playCue('battle.hit');
    }
    if (p.attacker === 'player') {
      const newEnemyHp = Math.max(0, battleHpRef.current.foe - p.damage);
      battleHpRef.current.foe = newEnemyHp;
      setEnemy(prev => prev ? { ...prev, hp: newEnemyHp } : null);
      if (p.damage > 0) setLastDamage({ amount: p.damage, target: 'enemy', nonce: Date.now() });
    } else {
      const newPlayerHp = Math.max(0, battleHpRef.current.player - p.damage);
      battleHpRef.current.player = newPlayerHp;
      const cur = useGameStore.getState().party[activeIdx];
      if (cur) updatePartyMember(activeIdx, { ...cur, hp: newPlayerHp });
      if (p.damage > 0) setLastDamage({ amount: p.damage, target: 'player', nonce: Date.now() });
    }
  };

  // An attack animation finished: play the next queued resolver event.
  const onAttackDone = () => {
    advanceTurnQueue();
  };

  // Start ONE resolver turn. The player action is the chosen move, or a
  // pass for the catch break-free follow-up (ENEMY_TURN); the foe action
  // is BattleView's existing random enemy move pick — the resolver
  // accepts actions as input and does not choose them (AI is owed
  // separately). Turn order, target, accuracy, damage, secondaries and
  // the win check all come from resolveTurn now, in resolver order
  // (priority, then effective Speed) — not player-then-enemy.
  const startResolverTurn = (playerMoveId: string | null) => {
    if (!enemy || !playerActive) return;
    const carried = battleCarriedRef.current ?? {
      player: carriedFromInstance(playerActive),
      foe: carriedFromInstance(enemy),
    };
    // Fused attacker: same species/types as the active creature (for
    // STAB), fused stats + fused name only — as before.
    const attackerInst = fusedAttacker || playerActive;
    const playerBattler = makeResolverBattler('player', attackerInst, SPECIES_DB[playerActive.speciesId].types, carried.player);
    const foeBattler = makeResolverBattler('foe', enemy, SPECIES_DB[enemy.speciesId].types, carried.foe);
    const actions: Action[] = [];
    if (playerMoveId) actions.push({ kind: 'move', side: 'player', moveId: playerMoveId });
    else actions.push({ kind: 'pass', side: 'player' });
    const enemyMoveId = enemy.moves[Math.floor(Math.random() * enemy.moves.length)];
    if (enemyMoveId) actions.push({ kind: 'move', side: 'foe', moveId: enemyMoveId });
    else actions.push({ kind: 'pass', side: 'foe' });
    const result: TurnResult = resolveTurn(
      { player: playerBattler, foe: foeBattler },
      actions,
      buildLegacyMoveTable(),
      LEGACY_TYPE_CHART,
    );
    queueRef.current = {
      events: result.events,
      idx: 0,
      finalPlayerHp: result.battlers.player.hp,
      finalFoeHp: result.battlers.foe.hp,
      finalPlayerStages: result.battlers.player.stages,
      finalFoeStages: result.battlers.foe.stages,
      finalPlayerStatus: result.battlers.player.status,
      finalFoeStatus: result.battlers.foe.status,
      finalPlayerVolatile: { chargingMoveId: result.battlers.player.volatile?.chargingMoveId ?? null },
      finalFoeVolatile: { chargingMoveId: result.battlers.foe.volatile?.chargingMoveId ?? null },
      foeSpeciesId: enemy.speciesId,
      foeLevel: enemy.level,
    };
    // BATTLE SCENE OFF: apply the same resolver result directly, no
    // Pixi animation — all event texts logged, final HPs synced by the
    // shared finish path. The floating damage number keeps the last
    // damage event, as the old OFF path showed one number per attack.
    if (battleScene === 'OFF') {
      for (const ev of result.events) pushLog(ev.text);
      const lastDmg = [...result.events].reverse().find(ev => ev.damage !== undefined && ev.damage > 0);
      if (lastDmg && lastDmg.target) {
        setLastDamage({ amount: lastDmg.damage ?? 0, target: lastDmg.target === 'foe' ? 'enemy' : 'player', nonce: Date.now() });
      }
      finishTurnQueue();
      return;
    }
    setBState('ANIMATING');
    advanceTurnQueue();
  };

  const handlePlayerMove = (moveId: string) => {
    if (!enemy || bState !== 'PLAYER_TURN' || !playerActive) return;
    startResolverTurn(moveId);
  };

  // ENEMY_TURN now only arrives from a failed catch (Luigi Cube break
  // free): the follow-up is a resolver turn in which the player passes
  // and the foe attacks, so it goes through the same order/resolve/win
  // path as a normal turn instead of the old inline enemy phase.
  // Battle keyboard (BUTTON MODE, buttonMode.ts): only on the
  // player's turn, and never while a switch choice is open (the
  // switch buttons are click-only; firing a move under them would
  // act on a fainted creature). LR: Q/E move the selected move
  // (the hover/focus index the move buttons already use). A:
  // Enter / Space, plus 'l' when L_EQUALS_A, fires the selected
  // move — the same handlePlayerMove the buttons call. The cursor
  // grid also covers the Luigi Cube and Flee buttons sitting in
  // the same grid (positions shown / shown+1, the Pokemon battle
  // menu shape: fight choices and run in one cursor), so catch
  // and flee are no longer mouse-only. NEED: end-state keys
  // (those screens leave on timers today, unchanged).
  useEffect(() => {
    if (bState !== 'PLAYER_TURN' || switchOptions) return;
    const handler = (e: KeyboardEvent) => {
      const moveCount = playerActive?.moves?.length ?? 0;
      if (moveCount === 0) return;
      // Arrows/WASD move the move cursor (same keyboard-cursor
      // series as Dex #486 / Team #487 / Bag #488 / Shop #489 /
      // PC #490): the move grid is 2x2, so Left/Right (A/D) step
      // by one and Up/Down (W/S) step by one row, wrapping within
      // the shown moves. Q/E shoulders and Enter/Space confirm
      // below are unchanged; hover/focus selection is unchanged.
      const shown = Math.min(moveCount, 4);
      // Data Fusion / Split sits below the grid; it joins the cursor
      // as the last position when a partner (or an active fusion)
      // exists, so it is not mouse-only.
      const fusionPartnerIdx = party.findIndex((pp, i) => i !== activeIdx && pp.hp > 0);
      const hasFusionAction = fusedPartnerIdx !== null || fusionPartnerIdx !== -1;
      const total = shown + 2 + (hasFusionAction ? 1 : 0); // moves + Luigi Cube + Flee (+ Fuse/Split)
      const t = e.target as HTMLElement | null;
      if (!(t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable))) {
        let step: number | null = null;
        if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') step = 1;
        else if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') step = -1;
        else if (e.key === 'ArrowDown' || e.key === 's' || e.key === 'S') step = 2;
        else if (e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W') step = -2;
        if (step !== null) {
          e.preventDefault();
          playCue('ui.cursor');
          setSelectedMove(sv => ((Math.min(sv, total - 1) + step) % total + total) % total);
          return;
        }
      }
      const shoulder = shoulderKey(e, buttonMode);
      if (shoulder === 'L') { e.preventDefault(); playCue('ui.cursor'); setSelectedMove(s => (s - 1 + total) % total); return; }
      if (shoulder === 'R') { e.preventDefault(); playCue('ui.cursor'); setSelectedMove(s => (s + 1) % total); return; }
      if (isConfirmKey(e, buttonMode)) {
        e.preventDefault();
        if (e.repeat) return;
        if (selectedMove === shown) { handleCatch(); return; }
        if (selectedMove === shown + 1) { handleRun(); return; }
        if (hasFusionAction && selectedMove === shown + 2) {
          if (fusedPartnerIdx !== null && playerActive) {
            pushLog(`Data Revert split ${playerActive.nickname} and ${party[fusedPartnerIdx].nickname} back!`);
            setFusedPartnerIdx(null);
          } else if (fusionPartnerIdx !== -1 && playerActive) {
            setFusedPartnerIdx(fusionPartnerIdx);
            pushLog(`${playerActive.nickname} fused with ${party[fusionPartnerIdx].nickname}! Data Fusion — one battle only.`);
          }
          return;
        }
        const moveId = playerActive?.moves?.[selectedMove];
        if (moveId) { playCue('ui.confirm'); handlePlayerMove(moveId); }
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, [bState, switchOptions, buttonMode, selectedMove, playerActive, handleCatch, handleRun, party, activeIdx, fusedPartnerIdx]);

  // Switch-choice keyboard (the NEED noted above, same cursor
  // series as Dex #486 / Team #487 / Bag #488 / Shop #489 /
  // PC #490 / move grid #491): when SHIFT style offers the
  // replacement list it was click-only, so a keyboard player
  // whose creature fainted was stuck. Arrows/WASD cycle the
  // cursor with wrap; confirm (Enter/Space, L in L_EQUALS_A)
  // sends the highlighted creature through the exact click
  // action. No cancel: Pokemon's forced switch has no B exit
  // either, and none is invented here.
  useEffect(() => {
    if (!switchOptions || switchOptions.length === 0) return;
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const fwd = e.key === 'ArrowRight' || e.key === 'ArrowDown' || e.key === 'd' || e.key === 'D' || e.key === 's' || e.key === 'S';
      const back = e.key === 'ArrowLeft' || e.key === 'ArrowUp' || e.key === 'a' || e.key === 'A' || e.key === 'w' || e.key === 'W';
      if (fwd || back) {
        e.preventDefault();
        playCue('ui.cursor');
        setSwitchCursor(c => ((Math.min(c, switchOptions.length - 1) + (fwd ? 1 : -1)) % switchOptions.length + switchOptions.length) % switchOptions.length);
        return;
      }
      if (isConfirmKey(e, buttonMode)) {
        e.preventDefault();
        if (e.repeat) return;
        const o = switchOptions[Math.min(switchCursor, switchOptions.length - 1)];
        if (!o) return;
        pushLog(`Go! ${o.m.nickname}!`); playCue('battle.switch'); void playCry(o.m.speciesId); resetPlayerCarried(o.idx); setActiveIdx(o.idx); setSwitchOptions(null); setBState('PLAYER_TURN');
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [switchOptions, switchCursor, buttonMode]);

  // Evolution prompt keyboard (see evoCursor above): cursor
  // resets to confirm with a 600ms opening guard when the prompt
  // first shows, so a held confirm cannot answer it unseen.
  useEffect(() => {
    if (!evolutionPrompt || bState !== 'EVOLUTION') return;
    setEvoCursor(0);
    evoOpenedAtRef.current = Date.now();
  }, [evolutionPrompt, bState]);
  useEffect(() => {
    if (!evolutionPrompt || bState !== 'EVOLUTION') return;
    const options: Array<() => void> = [evolutionPrompt.onConfirm, ...(evolutionPrompt.canCancel ? [evolutionPrompt.onCancel] : [])];
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      if (Date.now() - evoOpenedAtRef.current < 600) return;
      if (e.key === 'Escape' || e.key === 'x' || e.key === 'X') {
        e.preventDefault();
        if (!e.repeat && evolutionPrompt.canCancel) { playCue('ui.cancel'); evolutionPrompt.onCancel(); }
        return;
      }
      const fwd = e.key === 'ArrowRight' || e.key === 'ArrowDown' || e.key === 'd' || e.key === 'D' || e.key === 's' || e.key === 'S';
      const back = e.key === 'ArrowLeft' || e.key === 'ArrowUp' || e.key === 'a' || e.key === 'A' || e.key === 'w' || e.key === 'W';
      if (fwd || back) {
        e.preventDefault();
        if (e.repeat) return;
        playCue('ui.cursor');
        setEvoCursor(c => ((Math.min(c, options.length - 1) + (fwd ? 1 : -1)) % options.length + options.length) % options.length);
        return;
      }
      if (isConfirmKey(e, buttonMode) || e.key === 'z' || e.key === 'Z') {
        e.preventDefault();
        if (e.repeat) return;
        options[Math.min(evoCursor, options.length - 1)]?.();
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [evolutionPrompt, bState, evoCursor, buttonMode]);

  useEffect(() => {
    if (bState === 'ENEMY_TURN' && enemy && playerActive) {
      const t = setTimeout(() => {
        startResolverTurn(null);
      }, battleScene === 'OFF' ? 0 : 1000);
      return () => clearTimeout(t);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [bState]);

  if (!playerActive || !enemy) return null;

  const playerPct = Math.max(0, (playerActive.hp / playerActive.maxHp) * 100);
  const enemyPct = Math.max(0, (enemy.hp / enemy.maxHp) * 100);
  // The player databox carries an EXP gauge under the HP bar, as the
  // Gen 5 databox does — progress inside the current level, from the
  // engine's own curve (lib/battlePayoff.expProgressInLevel). During
  // the payoff, the gauge is driven by the sequence's animated
  // fraction instead (source: the databox animates between the
  // pre-award and post-award progress values — the EXP total itself
  // commits when the message prints, so the stored value has already
  // arrived at the end state).
  const playerExpFrac =
    bState === 'PAYOFF' && payoffDisplay.recipient?.partyIndex === activeIdx
      ? payoffDisplay.expFrac
      : expProgressInLevel(
          playerActive.experience,
          playerActive.level,
          SPECIES_DB[playerActive.speciesId]?.growthRate ?? 'Medium Fast',
        ).frac;
  const hpColor = (pct: number) => pct > 50 ? '#4caf50' : pct > 20 ? '#ff9800' : '#f44336';

  return (
    <div className="game-screen flex flex-col bg-[#0b1526] relative overflow-hidden" data-menu-skin={skin?.id} style={menuSkinVars(skin)}>
      {/* Pixi arena canvas */}
      <div className="relative flex-1 min-h-0">
        <PixiBattleCanvas
          playerSpeciesId={playerActive.speciesId}
          enemySpeciesId={enemy.speciesId}
          scene={battleBgScene}
          attack={attack}
          onImpact={onAttackImpact}
          onDone={onAttackDone}
        />
        {/* HP healthboxes: one box each (name + Lv + bar inside the box,
            bar offset inside the box below the name row), green >50% /
            yellow >20% / red <=20% — thresholds already matched the
            decomp rule, kept unchanged. React layer above canvas, never
            moves with shake. Placement: enemy top-left, player
            bottom-right. */}
        {/* Batch A: positions from hudBattleLayout, border accent from
            the BATTLE per-menu panel colour, bar geometry from
            hudHealthbar, opacity / shadow from the border rows. */}
        <div className={hudPos.enemy}>
          <div className="game-panel px-3 py-2" style={{ fontFamily: 'var(--battle-font, "Trebuchet MS", sans-serif)', borderColor: skin ? skin.panel.border : battleAccent, opacity: (settings.panelOpacity || 100) / 100, boxShadow: skin ? menuSkinPanelShadow(skin) : (settings.panelShadow ? '0 10px 30px rgba(0,0,0,0.65)' : undefined) }}>
            <div className="flex justify-between items-baseline">
              <span className="font-bold text-white uppercase text-sm truncate">{enemy.nickname}</span>
              <span className="text-xs text-slate-300">Lv.{enemy.level}</span>
            </div>
            {settings.hudHealthbar === 'NUMERIC' && (
              <div className="text-[11px] text-slate-300 text-right">{Math.ceil(enemy.hp)} / {enemy.maxHp} HP</div>
            )}
            <div className="bg-black/70 overflow-hidden mt-1 border border-white/20" style={{ height: hbStyle.height, borderRadius: hbStyle.radius }}>
              <div className="h-full transition-all duration-300" style={{ width: `${enemyPct}%`, backgroundColor: hpColor(enemyPct), backgroundImage: hbStyle.segmented ? 'repeating-linear-gradient(90deg, transparent 0 8px, rgba(0,0,0,0.35) 8px 10px)' : undefined }} />
            </div>
          </div>
        </div>
        <div className={hudPos.player}>
          <div className="game-panel px-3 py-2" style={{ fontFamily: 'var(--battle-font, "Trebuchet MS", sans-serif)', borderColor: skin ? skin.panel.border : battleAccent, opacity: (settings.panelOpacity || 100) / 100, boxShadow: skin ? menuSkinPanelShadow(skin) : (settings.panelShadow ? '0 10px 30px rgba(0,0,0,0.65)' : undefined) }}>
            <div className="flex justify-between items-baseline">
              <span className="font-bold text-white uppercase text-sm truncate">{playerActive.nickname}</span>
              <span className="text-xs text-slate-300">Lv.{playerActive.level}</span>
            </div>
            <div className="text-[11px] text-slate-300 text-right">{Math.ceil(playerActive.hp)} / {playerActive.maxHp} HP</div>
            <div className="bg-black/70 overflow-hidden mt-1 border border-white/20" style={{ height: hbStyle.height, borderRadius: hbStyle.radius }}>
              <div className="h-full transition-all duration-300" style={{ width: `${playerPct}%`, backgroundColor: hpColor(playerPct), backgroundImage: hbStyle.segmented ? 'repeating-linear-gradient(90deg, transparent 0 8px, rgba(0,0,0,0.35) 8px 10px)' : undefined }} />
            <div className="flex items-center gap-2 mt-1">
              <span className="text-[11px] font-bold text-sky-300 tracking-widest">EXP</span>
              <div className="flex-1 bg-black/70 overflow-hidden border border-white/20" style={{ height: 4, borderRadius: 2 }}>
                <div className="h-full transition-all duration-300" style={{ width: `${playerExpFrac * 100}%`, backgroundColor: '#38b6ff' }} />
              </div>
            </div>
            </div>
          </div>
        </div>
        {/* Batch A: floating damage number on impact, style from
            hudDamageStyle; cleared after 1.4s. */}
        {lastDamage && (
          <div
            className={`absolute ${lastDamage.target === 'enemy' ? 'top-24' : 'bottom-24'} left-1/2 -translate-x-1/2 z-20 pointer-events-none animate-pulse`}
            style={damageNumberStyle(settings.hudDamageStyle as DamageNumberStyle)}
          >
            -{lastDamage.amount}
          </div>
        )}
        {/* Small portraits in the corners, for creatures whose sheet is the proof */}
        <div className="absolute bottom-2 left-2 opacity-90 pointer-events-none hidden sm:block">
          <HumanPortrait slot={playerSlot(playerGender)} view="back" size={56} cell={playerSlot(playerGender).battleCell != null ? cellPos(playerSlot(playerGender).battleCell!) : undefined} />
        </div>
        <div className="absolute bottom-2 right-2 opacity-90 pointer-events-none hidden sm:block">
          <CreaturePortrait speciesId={enemy.speciesId} view="front" size={56} />
        {/* Post-battle payoff, summary window only (payoff state
            only): the level-up stat window at the source's geometry,
            over the arena — the scene, both creatures and both
            databoxes stay visible around it (PRESENTATION-SPEC.md
            §3). The payoff's text and gauge live in the standing
            message window and the player databox, not here. The
            money commit is this host's standing canon reward ("You
            found 50 Credits.") — the sequence makes it a seen beat
            instead of a silent wallet change. */}
        {bState === 'PAYOFF' && payoffDisplay.statWindow && (
          <PayoffStatWindow
            lu={payoffDisplay.statWindow.lu}
            mode={payoffDisplay.statWindow.mode}
            recipient={payoffDisplay.statWindow.recipient}
            onAdvance={payoffDisplay.advance}
          />
        )}
        </div>
      </div>

      {/* Battle menu: current message in a bottom full-width framed box
          (PR #14 SVG dialogue-box panel), log kept below it, then the
          2x2 move grid + Luigi Cube + Flee. No title in battle; the
          Pixi arena canvas stays above/behind this panel, never a
          blank background. */}
      {/* Battle text (message + log) uses the DIALOGUE FONT placement;
          healthboxes and headings above use the MAIN FONT stack. */}
      <div className="game-panel-bottom flex flex-col shrink-0 z-20" style={{ paddingBottom: 'env(safe-area-inset-bottom)', fontFamily: 'var(--battle-font, "Trebuchet MS", "Segoe UI", system-ui, sans-serif)' }}>
        <UiPanel
          onClick={bState === 'PAYOFF' ? payoffDisplay.advance : undefined}
          slot={UI_ART.battle_panel}
          style={{ margin: '8px 12px 0', padding: '12px 16px', minHeight: '56px', borderColor: skin ? skin.panel.border : battleAccent, ...messageWindowStyle(settings.hudMessageStyle as MessageWindowStyle, settings.panelOpacity || 100), boxShadow: skin ? menuSkinPanelShadow(skin) : (settings.panelShadow ? '0 10px 30px rgba(0,0,0,0.65)' : undefined) }}
        >
          <div className="text-white font-bold text-base leading-relaxed">
            {bState === 'PAYOFF' && payoffDisplay.active
              ? payoffDisplay.message
              : log.length > 0 ? log[log.length - 1] : `A wild ${creatureDisplayName(enemy.speciesId)} appeared!`}
          </div>
        </UiPanel>
        {switchOptions && (
          <div className="mx-3 mt-2 game-panel p-3">
            <div className="text-white font-bold text-sm mb-2">Choose your next Mochiichao! (BATTLE STYLE: SHIFT)</div>
            <div className="flex flex-wrap gap-2">
              {switchOptions.map((o, i) => (
                <button key={o.idx} onClick={() => { pushLog(`Go! ${o.m.nickname}!`); playCue('battle.switch'); void playCry(o.m.speciesId); resetPlayerCarried(o.idx); setActiveIdx(o.idx); setSwitchOptions(null); setBState('PLAYER_TURN'); }} onMouseMove={() => { if (i !== switchCursor) { playCue('ui.cursor'); setSwitchCursor(i); } }} className={`game-button px-3 py-2 text-sm font-bold min-h-[48px] ${i === switchCursor ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : ''}`}>
                  {o.m.nickname} (Lv.{o.m.level}, {Math.ceil(o.m.hp)}/{o.m.maxHp} HP)
                </button>
              ))}
            </div>
          </div>
        )}
        {/* During the payoff the source shows only the message
            window (the command selection is gone while Task_GetExp
            runs) — the log tray and move grid come back with the
            next state. */}
        <div className={bState === 'PAYOFF' ? 'hidden' : 'flex'}>
          <div ref={logRef} className="flex-1 p-3 overflow-y-auto flex flex-col gap-1 text-sm text-slate-200 min-h-[56px] max-h-[88px]">
            {log.map((l, i) => (
              <div key={i} className={i === log.length - 1 ? 'text-white font-bold' : 'opacity-70'}>{l}</div>
            ))}
            {bState === 'START' && <div className="animate-pulse">A wild {creatureDisplayName(enemy.speciesId)} appeared!</div>}
          </div>
          <div className="p-3 w-full sm:w-[46%] shrink-0">
            {(() => {
              const selId = playerActive.moves[selectedMove];
              const sel = selId ? MOVES_DB[selId] : undefined;
              if (!sel || settings.hudPpType === 'HIDDEN') return null;
              const detail = ppTypeLine(settings.hudPpType as PpTypeDisplay, TYPES[sel.type]?.name || sel.type, playerActive.pp[selectedMove], sel.pp);
              return (
                <div className="text-xs text-slate-200 mb-2">
                  Selected: <span className="font-bold text-white">{sel.name}</span>
                  {detail ? ` · ${detail}` : ''}
                </div>
              );
            })()}
            {evolutionPrompt && bState === 'EVOLUTION' && (
              <div className="game-panel p-3 mb-2">
                <div className="text-white font-bold">{evolutionPrompt.promptTitle}</div>
                <div className="text-sm text-slate-200">{evolutionPrompt.promptBody}</div>
                <div className="flex gap-2 mt-2">
                  <button onClick={evolutionPrompt.onConfirm} onMouseMove={() => setEvoCursor(0)} className={`game-button px-3 py-2 text-sm font-bold min-h-[48px] ${evoCursor === 0 ? 'ring-2 ring-yellow-300' : ''}`}>{evoCursor === 0 ? '► ' : ''}{evolutionPrompt.confirmLabel}</button>
                  {evolutionPrompt.canCancel && (
                    <button onClick={evolutionPrompt.onCancel} onMouseMove={() => setEvoCursor(1)} className={`game-button px-3 py-2 text-sm min-h-[48px] ${evoCursor === 1 ? 'ring-2 ring-yellow-300' : ''}`}>{evoCursor === 1 ? '► ' : ''}{evolutionPrompt.cancelLabel}</button>
                  )}
                </div>
              </div>
            )}
            <div className={moveButtonContainerClass(settings.hudMoveLayout as MoveButtonLayout)} data-menu-layout={battleMenuLayout.entryId} style={battleMenuLayout.arrangement === 'corner-panel-2x2' ? { maxWidth: 340, marginLeft: 'auto' } : undefined}>
              {playerActive.moves.slice(0, 4).map((mId, i) => {
                const mv = MOVES_DB[mId];
                const color = mv ? TYPES[mv.type]?.color : '#888888';
                return (
                  <button
                    key={i}
                    disabled={bState !== 'PLAYER_TURN'}
                    onClick={() => { playCue('ui.confirm'); handlePlayerMove(mId); }}
                    onMouseEnter={() => { if (i !== selectedMove) playCue('ui.cursor'); setSelectedMove(i); }}
                    onFocus={() => { if (i !== selectedMove) playCue('ui.cursor'); setSelectedMove(i); }}
                    className={`game-button text-left px-3 py-2 disabled:opacity-50${battleMenuLayout.arrangement === 'bottom-screen-touch-2x2' ? ' min-h-[56px]' : ' min-h-[48px]'} ${i === selectedMove ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : ''}`}
                    style={{ borderColor: color }}
                  >
                    <span className="font-bold text-white block truncate">{mv ? mv.name : '-'}</span>
                    {mv && ppTypeLine(settings.hudPpType as PpTypeDisplay, TYPES[mv.type]?.name || mv.type, playerActive.pp[i], mv.pp) && (
                      <span className="text-[11px]" style={{ color }}>{ppTypeLine(settings.hudPpType as PpTypeDisplay, TYPES[mv.type]?.name || mv.type, playerActive.pp[i], mv.pp)}</span>
                    )}
                  </button>
                );
              })}
              <button disabled={bState !== 'PLAYER_TURN'} onClick={handleCatch} onMouseEnter={() => { const i = Math.min(playerActive.moves.length, 4); if (i !== selectedMove) playCue('ui.cursor'); setSelectedMove(i); }} className={`game-button text-indigo-200 min-h-[48px] disabled:opacity-50 ${selectedMove === Math.min(playerActive.moves.length, 4) ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : ''}`}>
                {selectedMove === Math.min(playerActive.moves.length, 4) ? '► ' : ''}Luigi Cube ({inventory['luigi_cube'] || 0})
              </button>
              <button disabled={bState !== 'PLAYER_TURN'} onClick={handleRun} onMouseEnter={() => { const i = Math.min(playerActive.moves.length, 4) + 1; if (i !== selectedMove) playCue('ui.cursor'); setSelectedMove(i); }} className={`game-button text-red-200 min-h-[48px] disabled:opacity-50 ${selectedMove === Math.min(playerActive.moves.length, 4) + 1 ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : ''}`}>
                {selectedMove === Math.min(playerActive.moves.length, 4) + 1 ? '► ' : ''}Flee
              </button>
            </div>
            {/* Data Fusion (monster-tamer spec step 1): one battle only.
                Partner = first other alive party member. Fusion form is
                a placeholder — both creatures' existing sheets shown
                together below — until the Sprite Art lane makes a
                fusion sheet. No new likeness is generated here. */}
            {fusedAttacker && fusionPartner ? (
              <div className="mt-2 game-panel p-2 flex items-center gap-2">
                <CreaturePortrait speciesId={playerActive.speciesId} view="front" size={40} />
                <span className="text-white font-bold text-sm">+</span>
                <CreaturePortrait speciesId={fusionPartner.speciesId} view="front" size={40} />
                <div className="flex-1 min-w-0">
                  <div className="text-white font-bold text-xs truncate">{fusedAttacker.nickname}</div>
                  <div className="text-[11px] text-slate-300">Fusion form · ATK {fusedAttacker.stats.atk} · lasts this battle</div>
                </div>
                <button onClick={() => { pushLog(`Data Revert split ${playerActive.nickname} and ${fusionPartner.nickname} back!`); setFusedPartnerIdx(null); }} onMouseEnter={() => { const i = Math.min(playerActive.moves.length, 4) + 2; if (i !== selectedMove) playCue('ui.cursor'); setSelectedMove(i); }} className={`game-button px-2 py-1 text-xs shrink-0 min-h-[48px] ${selectedMove === Math.min(playerActive.moves.length, 4) + 2 ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : ''}`}>{selectedMove === Math.min(playerActive.moves.length, 4) + 2 ? '► ' : ''}Split (Data Revert)</button>
              </div>
            ) : (
              (() => {
                const partnerIdx = party.findIndex((p, i) => i !== activeIdx && p.hp > 0);
                return partnerIdx !== -1 ? (
                  <button
                    disabled={bState !== 'PLAYER_TURN'}
                    onClick={() => { setFusedPartnerIdx(partnerIdx); pushLog(`${playerActive.nickname} fused with ${party[partnerIdx].nickname}! Data Fusion — one battle only.`); }}
                    onMouseEnter={() => { const i = Math.min(playerActive.moves.length, 4) + 2; if (i !== selectedMove) playCue('ui.cursor'); setSelectedMove(i); }}
                    className={`game-button mt-2 w-full px-3 py-2 text-sm text-purple-200 min-h-[48px] disabled:opacity-50 ${selectedMove === Math.min(playerActive.moves.length, 4) + 2 ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : ''}`}
                  >
                    {selectedMove === Math.min(playerActive.moves.length, 4) + 2 ? '► ' : ''}Fuse with {party[partnerIdx].nickname} (Data Fusion)
                  </button>
                ) : null;
              })()
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
