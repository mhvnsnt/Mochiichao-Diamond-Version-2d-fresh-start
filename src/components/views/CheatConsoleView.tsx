import React, { useEffect, useState } from 'react';
import { useGameStore } from '../../store/gameStore';
import CheatCodesPanel from '../game/CheatCodesPanel';

/**
 * Cheat console — since the cheat-to-mechanic lane (2026-10-29) this
 * view and Settings > Cheat Codes render the SAME panel
 * (CheatCodesPanel) running the SAME data-driven registry
 * (src/lib/cheatCodes.ts): MOCHII-ALL, MAX-LVL, SHINY-ON / SHINY-OFF,
 * NOCLIP, WARP-SECTOR0, MONEY-1000 (the original native allowlist)
 * plus the owner's built-in cheats — INFINITE MONEY (toggle),
 * 1 MILL CASH (+1,000,000 CR), 99 CUBES (+99 Luigi Cubes, the game's
 * real capture cube; no Master-tier cube exists in live item data).
 * Real Action Replay / GameShark codes cannot run in a web game, so
 * these are Mochiichao-native codes. Every successful code is
 * recorded in the save's cheatLog and sets cheated = true.
 * Save states below are unchanged: 4 local slots in localStorage,
 * never in battle (this screen is not reachable in battle).
 * Fast-forward here is world-only by construction: it only changes
 * the world held-direction repeat rate. Note, kept from the original
 * spec: MAX-LVL raises to 100, the decomp maximum — a cheat, never
 * a balance target; it breaks the early-game level curve by design.
 */
const SAVE_STATE_KEY = (slot: number) => `mochii_savestate_${slot}`;

export default function CheatConsoleView({ onBack }: { onBack: () => void }) {
  const gameState = useGameStore(s => s);
  const [message, setMessage] = useState('');
  // Console-actions keyboard cursor (playtest queue 2026-12-13:
  // the fast-forward toggle and the 4 save-state slots were
  // mouse-only). Tab switches the keyboard between the cheat
  // list above and these actions — the same Tab focus shape as
  // PC box/party (#515), Garden (#519) and Dex side menu (#521).
  // Action order: 0 = fast-forward, then Save/Load per slot.
  const [actionsFocus, setActionsFocus] = useState(false);
  const [actionIdx, setActionIdx] = useState(0);
  const [states, setStates] = useState(() => [1, 2, 3, 4].map(n => {
    try { return localStorage.getItem(SAVE_STATE_KEY(n)) ? JSON.parse(localStorage.getItem(SAVE_STATE_KEY(n))!).timestamp : null; } catch { return null; }
  }));

  // Keyboard parity (same B-button pattern as the Dex/Team/Bag/
  // Shop/PC/Battle/Arena/Garden cursor PRs): Escape/X closes the
  // console. Guarded for typing: while focus is in the cheat-code
  // input (or any text field), X is a letter of the code and Escape
  // must not throw the typed code away, so both are ignored there.
  // Tab switches cheat-list <-> console-actions focus; in actions
  // focus arrows/WASD cycle the 9 actions (ring + arrow) and
  // Enter/Z presses the ringed one, same handlers as the clicks.
  useEffect(() => {
    const down = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      // Escape in the code field just blurs (#548/#549 pattern); second Escape closes.
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) { if (e.key === 'Escape') t.blur(); return; }
      if (e.key === 'Escape' || e.key === 'x' || e.key === 'X') {
        e.preventDefault();
        if (!e.repeat) onBack();
        return;
      }
      if (e.key === 'Tab') {
        e.preventDefault();
        if (!e.repeat) setActionsFocus(v => !v);
        return;
      }
      if (!actionsFocus) return;
      const key = e.key.toLowerCase();
      const step = key === 'arrowdown' || key === 's' || key === 'arrowright' || key === 'd' ? 1
        : key === 'arrowup' || key === 'w' || key === 'arrowleft' || key === 'a' ? -1 : 0;
      if (step !== 0) {
        e.preventDefault();
        setActionIdx(i => (i + step + 9) % 9);
        return;
      }
      if ((key === 'enter' || key === 'z') && !e.repeat) {
        e.preventDefault();
        if (actionIdx === 0) toggleFastForward();
        else if (actionIdx % 2 === 1) saveState((actionIdx + 1) / 2);
        else loadState(actionIdx / 2);
      }
    };
    window.addEventListener('keydown', down);
    return () => window.removeEventListener('keydown', down);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [onBack, actionsFocus, actionIdx, gameState.fastForward]);

  const toggleFastForward = () => {
    gameState.setCheatFlags({ fastForward: !gameState.fastForward });
    setMessage(`Fast-forward (world only): ${!gameState.fastForward ? 'ON — world movement repeats faster.' : 'OFF.'}`);
  };
  const saveState = (slot: number) => {
    localStorage.setItem(SAVE_STATE_KEY(slot), JSON.stringify({ timestamp: Date.now(), data: useGameStore.getState() }));
    setStates(s => s.map((v, i) => (i + 1 === slot ? Date.now() : v)));
    setMessage(`Save state ${slot} saved (local only).`);
  };
  const loadState = (slot: number) => {
    try {
      const raw = localStorage.getItem(SAVE_STATE_KEY(slot));
      if (!raw) { setMessage(`Save state ${slot} is empty.`); return; }
      useGameStore.getState().loadState(JSON.parse(raw).data);
      setMessage(`Save state ${slot} loaded.`);
    } catch { setMessage(`Save state ${slot} could not be loaded.`); }
  };

  return (
    <div className="game-screen flex flex-col p-4 sm:p-6 overflow-y-auto bg-[#0b1526]">
      <div className="flex justify-between items-center mb-4">
        <h2 className="game-title text-2xl">Cheat Console</h2>
        <button onClick={onBack} className="game-button px-4 py-2 min-h-[48px]">Close</button>
      </div>
      <div className="text-sm text-slate-300 mb-3 max-w-2xl w-full mx-auto">
        Lustre: {gameState.shiny ? 'ON' : 'OFF'} · Noclip: {gameState.noclip ? 'ON' : 'OFF'} · Fast-forward: {gameState.fastForward ? 'ON' : 'OFF'}
      </div>
      <CheatCodesPanel keyboardActive={!actionsFocus} />
      <div className="game-panel p-4 max-w-2xl w-full mx-auto mt-4">
        <button
          onClick={toggleFastForward}
          onMouseEnter={() => { setActionsFocus(true); setActionIdx(0); }}
          className={`game-button px-3 py-2 text-sm min-h-[48px] ${actionsFocus && actionIdx === 0 ? 'ring-2 ring-yellow-300' : ''}`}
        >
          {actionsFocus && actionIdx === 0 ? '► ' : ''}Toggle Fast-Forward (world only)
        </button>
        {message && <div className="mt-3 text-sm text-slate-200">{message}</div>}

        <h3 className="text-white font-bold mt-6 mb-2">Save states (4 slots, local only)</h3>
        <div className="grid grid-cols-2 gap-2">
          {[1, 2, 3, 4].map(n => (
            <div key={n} className="bg-black/40 rounded-lg p-3">
              <div className="text-white font-bold text-sm">Slot {n}</div>
              <div className="text-xs text-slate-400 mb-2">{states[n - 1] ? new Date(states[n - 1]!).toLocaleString() : 'Empty'}</div>
              <div className="flex gap-2">
                <button onClick={() => saveState(n)} onMouseEnter={() => { setActionsFocus(true); setActionIdx(n * 2 - 1); }} className={`game-button px-2 py-1 text-xs flex-1 min-h-[48px] ${actionsFocus && actionIdx === n * 2 - 1 ? 'ring-2 ring-yellow-300' : ''}`}>{actionsFocus && actionIdx === n * 2 - 1 ? '► ' : ''}Save</button>
                <button onClick={() => loadState(n)} onMouseEnter={() => { setActionsFocus(true); setActionIdx(n * 2); }} className={`game-button px-2 py-1 text-xs flex-1 min-h-[48px] ${actionsFocus && actionIdx === n * 2 ? 'ring-2 ring-yellow-300' : ''}`}>{actionsFocus && actionIdx === n * 2 ? '► ' : ''}Load</button>
              </div>
            </div>
          ))}
        </div>
        <div className="text-xs text-slate-400 mt-4">{actionsFocus ? 'Console actions — arrows choose fast-forward or a save-state slot, Enter/Z presses it, Tab returns to the cheat list. Esc / X closes.' : 'This console takes Mochiichao cheat codes only — the same codes as Settings > Cheat Codes. Tab switches to the fast-forward / save-state actions. Esc / X closes (not while typing a code).'}</div>
      </div>
    </div>
  );
}
