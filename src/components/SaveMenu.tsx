import React, { useState, useEffect } from "react";
import { useGameStore } from "../store/gameStore";
import { getSaves, saveGame, SaveEntry, loadGame } from "../lib/saveSystem";
import { useMenuSkin, menuSkinVars } from "../lib/menuSkins";
import { useMenuLayout, cssAlignment } from "../lib/menuLayoutLive";
import { playCue } from "../lib/soundCues";

// Save rows show a place name, never tile coordinates (Pokemon save screens
// show location + time). Sector ids map to their place names here.
const MAP_DISPLAY_NAMES: Record<string, string> = { sector0: "Boot Harbor" };

interface SaveMenuProps {
  onClose: () => void;
}

export default function SaveMenu({ onClose }: SaveMenuProps) {
  const gameState = useGameStore(s => s); // Pull entire state to serialize
  const slotId = gameState.saveSlot;
  const [saves, setSaves] = useState<SaveEntry[]>([]);
  const [viewing, setViewing] = useState<"LIST" | "CONFIRM_SAVE" | "CONFIRM_LOAD">("LIST");
  // Y2K skin wiring (skins PR #151 save-slots presets via
  // menuSkins.ts): null = default teal look, untouched. When set, the
  // std-window + save rows restyle via menuSkins.css; actions, slot
  // order and save data are unchanged.
  const skin = useMenuSkin('save');
  // Menu-layout live wiring: gen3.save adds a stats window above
  // the list (party size + current map, both already in state);
  // gen4.save uses larger confirm buttons; gen1/gen2/gen5 keep the
  // current list + confirm. Slots, order, save/load behaviour and
  // data are unchanged.
  const saveMenuLayout = useMenuLayout('save');
  const [selectedSave, setSelectedSave] = useState<SaveEntry | null>(null);
  // Keyboard cursor over the list (Pokemon save-screen shape, same
  // pattern as Shop #505): row 0 = CREATE NEW SAVE, rows 1..n = the
  // save entries (confirm loads that entry, via the existing
  // CONFIRM_LOAD Y/N prompt). Arrows/W/S move with wrap,
  // Enter/Space/Z confirms the row under the cursor.
  const [cursor, setCursor] = useState(0);
  // Confirm-load cursor: 0 = CANCEL (safe default for a destructive
  // load), 1 = LOAD GAME. Same YesNo shape as DialogueBox.
  const [confirmCursor, setConfirmCursor] = useState(0);

  useEffect(() => {
    setSaves(getSaves(slotId));
  }, [slotId]);

  // Audit-plan Y/N scope: YES/NO key handling must cover ALL
  // yes/no prompts, not only DialogueBox choices and Bag Toss.
  // Save overwrite confirm: Y loads the save, N cancels back to
  // the list. Wording and behaviour are otherwise unchanged.
  useEffect(() => {
    if (viewing !== "CONFIRM_LOAD") return;
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      // Escape in a field just blurs (#548/#549 pattern); second Escape cancels/backs out.
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) { if (e.key === 'Escape') t.blur(); return; }
      // Capture phase + stopPropagation: Escape/X here cancels the
      // confirm back to the list; it must not also reach the
      // WorldEngine save_menu handler, which would close the whole
      // menu to pause. Arrows/A/D/W/S move the cursor between
      // CANCEL and LOAD GAME, Enter/Space/Z presses the highlighted
      // button, Y/N still answer directly. Held-key repeats never
      // confirm twice.
      if (e.key === 'y' || e.key === 'Y') { e.preventDefault(); e.stopPropagation(); if (!e.repeat) handleLoad(); }
      else if (e.key === 'n' || e.key === 'N' || e.key === 'Escape' || e.key === 'x' || e.key === 'X' || e.key === 'Backspace') {
        e.preventDefault(); e.stopPropagation();
        // Held cancel steps back once; repeats stay swallowed here
        // instead of leaking into the list/world handlers below.
        if (!e.repeat) { playCue('ui.cancel'); setViewing("LIST"); }
      } else if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'a', 'A', 'd', 'D', 'w', 'W', 's', 'S'].includes(e.key)) {
        e.preventDefault(); e.stopPropagation();
        // Held direction toggles CANCEL/LOAD once, not flip-flop.
        if (!e.repeat) setConfirmCursor(c => { const next = c === 0 ? 1 : 0; playCue('ui.cursor'); return next; });
      } else if (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z') {
        e.preventDefault(); e.stopPropagation();
        if (e.repeat) return;
        if (confirmCursor === 1) handleLoad();
        else { playCue('ui.cancel'); setViewing("LIST"); }
      }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [viewing, selectedSave, confirmCursor]);

  useEffect(() => {
    if (viewing !== "LIST") return;
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      // Escape in a field just blurs (#548/#549 pattern); second Escape cancels/backs out.
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) { if (e.key === 'Escape') t.blur(); return; }
      const count = saves.length + 1;
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      // Capture phase + stopPropagation (Shop #506 lesson): arrows
      // and the confirm key must not leak into the pause/world
      // handlers underneath this screen.
      if (down || up) {
        e.preventDefault(); e.stopPropagation();
        const pos = Math.min(cursor, count - 1);
        const next = (pos + (down ? 1 : -1) + count) % count;
        if (next !== cursor) playCue('ui.cursor');
        setCursor(next);
        requestAnimationFrame(() => {
          document.querySelector(`[data-save-idx="${next}"]`)?.scrollIntoView({ block: 'nearest' });
        });
      } else if (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z') {
        e.preventDefault(); e.stopPropagation();
        // Held confirm fires once: repeats on CREATE NEW SAVE used
        // to write a fresh save on every auto-repeat tick.
        if (e.repeat) return;
        const pos = Math.min(cursor, count - 1);
        if (pos === 0) handleSave();
        else { playCue('ui.cursor'); setSelectedSave(saves[pos - 1]); setConfirmCursor(0); setViewing("CONFIRM_LOAD"); }
      }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [viewing, cursor, saves]);

  const handleSave = () => {
    // Explicit manual save releases a START OVER autosave hold.
    gameState.setAutosaveHeldForSlot(null);
    // Generate a Skyrim-like label based on location
    const mapName = gameState.currentMap;
    const label = `${mapName.toUpperCase()} - Lvl ${gameState.party.length ? gameState.party[0].level : 5}`;
    saveGame(slotId, "manual", label, gameState);
    playCue('ui.save');
    setSaves(getSaves(slotId));
  };

  const handleLoad = () => {
    if (selectedSave) {
      playCue('ui.confirm');
      loadGame(selectedSave, gameState.loadState);
      onClose();
    }
  };

  return (
    <div className="absolute inset-0 bg-black/80 backdrop-blur z-[60] flex items-center justify-center" data-menu-layout={saveMenuLayout.entryId}>
      <div className="std-window p-6 w-full max-w-2xl" data-menu-skin={skin?.id} style={menuSkinVars(skin)}>
         <div className="flex justify-between items-center mb-6 border-b-2 border-teal-900 pb-2">
            <h2 className="text-teal-300 text-2xl font-bold tracking-widest textShadow">SYSTEM / SAVE</h2>
            <button onClick={() => { playCue('ui.cancel'); onClose(); }} className="text-gray-400 hover:text-white font-bold tracking-widest">▼ CLOSE</button>
         </div>

         {saveMenuLayout.entryId === 'gen3.save' && (
           <div className="game-panel p-3 mb-4 text-sm text-slate-200">Team: {gameState.party.length} · Map: {gameState.currentMap || '—'} · Saves: {saves.length}</div>
         )}
         {viewing === "LIST" && (
           <div className="flex flex-col gap-4" style={cssAlignment(saveMenuLayout.overrides.alignment) ? { textAlign: cssAlignment(saveMenuLayout.overrides.alignment) } : undefined}>
             <div className="flex gap-4">
               <button data-save-idx={0} onClick={() => { setCursor(0); handleSave(); }} className={`flex-1 bg-teal-900/50 hover:bg-teal-700/50 border-2 border-teal-500 text-teal-100 p-4 rounded font-bold tracking-widest transition-colors ${cursor === 0 ? 'ring-2 ring-yellow-300' : ''}`}>
                 {cursor === 0 ? '► ' : ''}+ CREATE NEW SAVE
               </button>
             </div>

             <div className="flex flex-col gap-2 max-h-[50vh] overflow-y-auto pr-2">
               {saves.length === 0 && <div className="text-gray-500 text-center py-8">NO SAVES YET</div>}
               {saves.map((save, i) => (
                 <div key={save.id} data-save-idx={i + 1} onClick={() => { if (cursor !== i + 1) playCue('ui.cursor'); setCursor(i + 1); }} className={`bg-black/50 border border-teal-900/50 p-4 rounded flex justify-between items-center group hover:border-yellow-400 transition-colors save-skin-row ${cursor === i + 1 ? 'ring-2 ring-yellow-300' : ''}`}>
                    <div>
                      <div className="flex items-center gap-2 mb-1">
                         <span className={`text-xs font-bold px-2 py-0.5 rounded ${save.type === 'auto' ? 'bg-indigo-900 text-indigo-300' : 'bg-teal-900 text-teal-300'}`}>
                           {save.type === 'auto' ? 'AUTOSAVE' : 'SAVE'}
                         </span>
                         <span className="text-yellow-400 font-bold">{cursor === i + 1 ? '► ' : ''}{save.label}</span>
                      </div>
                      <div className="text-gray-400 text-xs">
                        {new Date(save.timestamp).toLocaleString()} • {MAP_DISPLAY_NAMES[save.data.currentMap] || save.data.currentMap || save.label}
                      </div>
                    </div>
                    <button
                       onClick={() => { playCue('ui.cursor'); setCursor(i + 1); setSelectedSave(save); setConfirmCursor(0); setViewing("CONFIRM_LOAD"); }}
                       className="bg-slate-800 hover:bg-yellow-400 hover:text-black text-xs font-bold text-teal-100 px-4 py-2 min-h-[48px] border border-slate-600 rounded opacity-100 sm:opacity-50 sm:group-hover:opacity-100 transition-all"
                    >
                      LOAD
                    </button>
                 </div>
               ))}
             </div>
           </div>
         )}

         {viewing === "CONFIRM_LOAD" && selectedSave && (
           <div className="py-8 text-center">
              <div className="text-red-400 font-bold text-xl mb-4 animate-pulse">WARNING</div>
              <div className="text-white mb-8">Loading this save will overwrite current unsaved progress. Are you sure?</div>
              <div className="flex gap-4 justify-center">
                 <button onMouseEnter={() => setConfirmCursor(0)} onClick={() => { playCue('ui.cancel'); setViewing("LIST"); }} className={`bg-slate-800 hover:bg-slate-700 text-white px-8 py-3 rounded font-bold tracking-widest border border-slate-600${saveMenuLayout.entryId === 'gen4.save' ? ' px-10 py-4 text-lg' : ''}${confirmCursor === 0 ? ' ring-2 ring-yellow-300' : ''}`}>{confirmCursor === 0 ? '► ' : ''}CANCEL</button>
                 <button onMouseEnter={() => setConfirmCursor(1)} onClick={handleLoad} className={`bg-red-900/50 hover:bg-red-800/80 text-red-100 border border-red-500 px-8 py-3 rounded font-bold tracking-widest${saveMenuLayout.entryId === 'gen4.save' ? ' px-10 py-4 text-lg' : ''}${confirmCursor === 1 ? ' ring-2 ring-yellow-300' : ''}`}>{confirmCursor === 1 ? '► ' : ''}LOAD GAME</button>
              </div>
           </div>
         )}
      </div>
    </div>
  );
}
