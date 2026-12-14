import React, { useEffect, useRef, useState } from 'react';
import { useGameStore } from '../../store/gameStore';
import CreaturePortrait from '../game/CreaturePortrait';
import { MOVES_DB } from '../../lib/moves';
import { SPECIES_DB } from '../../lib/species';

/**
 * Arena Mode — Colosseum presentation structure, selectable battle mode.
 * Doubles layout (2v2, front/back slots), bigger sprites, camera-style
 * zoom on the acting creature (scale transform), move banner, HP bars
 * in the React layer. Turn-based logic is the same damage shape as
 * Trainer battles; doubles VFX and the full Arena camera timeline are
 * PLACEHOLDER at first (scale + flash, not the PixiJS camera grammar).
 *
 * Opponents here are Dorowani (147) and Gabu (148) shown with their
 * original sheets — with clearly labelled SPRITE-TEST stats, because
 * their canon stats/types are not set yet. They are not in the roster
 * and this does not set their canon.
 */
interface Fighter { name: string; speciesId: string; level: number; hp: number; maxHp: number; moves: string[]; pp: number[]; isPlayer: boolean; empty?: boolean; status: string | null; stages?: Record<string, number>; charging?: string }

export default function ArenaBattleView({ onBack }: { onBack: () => void }) {
  const party = useGameStore(s => s.party);
  const gainWallet = useGameStore(s => s.gainWallet);
  // A fainted front creature with a living partner used to soft-lock
  // the Arena: move buttons disabled, no swap, no message — only
  // Escape out. Pokemon sends the next living partner out first, so
  // the living partner takes the front slot at entry. If both player
  // creatures are fainted, the battle starts already over with the
  // defeat message (Enter/Z/Escape leaves, same as a normal defeat).
  const initialFighters: Fighter[] = (() => {
    const p0 = party[0];
    const p1 = party[1];
    const front = p0 && p0.hp > 0 ? p0 : (p1 && p1.hp > 0 ? p1 : p0);
    const back = front === p0 ? p1 : p0;
    return [
      { name: front ? front.nickname : 'No partner', speciesId: front?.speciesId || '001', level: front?.level || 5, hp: front?.hp || 0, maxHp: front?.maxHp || 1, moves: front?.moves || [], pp: (front?.moves || []).map(m => MOVES_DB[m]?.pp ?? 0), isPlayer: true, status: null },
      { name: back ? back.nickname : 'Empty slot', speciesId: back?.speciesId || '001', level: back?.level || 5, hp: back?.hp || 0, maxHp: back?.maxHp || 1, moves: back?.moves || [], pp: (back?.moves || []).map(m => MOVES_DB[m]?.pp ?? 0), isPlayer: true, empty: !back, status: null },
      { name: 'Dorowani', speciesId: '147', level: 5, hp: 60, maxHp: 60, moves: ['TACKLE'], pp: [MOVES_DB['TACKLE']?.pp ?? 0], isPlayer: false, status: null },
      { name: 'Gabu', speciesId: '148', level: 5, hp: 60, maxHp: 60, moves: ['TACKLE'], pp: [MOVES_DB['TACKLE']?.pp ?? 0], isPlayer: false, status: null },
    ];
  })();
  const bothFainted = party.length > 0 && initialFighters[0].hp <= 0 && initialFighters[1].hp <= 0;
  const [fighters, setFighters] = useState<Fighter[]>(initialFighters);
  const [acting, setActing] = useState<number | null>(null);
  const [log, setLog] = useState<string[]>(bothFainted
    ? ['Your creatures are in no shape to battle. Heal up first, then come back. Press Leave Arena (or Escape/X) to head back.']
    : ['Arena Mode — doubles layout. Choose a move for your front creature.']);
  const [over, setOver] = useState(bothFainted);
  const [selectedMove, setSelectedMove] = useState(0);
  // Turn timers are tracked and cleared on unmount: leaving mid-turn
  // (Escape/X during the reply window) used to let the pending
  // timeouts resolve anyway, so the +100 CR victory reward could
  // land after exit — and be farmed by re-entering. Pokemon battles
  // end when you leave; nothing resolves off-screen.
  const timers = useRef<ReturnType<typeof setTimeout>[]>([]);
  const schedule = (fn: () => void, ms: number) => { timers.current.push(setTimeout(fn, ms)); };
  useEffect(() => () => { timers.current.forEach(clearTimeout); timers.current = []; }, []);

  const doMove = (moveId: string) => {
    if (over || acting !== null || fighters[0].hp <= 0) return;
    // PP counts down like Pokemon (playtest 2026-12-13: PP35 never
    // moved). A 0-PP move cannot be chosen; PP follows the creature
    // when the partner steps up, since it lives on the Fighter.
    const moveIdx = fighters[0].moves.indexOf(moveId);
    if (moveIdx >= 0 && fighters[0].charging !== moveId && (fighters[0].pp[moveIdx] ?? 0) <= 0) {
      setLog(l => [...l.slice(-8), `${MOVES_DB[moveId]?.name || moveId} has no PP left!`]);
      return;
    }
    if (moveIdx >= 0 && fighters[0].charging !== moveId) setFighters(fs => { const next = [...fs]; const pp = [...next[0].pp]; pp[moveIdx] = Math.max(0, (pp[moveIdx] ?? 0) - 1); next[0] = { ...next[0], pp }; return next; });
    const move = MOVES_DB[moveId];
    // Charge-turn moves charge first like the main battle engine
    // (battleResolver chargeTurn + chargingMoveId state): Solar Blast
    // carries CHARGE_TURN but Arena fired it instantly at full power.
    // First use begins charging (PP spent once, enemy still replies);
    // choosing it again next turn releases. Any other move cancels.
    const chargingNow = move?.effect === 'CHARGE_TURN' && fighters[0].charging !== moveId;
    // Status moves deal no damage and their effect is primary, like
    // the main battle engine (battleResolver status path: category
    // Status or power 0 -> effect always applies, no damage roll).
    // Arena dealt them a flat 5 damage and rolled the effect at its
    // secondary chance, so a stat/status move hit like a weak attack
    // and usually did nothing else.
    const isStatusMove = !!move && (move.cat === 'Status' || move.bp === 0);
    const dmg = move ? Math.max(1, Math.floor(move.bp / 2) + 5) : 5;
    // Accuracy counts like Pokemon: a move below 100 can miss (the
    // Arena used to always hit, so Hydro Surge acc 80 / Inferno Wave
    // acc 85 / Leaf Blast acc 95 never missed here). acc <= 0 is the
    // never-miss encoding in the move pool. PP is still spent on a
    // miss, and the enemy still gets its reply.
    const hit = !chargingNow && (!move || move.acc <= 0 || move.acc >= 100 || Math.random() * 100 < move.acc);
    // Critical hits match the main battle engine (battle-math via
    // battleResolver): stage table {16,8,4,3,2}, so 1/16 base and
    // 1/8 for HIGH_CRIT moves, damage x2. Arena never critted before.
    const critDenom = move?.effect === 'HIGH_CRIT' ? 8 : 16;
    const isCrit = hit && !isStatusMove && Math.random() * critDenom < 1;
    // Damage roll matches the main battle engine (battle-math: roll
    // 85-100 applied last): the same move no longer deals the exact
    // same number every turn in the Arena.
    const roll = 85 + Math.floor(Math.random() * 16);
    // STAB matches the main battle engine (battle-math: crit, then
    // STAB x1.5 when the move type matches an attacker type, then
    // the 85-100 roll): a Tyrage Mud Blast or Mochii Aqua Shot hit
    // no harder than an off-type move in Arena. Only the player
    // side gets it here — Dorowani/Gabu types are not canon yet, so
    // the enemy Tackle reply stays untyped rather than guessing.
    const isStab = !!move && (SPECIES_DB[fighters[0].speciesId]?.types || []).includes(move.type);
    const stabDmg = isStab ? Math.floor((isCrit ? dmg * 2 : dmg) * 15 / 10) : (isCrit ? dmg * 2 : dmg);
    const effDmg = hit && !isStatusMove ? Math.max(1, Math.floor(stabDmg * roll / 100)) : 0;
    // Multi-hit moves strike 2-5 times like the main battle engine
    // (battle-math rollMultiHitCount, cutoffs 35/70/85): Iron Barrage
    // and Swarm Strike carry MULTI_HIT in MOVES_DB, but Arena landed
    // a single hit, so they dealt a fraction of their real damage.
    const hitRoll = Math.floor(Math.random() * 100);
    const hits = hit && move?.effect === 'MULTI_HIT' ? (hitRoll < 35 ? 2 : hitRoll < 70 ? 3 : hitRoll < 85 ? 4 : 5) : 1;
    let totalDmg = effDmg * hits;
    // Offensive stat stages count like the main battle engine
    // (battle-math stage-adjusted A/D, clamped -6..+6): ATK/SPATK up
    // moves landed in Arena but changed no damage, and a lowered
    // Attack never softened a hit. Crits ignore negative Attack
    // stages and positive Defense stages (battle-math crit rule).
    const stageMult = (stage: number) => stage > 0 ? (2 + stage) / 2 : 2 / (2 - stage);
    const atkStageRaw = fighters[0].stages?.[move?.cat === 'Special' ? 'spa' : 'atk'] ?? 0;
    const atkStage = isCrit && atkStageRaw < 0 ? 0 : atkStageRaw;
    if (hit && !isStatusMove && atkStage !== 0) totalDmg = Math.max(1, Math.floor(totalDmg * stageMult(atkStage)));
    // Flinch rolls like the main battle engine (battleResolver:
    // secondary effects roll after damage; a flinched battler
    // "flinched and couldn't move"). Dark Wave / Dark Pulse carry
    // FLINCH at 20% in MOVES_DB, but Arena never rolled it, so the
    // enemy always replied. Only a surviving target can flinch; a
    // fainted target's partner still answers, as before.
    const flinched = hit && move?.effect === 'FLINCH' && Math.random() * 100 < (move.effectChance || 0);
    // Recoil matches the main battle engine (battleResolver recoil
    // kind + battle-math recoilDamage floor(dealt/4)): Wild Charge
    // carries RECOIL_25 in MOVES_DB, but Arena dealt it for free.
    const recoilFrac = move?.effect === 'RECOIL_25' ? 0.25 : move?.effect === 'RECOIL_33' ? 1 / 3 : move?.effect === 'RECOIL_50' ? 0.5 : 0;
    const recoil = hit && totalDmg > 0 ? Math.floor(totalDmg * recoilFrac) : 0;
    const targetIdx = fighters.findIndex(f => !f.isPlayer && f.hp > 0);
    if (targetIdx === -1) return;
    // Stat stages count like the main battle engine (battleResolver
    // stat kind, clamped -6..+6): a lowered Defense / Sp. Def means
    // later hits land harder (Pokemon stage table: -1 stage = 2/3
    // stat, so damage x1.5), raised means softer. Arena damage is
    // flat, so the stage multiplier is the whole effect here.
    const defStageRaw = fighters[targetIdx].stages?.[move?.cat === 'Special' ? 'spd' : 'def'] ?? 0;
    const defStage = isCrit && defStageRaw > 0 ? 0 : defStageRaw;
    if (hit && !isStatusMove && defStage !== 0) totalDmg = Math.max(1, Math.floor(totalDmg / stageMult(defStage)));
    // Secondary status rolls like the main battle engine
    // (battleResolver status kind: burn/paralysis/poison, only on a
    // surviving target with no status yet). Ember Toss, Spark Shot,
    // Poison Jab and friends carry these in MOVES_DB, but Arena
    // never inflicted them. Paralysis can stop the reply (25% full
    // paralysis, main-engine can-act gate); burn/poison tick 1/8
    // max HP at end of turn (battle-math status ticks).
    const statusKind = move?.effect === 'BURN' ? 'burn' : move?.effect === 'PARALYSIS' ? 'paralysis' : move?.effect === 'POISON' ? 'poison' : null;
    const targetHpAfter = fighters[targetIdx].hp - totalDmg;
    const inflicted = hit && statusKind && targetHpAfter > 0 && !fighters[targetIdx].status && Math.random() * 100 < (isStatusMove ? 100 : (move?.effectChance || 0)) ? statusKind : null;
    const targetStatus = inflicted || fighters[targetIdx].status;
    // Stat-change secondaries roll like the main battle engine
    // (battleResolver stat kind): Water Orb / Flash Cannon / Earth
    // Power / Mind Blast may lower Sp. Def, Munch may lower Defense,
    // Bulldoze lowers Speed, Mud Blast may lower accuracy — Arena
    // never applied any of them. Down stages land on a surviving
    // target, up stages on the user, clamped -6..+6. Speed has no
    // turn-order effect in Arena yet (player always acts first);
    // accuracy lowers the enemy reply's hit chance below.
    const statMatch = move?.effect.match(/^(SPDEF|DEF|SPE|ACC|ATK|SPATK|EVA)_(DOWN|UP)([123])$/);
    const statKey = statMatch ? ({ SPDEF: 'spd', DEF: 'def', SPE: 'spe', ACC: 'acc', ATK: 'atk', SPATK: 'spa', EVA: 'eva' } as Record<string, string>)[statMatch[1]] : null;
    const statDelta = statMatch ? (statMatch[2] === 'DOWN' ? -1 : 1) * Number(statMatch[3]) : 0;
    const statWhoIdx = statDelta < 0 ? targetIdx : 0;
    const statBefore = statKey ? (fighters[statWhoIdx].stages?.[statKey] ?? 0) : 0;
    const statAfter = Math.max(-6, Math.min(6, statBefore + statDelta));
    const statApplied = hit && statKey && targetHpAfter > 0 && statAfter !== statBefore && Math.random() * 100 < (isStatusMove ? 100 : (move?.effectChance || 0)) ? statAfter : null;
    const statLabel = statKey ? ({ spd: 'Sp. Def', def: 'Defense', spe: 'Speed', acc: 'accuracy', atk: 'Attack', spa: 'Sp. Atk', eva: 'evasiveness' } as Record<string, string>)[statKey] : '';
    const tickDmg = (targetStatus === 'burn' || targetStatus === 'poison') && targetHpAfter > 0 ? Math.max(1, Math.floor(fighters[targetIdx].maxHp / 8)) : 0;
    setActing(0);
    setLog(l => [...l.slice(-8), `${fighters[0].name} used ${move?.name || moveId}!`]);
    schedule(() => {
      setFighters(fs => {
        const next = [...fs];
        next[targetIdx] = { ...next[targetIdx], hp: Math.max(0, next[targetIdx].hp - totalDmg), status: inflicted || next[targetIdx].status };
        if (statApplied !== null && statKey) next[statWhoIdx] = { ...next[statWhoIdx], stages: { ...next[statWhoIdx].stages, [statKey]: statApplied } };
        if (recoil > 0) next[0] = { ...next[0], hp: Math.max(0, next[0].hp - recoil) };
        next[0] = { ...next[0], charging: chargingNow ? moveId : undefined };
        return next;
      });
      if (inflicted) setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} was ${inflicted === 'paralysis' ? 'paralyzed' : inflicted === 'burn' ? 'burned' : 'poisoned'}!`]);
      if (statApplied !== null) setLog(l => [...l.slice(-8), `${fighters[statWhoIdx].name}'s ${statLabel} ${statDelta < 0 ? 'fell' : 'rose'}!`]);
      // End-of-turn burn/poison tick, applied in whichever branch
      // ends the turn. A tick faint of the last enemy is a victory
      // unless the player side is already beaten.
      const endTurnTick = (playerStillIn: boolean) => {
        if (tickDmg <= 0) return;
        setFighters(fs => { const next = [...fs]; next[targetIdx] = { ...next[targetIdx], hp: Math.max(0, next[targetIdx].hp - tickDmg) }; return next; });
        setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} took ${tickDmg} damage from ${targetStatus}!`]);
        if (targetHpAfter - tickDmg <= 0) {
          const othersLeft = fighters.filter((f, i) => i !== targetIdx && !f.isPlayer && f.hp > 0).length;
          if (othersLeft === 0 && playerStillIn) {
            setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} fainted!`, 'Arena victory! +100 CR.']);
            gainWallet(100);
            setOver(true);
          } else {
            setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} fainted!`]);
          }
        }
      };
      if (recoil > 0) setLog(l => [...l.slice(-8), `${fighters[0].name} took ${recoil} recoil damage!`]);
      setLog(l => [...l.slice(-8), chargingNow ? `${fighters[0].name} began charging ${move?.name || moveId}!` : !hit ? `${fighters[0].name}'s attack missed!` : isStatusMove ? (inflicted || statApplied !== null ? `${move?.name || moveId} took effect!` : 'But it failed!') : `${isCrit ? 'Critical hit! ' : ''}${fighters[targetIdx].name} took ${totalDmg} damage!${hits > 1 ? ` Hit ${hits} times!` : ''}`]);
      // Turn lock: acting stays set until the enemy reply resolves
      // (Pokemon turn order). Clearing it here let move spam during
      // the reply window queue extra player turns.
      const remaining = fighters.filter((f, i) => i !== targetIdx && !f.isPlayer && f.hp > 0).length;
      if (remaining === 0 && fighters[targetIdx].hp - totalDmg <= 0) {
        setLog(l => [...l.slice(-8), 'Arena victory! +100 CR.']);
        gainWallet(100);
        setActing(null);
        setOver(true);
      } else {
        // Enemy replies with a basic hit. A fainted enemy never replies:
        // its living partner answers instead (Pokemon faint order).
        const replyIdx = fighters[targetIdx].hp - totalDmg > 0 ? targetIdx : fighters.findIndex((f, i) => i !== targetIdx && !f.isPlayer && f.hp > 0);
        if (fighters[targetIdx].hp - totalDmg <= 0) {
          setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} fainted!`]);
        }
        if (replyIdx === -1) { setActing(null); return; }
        // Recoil fainted the front creature: partner steps up (or
        // defeat if none) and the enemy reply is skipped this turn
        // rather than hitting the fainted slot.
        if (recoil > 0 && fighters[0].hp - recoil <= 0) {
          if (fighters[1].hp > 0) {
            setLog(l => [...l.slice(-8), `${fighters[0].name} fainted!`, `${fighters[1].name}, you're up!`]);
            setSelectedMove(0);
            setFighters(fs => { const next = [...fs]; next[0] = { ...fs[1] }; next[1] = { ...fs[0], hp: 0 }; return next; });
          } else {
            setLog(l => [...l.slice(-8), `${fighters[0].name} fainted!`, 'Arena defeat. Press Leave Arena (or Escape/X) to head back.']);
            setOver(true);
          }
          endTurnTick(fighters[1].hp > 0);
          setActing(null);
          return;
        }
        if (flinched && replyIdx === targetIdx) {
          setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} flinched and couldn't move!`]);
          endTurnTick(true);
          setActing(null);
          return;
        }
        if (replyIdx === targetIdx && targetStatus === 'paralysis' && Math.random() * 100 < 25) {
          setLog(l => [...l.slice(-8), `${fighters[targetIdx].name} is fully paralyzed and couldn't move!`]);
          setActing(null);
          return;
        }
        schedule(() => {
          setActing(replyIdx);
          setLog(l => [...l.slice(-8), `${fighters[replyIdx].name} used Tackle!`]);
          schedule(() => {
            // Enemy reply crits at the same engine rate (1/16, x2).
            // Lowered accuracy counts (Pokemon acc stage table:
            // -1 = 75%): Mud Blast can make the reply miss.
            const replyAccStage = (fighters[replyIdx].stages?.acc ?? 0) + (statApplied !== null && statKey === 'acc' && statWhoIdx === replyIdx ? statApplied - statBefore : 0);
            const replyHitChance = replyAccStage >= 0 ? 100 : 100 * 3 / (3 - replyAccStage);
            if (Math.random() * 100 >= replyHitChance) {
              setLog(l => [...l.slice(-8), `${fighters[replyIdx].name}'s attack missed!`]);
              setActing(null);
              endTurnTick(true);
              return;
            }
            const replyCrit = Math.random() * 16 < 1;
            const replyRoll = 85 + Math.floor(Math.random() * 16);
            // Burn halves Physical damage like the main battle engine
            // (battle-math: burn halves the Physical base before the
            // roll; crits do not ignore it). Tackle is Physical, but a
            // burned Dorowani/Gabu still replied at full strength.
            const replyStatus = replyIdx === targetIdx ? targetStatus : fighters[replyIdx].status;
            const replyBase = replyStatus === 'burn' ? 4 : 8;
            const replyDmg = Math.max(1, Math.floor((replyCrit ? replyBase * 2 : replyBase) * replyRoll / 100));
            setLog(l => [...l.slice(-8), `${replyCrit ? 'Critical hit! ' : ''}${fighters[0].name} took ${replyDmg} damage!`]);
            const newHp = Math.max(0, fighters[0].hp - recoil - replyDmg);
            setActing(null);
            if (newHp > 0) {
              setFighters(fs => {
                const next = [...fs];
                next[0] = { ...next[0], hp: newHp };
                return next;
              });
            } else if (fighters[1].hp > 0) {
              // Front fainted, partner still standing: partner steps up
              // to the front slot, fainted creature drops to the back.
              setLog(l => [...l.slice(-8), `${fighters[0].name} fainted!`, `${fighters[1].name}, you're up!`]);
              setSelectedMove(0);
              setFighters(fs => {
                const next = [...fs];
                next[0] = { ...fs[1] };
                next[1] = { ...fs[0], hp: 0 };
                return next;
              });
            } else {
              setLog(l => [...l.slice(-8), `${fighters[0].name} fainted!`, 'Arena defeat. Press Leave Arena (or Escape/X) to head back.']);
              setFighters(fs => {
                const next = [...fs];
                next[0] = { ...next[0], hp: 0 };
                return next;
              });
              setOver(true);
            }
            endTurnTick(newHp > 0 || fighters[1].hp > 0);
          }, 500);
        }, 700);
      }
    }, 600);
  };

  // Keyboard cursor, same pattern as BattleView (PR #491): arrows/WASD
  // move over the 2-column move grid, Enter/Z confirms, Escape/X leaves.
  // Mouse hover still selects. Held-key repeats never confirm twice.
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const key = e.key.toLowerCase();
      if (party.length === 0) {
        if (['escape', 'x', 'enter', 'z'].includes(key)) { e.preventDefault(); if (!e.repeat) onBack(); }
        return;
      }
      // Held Escape/X fires once: repeats would land on the screen
      // underneath and close it too. Same for held cursor arrows.
      if (key === 'escape' || key === 'x') { e.preventDefault(); if (!e.repeat) onBack(); return; }
      if (over && (key === 'enter' || key === 'z') && !e.repeat) { e.preventDefault(); onBack(); return; }
      // Cursor is inert once move choice is closed (battle over, turn
      // resolving, front fainted): the buttons are disabled then, so
      // the highlight must not keep moving behind them (playtest
      // 2026-12-13: arrows still moved it after defeat).
      const cursorOpen = !over && acting === null && fighters[0].hp > 0;
      const moveCount = Math.min(4, fighters[0].moves.length);
      // No moves known: Enter/Z leaves like the over state instead of
      // doing nothing behind an empty move grid (soft-lock, only
      // Escape worked and nothing on screen said why).
      const anyPp = fighters[0].moves.slice(0, 4).some((_, i) => (fighters[0].pp[i] ?? 0) > 0);
      if (moveCount === 0 || !anyPp) {
        if ((key === 'enter' || key === 'z') && !e.repeat) { e.preventDefault(); onBack(); }
        return;
      }
      const step = key === 'arrowleft' || key === 'a' ? -1
        : key === 'arrowright' || key === 'd' ? 1
        : key === 'arrowup' || key === 'w' ? -2
        : key === 'arrowdown' || key === 's' ? 2 : 0;
      if (step !== 0) {
        e.preventDefault();
        if (cursorOpen && !e.repeat) setSelectedMove(sel => (sel + step + moveCount) % moveCount);
        return;
      }
      if ((key === 'enter' || key === 'z') && !e.repeat && cursorOpen) {
        e.preventDefault();
        const moveId = fighters[0].moves[selectedMove];
        if (moveId) doMove(moveId);
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  });

  if (party.length === 0) {
    return (
      <div className="game-screen flex flex-col p-6 items-center justify-center bg-[#0b1526]">
        <div className="game-panel p-6 text-center max-w-md">
          <div className="font-bold text-white text-xl mb-2">Arena Mode needs a partner</div>
          <div className="text-slate-300 text-sm mb-4">Visit Prof. Aeon's Lab and choose a starter first.</div>
          <button onClick={onBack} className="game-button px-4 py-2 min-h-[48px]">Back</button>
        </div>
      </div>
    );
  }

  const slot = (f: Fighter, i: number, big: boolean) => {
    // Party of one: the second doubles slot is honestly empty (Pokemon
    // doubles shows no creature there) instead of a fake species-001
    // droplet with a 0/1 HP plate (playtest 2026-12-13).
    if (f.empty) {
      return (
        <div key={i} className="flex flex-col items-center opacity-60">
          <div className="rounded-full border-2 border-dashed border-white/30 flex items-center justify-center text-slate-400 text-xs" style={{ width: big ? 128 : 104, height: big ? 128 : 104 }}>Empty slot</div>
          <div className="game-panel px-3 py-1.5 mt-1 w-44 sm:w-52 text-center text-slate-400 text-sm">No second creature</div>
        </div>
      );
    }
    const pct = Math.max(0, (f.hp / f.maxHp) * 100);
    return (
      <div key={i} className={`flex flex-col items-center ${acting === i ? 'scale-110 z-10' : ''} transition-transform`}>
        <CreaturePortrait speciesId={f.speciesId} view={f.isPlayer ? 'back' : 'front'} size={big ? 128 : 104} />
        <div className="game-panel px-3 py-1.5 mt-1 w-44 sm:w-52 text-center">
          <div className="flex items-baseline justify-between gap-2 font-bold text-white text-sm"><span className="truncate min-w-0 text-left" title={f.name}>{f.name}</span><span className="shrink-0 flex items-baseline gap-1">{f.status && <span className="text-[10px] font-bold px-1 rounded bg-black/60" style={{ color: f.status === 'burn' ? '#ff7043' : f.status === 'paralysis' ? '#ffee58' : '#ba68c8' }}>{f.status === 'burn' ? 'BRN' : f.status === 'paralysis' ? 'PAR' : 'PSN'}</span>}<span className="text-slate-400 font-normal">Lv.{f.level}</span></span></div>
          <div className="h-2 bg-black/70 rounded-full overflow-hidden mt-1 border border-white/20">
            <div className="h-full" style={{ width: `${pct}%`, background: pct > 50 ? '#4caf50' : pct > 20 ? '#ff9800' : '#f44336' }} />
          </div>
          <div className="text-[11px] text-slate-300">{Math.max(0, f.hp)} / {f.maxHp}</div>
        </div>
      </div>
    );
  };

  return (
    <div className="game-screen flex flex-col bg-[#0b1526] overflow-hidden">
      <div className="flex justify-between items-center p-4 shrink-0">
        <h2 className="game-title text-xl">Arena Mode — Doubles</h2>
        <button onClick={onBack} className="game-button px-4 py-2 min-h-[48px]">Leave Arena</button>
      </div>
      <div className="flex-1 relative flex flex-col justify-between px-4 py-2 min-h-0">
        <div className="flex justify-center gap-8">{slot(fighters[2], 2, false)}{slot(fighters[3], 3, true)}</div>
        <div className="flex justify-center gap-8">{slot(fighters[0], 0, true)}{slot(fighters[1], 1, false)}</div>
      </div>
      <div className="game-panel-bottom flex shrink-0" style={{ paddingBottom: 'env(safe-area-inset-bottom)' }}>
        <div className="flex-1 p-3 overflow-y-auto text-sm text-slate-200 min-h-[64px]">
          {log.slice(-3).map((l, i) => <div key={i} className={i === log.slice(-3).length - 1 ? 'text-white font-bold' : 'opacity-70'}>{l}</div>)}
        </div>
        <div className="p-3 grid grid-cols-2 gap-2 w-full sm:w-[46%]">
          {fighters[0].moves.length === 0 && (
            <div className="col-span-2 text-sm text-slate-300 self-center">{fighters[0].name} knows no moves yet. Press Enter/Z (or Leave Arena) to head back.</div>
          )}
          {fighters[0].moves.length > 0 && fighters[0].moves.slice(0, 4).every((_, i) => (fighters[0].pp[i] ?? 0) <= 0) && (
            <div className="col-span-2 text-sm text-slate-300 self-center">{fighters[0].name} is out of PP. Press Enter/Z (or Leave Arena) to head back.</div>
          )}
          {fighters[0].moves.slice(0, 4).map((mId, i) => (
            <button key={i} disabled={over || acting !== null || fighters[0].hp <= 0 || (fighters[0].pp[i] ?? 0) <= 0} onClick={() => doMove(mId)} onMouseEnter={() => { if (!over && acting === null && fighters[0].hp > 0) setSelectedMove(i); }} className={`game-button px-3 py-2 text-left min-h-[48px] ${i === selectedMove && !over && acting === null && fighters[0].hp > 0 ? 'ring-2 ring-yellow-300' : ''}`}>
              <span className="font-bold text-white block truncate">{MOVES_DB[mId]?.name || mId}</span>
              {MOVES_DB[mId] && <span className="block text-[11px] text-slate-300 truncate">{MOVES_DB[mId].type} • {MOVES_DB[mId].cat} • Pow {MOVES_DB[mId].bp > 0 ? MOVES_DB[mId].bp : '—'} • Acc {MOVES_DB[mId].acc > 0 ? MOVES_DB[mId].acc : '—'} • PP {fighters[0].pp[i] ?? 0}/{MOVES_DB[mId].pp}</span>}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
