import React, { useEffect, useRef, useState } from 'react';
import { useGameStore } from '../../store/gameStore';
import { createMochii } from '../../lib/engine';
import { SPECIES_DB } from '../../lib/species';
import CreaturePortrait from '../game/CreaturePortrait';
import { ringCaptureChance } from '../../lib/mochiichao-systems';
import { PINNED_SUBTITLE_FONT } from '../../lib/fonts';

/**
 * Ring Capture — Ranger-style loop, separate from Luigi Cubes.
 * Hold the ring button to draw loops around the target; release too
 * early and the ring breaks. Loops add score, breaks subtract, bond
 * helps (mochiichao-systems.ringCaptureChance). No cube is consumed.
 * Target pool is the battle-ready species list; catch adds via the
 * normal store rule (party, else PC). Full Ranger movement/circling
 * on the world map is the next pass — this is the loop structure,
 * playable now, marked as such.
 */
const TARGETS = Object.keys(SPECIES_DB);

export default function RingCaptureView({ onBack }: { onBack: () => void }) {
  const addMochii = useGameStore(s => s.addMochii);
  const [targetIdx, setTargetIdx] = useState(0);
  const [loops, setLoops] = useState(0);
  const [breaks, setBreaks] = useState(0);
  const [progress, setProgress] = useState(0);
  const [holding, setHolding] = useState(false);
  const [message, setMessage] = useState('Hold the ring to draw loops. Fill it before it breaks!');
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);

  const targetId = TARGETS[targetIdx % TARGETS.length];
  const target = createMochii(targetId, 5);

  const startHold = () => {
    if (holding) return;
    setHolding(true);
    timer.current = setInterval(() => {
      setProgress(p => {
        const next = p + 4;
        if (next >= 100) {
          if (timer.current) clearInterval(timer.current);
          setHolding(false);
          setLoops(l => l + 1);
          const chance = ringCaptureChance(loops + 1, breaks, 0, SPECIES_DB[targetId].catchRate);
          if (Math.random() < chance + 0.35) {
            if (target) addMochii(target);
            setMessage(`Ring complete! ${SPECIES_DB[targetId].name} was caught by Ring Capture (no cube used).`);
            setTargetIdx(i => i + 1);
          } else {
            setMessage('Ring complete, but the target slipped the loop. Try again — loops add up.');
          }
          return 0;
        }
        return next;
      });
    }, 60);
  };
  // Keyboard parity with the pointer hold (same pattern as the
  // Dex/Team/Bag/Shop/PC/Battle cursor PRs): hold Space/Enter/Z to
  // draw the ring, release early and it breaks exactly like
  // releasing the pointer; Escape/X (B button) closes. Key repeat
  // is ignored so a held key starts one hold, not many.
  useEffect(() => {
    const isHoldKey = (k: string) => k === ' ' || k === 'Enter' || k === 'z' || k === 'Z';
    const down = (e: KeyboardEvent) => {
      if (isHoldKey(e.key)) {
        e.preventDefault();
        if (!e.repeat) startHold();
      } else if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') {
        e.preventDefault();
        if (!e.repeat) cycleTarget(1);
      } else if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') {
        e.preventDefault();
        if (!e.repeat) cycleTarget(-1);
      } else if (e.key === 'Escape' || e.key === 'x' || e.key === 'X') {
        e.preventDefault();
        if (!e.repeat) { endHold(false); onBack(); }
      }
    };
    const up = (e: KeyboardEvent) => {
      if (isHoldKey(e.key)) { e.preventDefault(); endHold(false); }
    };
    window.addEventListener('keydown', down);
    window.addEventListener('keyup', up);
    return () => {
      window.removeEventListener('keydown', down);
      window.removeEventListener('keyup', up);
    };
  });
  useEffect(() => () => { if (timer.current) clearInterval(timer.current); }, []);

  const endHold = (completed: boolean) => {
    if (timer.current) clearInterval(timer.current);
    timer.current = null;
    setHolding(false);
    if (!completed && progress > 0 && progress < 100) {
      setBreaks(b => b + 1);
      setProgress(0);
      setMessage('Ring broke! A break subtracts from your capture score.');
    }
  };

  // Target select (queued 2026-12-12): the target only advanced
  // after a catch, so there was no way to choose who to ring.
  // Left/Right (A/D) or the Prev/Next buttons cycle the pool with
  // wrap; switching resets loops/breaks/progress so a fresh target
  // starts a fresh score. Held off while a ring is being drawn.
  const cycleTarget = (dir: 1 | -1) => {
    if (holding) return;
    setTargetIdx(i => (i + dir + TARGETS.length) % TARGETS.length);
    setLoops(0); setBreaks(0); setProgress(0);
    setMessage('Hold the ring to draw loops. Fill it before it breaks!');
  };

  return (
    <div className="game-screen flex flex-col p-4 sm:p-6 items-center bg-[#0b1526] overflow-y-auto">
      <div className="w-full max-w-lg flex justify-between items-center mb-4">
        <h2 className="game-title text-2xl">Ring Capture</h2>
        <button onClick={onBack} className="game-button px-4 py-2 min-h-[48px]">Close</button>
      </div>
      <div className="game-panel p-6 w-full max-w-lg text-center">
        <div className="flex justify-center mb-2">
          <CreaturePortrait speciesId={targetId} view="front" size={128} showName />
        </div>
        {/* Playtest 2026-12-12: display-font digits tiny/illegible in this line (same family as HUD fix PR #503); pin readable stack, numbers only line. */}
        <div className="text-slate-300 text-sm" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>Target {(targetIdx % TARGETS.length) + 1}/{TARGETS.length}: {SPECIES_DB[targetId].name} · Lv. 5 · Loops: {loops} · Breaks: {breaks}</div>
        <div className="flex gap-2 mt-3">
          <button onClick={() => cycleTarget(-1)} disabled={holding} className="game-button flex-1 px-3 py-2 min-h-[48px] text-sm" aria-label="Previous target">◄ Prev target</button>
          <button onClick={() => cycleTarget(1)} disabled={holding} className="game-button flex-1 px-3 py-2 min-h-[48px] text-sm" aria-label="Next target">Next target ►</button>
        </div>
        <div className="h-4 bg-black/70 rounded-full overflow-hidden mt-4 border border-white/20">
          <div className="h-full bg-teal-400 transition-all" style={{ width: `${progress}%` }} />
        </div>
        <button
          onPointerDown={startHold}
          onPointerUp={() => endHold(false)}
          onPointerLeave={() => endHold(false)}
          onPointerCancel={() => endHold(false)}
          className="game-button w-full mt-5 py-4 font-black tracking-widest text-lg"
          style={{ touchAction: 'none' }}
        >
          {holding ? 'DRAWING RING…' : 'HOLD TO DRAW RING'}
        </button>
        <div className="mt-4 text-sm text-slate-200 min-h-[3rem]">{message}</div>
        <div className="text-xs text-slate-400 mt-2">Hold the button — or hold Space / Enter / Z — to fill the ring. Left/Right (A/D) picks the target. Esc / X closes.</div>
      </div>
    </div>
  );
}
