import React, { useEffect, useState } from 'react';
import { playCue } from '../../lib/soundCues';
import { useGameStore } from '../../store/gameStore';
import CreaturePortrait from '../game/CreaturePortrait';
import { SPECIES_DB } from '../../lib/species';
import { DATA_CARD_ID } from '../../lib/monster-tamer-systems';
import { MenuHelpLine } from '../game/MenuList';
import { useMenuSkin, menuSkinVars } from '../../lib/menuSkins';
import { STORAGE_RULES } from '../../lib/playableWiring';
import { WALLPAPER_PRESETS, resolveWallpaper, PC_WALLPAPER_UPLOAD_SPEC } from '../../lib/wallpaperCatalogue';
import { SLOTS_PER_BOX, uncappedBoxCount } from '../../lib/uncappedStorage';
import { useMenuLayout } from '../../lib/menuLayoutLive';
import { isYesKey, isNoKey } from '../../lib/yesNoKeys';

/**
 * PC storage, v2 structure (pokemon_storage_system_menu.c, structure/
 * rules only): boxes, NOT one long list — box select, then a grid of
 * slots in that box, Deposit / Withdraw with confirm, cursor preserved
 * per box. Release IS offered (box creatures only, via the confirm
 * dialog) per the 2026-10-27 fill-from-source rule; the egg block
 * is NOT yet enforceable (no egg flag on the instance type).
 *
 * Boxes are computed from the stored list in chunks of 30 (Box 1
 * always exists, more appear as creatures are stored). Party and PC
 * data themselves are the existing store lists — no new storage
 * system, no new save field.
 */
// Uncapped storage (Mars 2026-10-27): 30 slots per box, box count
// unbounded. STORAGE_RULES.slotsPerBox is 30 on main, but this
// module is the cap decision: MAX_BOX_COUNT / MAX_PC_TOTAL are null.
const BOX_SIZE = SLOTS_PER_BOX;

// Preserved cursor per box (module scope, like Roster's preserved
// cursor): a cursor, not game state, so it is not a store/save field.
const boxCursor: Record<number, number> = {};

export default function PcView({ onBack }: { onBack: () => void }) {
  const party = useGameStore(s => s.party);
  const pc = useGameStore(s => s.pc);
  const inventory = useGameStore(s => s.inventory);
  const useItem = useGameStore(s => s.useItem);
  const [cardStored, setCardStored] = useState<Record<string, boolean>>({});
  const [box, setBox] = useState(0);
  const [selected, setSelected] = useState(() => boxCursor[0] || 0);
  // Party cursor for the keyboard Deposit path (below): a cursor,
  // not game state, same as the box cursor. partyFocus is which
  // side the keyboard cursor is on — Tab switches box <-> party,
  // the way the Pokemon PC cursor moves between box and party tray.
  const [partyIdx, setPartyIdx] = useState(0);
  const [partyFocus, setPartyFocus] = useState(false);
  const [confirm, setConfirm] = useState<{ kind: 'deposit' | 'withdraw' | 'release'; id: string; name: string } | null>(null);
  // Confirm cursor: 0 = Yes, 1 = No. Opens on No every time, so a
  // stray Enter (or a held key) can never deposit, withdraw, or
  // release by accident — same safe-default shape as the Save
  // load confirm (#534) and NEW GAME overwrite confirms (#535).
  const [confirmIdx, setConfirmIdx] = useState(1);
  const confirmIdxRef = React.useRef(1);
  confirmIdxRef.current = confirmIdx;
  // Reset to No on the same render a confirm opens (not in an
  // effect after paint), so the first visible frame already
  // shows the safe answer highlighted.
  const [lastConfirm, setLastConfirm] = useState<typeof confirm>(null);
  if (confirm !== lastConfirm) { setLastConfirm(confirm); setConfirmIdx(1); }
  const [message, setMessage] = useState<string | null>(null);
  // SKELETON wallpaper state (per box). Assignment key + upload
  // key are the staged spec keys; see wallpaperCatalogue.ts.
  const [wallpapers, setWallpapers] = useState<Record<number, string>>(() => {
    try { return JSON.parse(localStorage.getItem('mochiichao_pc_wallpapers_v1') || '{}'); } catch { return {}; }
  });
  const [uploadNotice, setUploadNotice] = useState<string | null>(null);
  // NOTE (skeleton correctness): resolvedWallpaper is NOT computed here.
  // `safeBox` is declared later in PcView (after boxCount), so reading
  // it in this state block would hit the temporal dead zone. The row
  // below calls resolveWallpaper(wallpapers[safeBox], safeBox) inline,
  // where safeBox already exists. setBoxWallpaper only reads safeBox
  // when invoked (after render), which is safe.
  const setBoxWallpaper = (id: string) => {
    const next = { ...wallpapers, [safeBox]: id };
    setWallpapers(next);
    try { localStorage.setItem('mochiichao_pc_wallpapers_v1', JSON.stringify(next)); } catch { /* session-only; assignment kept in state */ }
  };
  const handleWallpaperUpload = (file: File | undefined) => {
    if (!file) return;
    if (!file.type.startsWith('image/')) { setUploadNotice('That file is not an image — nothing was stored.'); return; }
    if (file.size > PC_WALLPAPER_UPLOAD_SPEC.maxBytes) { setUploadNotice('That image is over 5 MB — nothing was stored.'); return; }
    const reader = new FileReader();
    reader.onload = () => {
      const dataUrl = String(reader.result || '');
      const img = new Image();
      img.onload = () => {
        if (!img.naturalWidth || !img.naturalHeight) { setUploadNotice('That image could not be read — nothing was stored.'); return; }
        const uploadId = `upload:${Date.now()}`;
        const record = { name: file.name, mime: file.type, dataUrl, width: img.naturalWidth, height: img.naturalHeight, createdAt: Date.now() };
        try {
          const existing = JSON.parse(localStorage.getItem(PC_WALLPAPER_UPLOAD_SPEC.storageKey) || '{}');
          existing[uploadId] = record;
          localStorage.setItem(PC_WALLPAPER_UPLOAD_SPEC.storageKey, JSON.stringify(existing));
          setBoxWallpaper(uploadId);
          setUploadNotice(null);
        } catch {
          // Quota fallback (spec): session-memory only, with a visible warning.
          setUploadNotice('Storage is full, so this upload lasts for this session only and will not survive a reload.');
          setBoxWallpaper(uploadId);
        }
      };
      img.onerror = () => setUploadNotice('That image could not be read — nothing was stored.');
      img.src = dataUrl;
    };
    reader.readAsDataURL(file);
  };
  // Y2K skin wiring (skins PR #151 presets via menuSkins.ts): null =
  // default look, untouched. When set, data-menu-skin + variables on
  // the root restyle .game-panel frames/text via menuSkins.css; the
  // selected slot wears .skin-selected instead of the yellow ring.
  const skin = useMenuSkin('pc');
  // Menu-layout live wiring: gen1/gen2 PC is a list, gen3+ is a box
  // grid (gen3/gen4 fix 5x6 by source; gen5 leaves columns to the
  // renderer, so the editor's grid-columns override applies there
  // and in list mode it is ignored). Box-name header and wallpaper
  // row are editor toggles. Box contents, actions and uncapped
  // storage are unchanged.
  const pcMenuLayout = useMenuLayout('pc');
  const pcListMode = pcMenuLayout.entryId === 'gen1.pc' || pcMenuLayout.entryId === 'gen2.pc';

  const boxCount = uncappedBoxCount(pc.length);
  const safeBox = Math.min(box, boxCount - 1);
  const boxCreatures = pc.slice(safeBox * BOX_SIZE, safeBox * BOX_SIZE + BOX_SIZE);
  const selectedCreature = boxCreatures[Math.min(selected, Math.max(0, boxCreatures.length - 1))];

  // Sound (2026-10-29): opening the PC is the measured power-on
  // voice (SE_PC_ON); box/slot movement is the cursor class.
  useEffect(() => { playCue('pc.on'); const t = setTimeout(() => playCue('pc.login'), 300); return () => clearTimeout(t); }, []);

  const selectBox = (b: number) => { if (b !== safeBox) playCue('ui.cursor'); setBox(b); setSelected(boxCursor[b] || 0); };
  const selectSlot = (i: number) => { if (i !== selected) playCue('ui.cursor'); boxCursor[safeBox] = i; setSelected(i); };

  const moveToParty = (id: string) => {
    if (party.length >= STORAGE_RULES.partyMax) return;
    const m = pc.find(x => x.id === id);
    if (!m) return;
    useGameStore.setState(s => ({ pc: s.pc.filter(x => x.id !== id), party: [...s.party, m] }));
  };
  const moveToPc = (id: string) => {
    const m = party.find(x => x.id === id);
    if (!m) return;
    // FLAGGED NEW BEHAVIOUR (F14 deposit guard): refuse a deposit that
    // would empty the party. On main today this deposit is allowed.
    if (STORAGE_RULES.depositBlockedWhenItWouldEmptyParty && party.length <= 1) return;
    useGameStore.setState(s => ({ party: s.party.filter(x => x.id !== id), pc: [...s.pc, m] }));
  };

  const doConfirm = () => {
    if (!confirm) return;
    playCue('ui.confirm');
    if (confirm.kind === 'withdraw') { moveToParty(confirm.id); setMessage(`${confirm.name} withdrawn to your team.`); }
    else if (confirm.kind === 'release') { useGameStore.setState(s => ({ pc: s.pc.filter(x => x.id !== confirm.id) })); setMessage(`${confirm.name} was released.`); }
    else { moveToPc(confirm.id); setMessage(`${confirm.name} deposited to PC storage.`); }
    setConfirm(null);
  };

  // PC deposit/withdraw/release confirm keyboard cursor: arrows /
  // WASD move between Yes and No (opens on No, the safe answer —
  // Release is destructive), Enter/Z activates the highlighted
  // answer, Escape/X cancels just the confirm. Y/N still answer
  // directly via the shared yesNoKeys module. Capture phase +
  // stopPropagation so App's Escape/X back-out (which would leave
  // the PC entirely) and the box cursor never see these keys.
  // Held-key repeats never move or confirm twice. Wording and
  // behaviour are otherwise unchanged.
  useEffect(() => {
    if (!confirm) return;
    const handler = (e: KeyboardEvent) => {
      if (e.repeat) return;
      if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'a', 'd', 'w', 's', 'A', 'D', 'W', 'S'].includes(e.key)) {
        e.preventDefault(); e.stopPropagation(); playCue('ui.cursor');
        setConfirmIdx(i => 1 - i);
      } else if (e.key === 'Enter' || e.key === 'z' || e.key === 'Z') {
        e.preventDefault(); e.stopPropagation();
        if (confirmIdxRef.current === 0) doConfirm();
        else { playCue('ui.cancel'); setConfirm(null); }
      } else if (e.key === 'Escape' || e.key === 'x' || e.key === 'X' || isNoKey(e)) {
        e.preventDefault(); e.stopPropagation(); playCue('ui.cancel'); setConfirm(null);
      } else if (isYesKey(e)) {
        e.preventDefault(); e.stopPropagation(); doConfirm();
      }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [confirm]);

  // Keyboard cursor (Pokemon PC box shape, same series as Dex
  // #486 / Team #487 / Bag #488 / Shop #489): arrows and WASD move
  // the slot cursor through the current box — Left/Right (A/D) by
  // one slot with wrap, Up/Down (W/S) by one grid row, wrapping
  // top<->bottom in the same column. Column count follows the
  // rendered grid (list mode 1, editor override, else the sm 5-col
  // grid). Held off while the deposit/withdraw/release confirm is
  // open, so that prompt keeps its Y/N keys, and while a form
  // field (wallpaper select/upload) has focus. Click/hover/focus
  // selection is unchanged.
  const pcColumns = pcListMode ? 1 : (pcMenuLayout.overrides.gridColumns || 5);
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const len = boxCreatures.length;
      if (confirm) return;
      const t = e.target as HTMLElement | null;
      // Escape in a field just blurs (#548/#549 pattern); second Escape backs out.
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) { if (e.key === 'Escape') t.blur(); return; }
      // Tab switches the keyboard cursor between box and party
      // (playtest queue 2026-12-13: with a non-empty box Deposit
      // was still mouse-only, since arrows only moved the box
      // cursor). Held off in form fields by the guard above.
      if (e.key === 'Tab') {
        // Held Tab switches panes once, not flip-flop (repeat audit).
        e.preventDefault(); if (!e.repeat) { playCue('ui.cursor'); setPartyFocus(v => !v); }
        return;
      }
      // Q/E switch boxes (Pokemon PC L/R box shape; Bag Q/E pocket
      // precedent): the Box buttons were mouse-only, so with more
      // than one box a keyboard player could never reach box 2+.
      // Held Q/E switches once, not spin through boxes (#568 shape).
      // Works from either pane; selectBox restores that box's
      // remembered cursor. Held off in form fields by the guard above.
      if (e.key === 'q' || e.key === 'Q' || e.key === 'e' || e.key === 'E') {
        e.preventDefault();
        if (!e.repeat && boxCount > 1) {
          const dir = (e.key === 'e' || e.key === 'E') ? 1 : -1;
          selectBox((safeBox + dir + boxCount) % boxCount);
        }
        return;
      }
      // Party focus, or an empty box (nothing for the box cursor
      // to move through): arrows/WASD cycle the party cursor and
      // Enter/Z opens that member's Deposit confirm. The deposit
      // guard (never empty the party) matches the button.
      if (len === 0 || partyFocus) {
        if (party.length === 0) return;
        const cur = Math.min(partyIdx, party.length - 1);
        if (e.key === 'ArrowDown' || e.key === 'ArrowRight' || e.key === 's' || e.key === 'S' || e.key === 'd' || e.key === 'D') {
          e.preventDefault(); playCue('ui.cursor'); setPartyIdx((cur + 1) % party.length);
        } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft' || e.key === 'w' || e.key === 'W' || e.key === 'a' || e.key === 'A') {
          e.preventDefault(); playCue('ui.cursor'); setPartyIdx((cur - 1 + party.length) % party.length);
        } else if (e.key === 'Enter' || e.key === 'z' || e.key === 'Z') {
          if (STORAGE_RULES.depositBlockedWhenItWouldEmptyParty && party.length <= 1) return;
          e.preventDefault(); playCue('ui.confirm');
          setConfirm({ kind: 'deposit', id: party[cur].id, name: party[cur].nickname });
        }
        return;
      }
      // R opens the selected slot's Release confirm and C stores
      // it on a Data Card (keyboard audit 2026-12-13: both buttons
      // were mouse-only, Enter/Z only withdrew). Same guards as
      // the buttons; held keys fire once. Release still goes
      // through the Y/N confirm, defaulting to No.
      if (e.key === 'r' || e.key === 'R' || e.key === 'c' || e.key === 'C') {
        const m = boxCreatures[Math.min(selected, len - 1)];
        if (!m) return;
        e.preventDefault();
        if (e.repeat) return;
        if (e.key === 'r' || e.key === 'R') {
          playCue('ui.confirm');
          setConfirm({ kind: 'release', id: m.id, name: m.nickname });
        } else if (!cardStored[m.id] && (inventory[DATA_CARD_ID] || 0) > 0 && useItem(DATA_CARD_ID)) {
          playCue('ui.confirm');
          setCardStored(prev => ({ ...prev, [m.id]: true }));
        }
        return;
      }
      // Enter/Z on a selected box slot opens its Withdraw confirm
      // (same confirm the button opens; Y/N answers it).
      if (e.key === 'Enter' || e.key === 'z' || e.key === 'Z') {
        const m = boxCreatures[Math.min(selected, len - 1)];
        if (!m || party.length >= STORAGE_RULES.partyMax) return;
        e.preventDefault(); playCue('ui.confirm');
        setConfirm({ kind: 'withdraw', id: m.id, name: m.nickname });
        return;
      }
      const pos = Math.min(selected, len - 1);
      let next: number | null = null;
      if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') next = (pos + 1) % len;
      else if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') next = (pos - 1 + len) % len;
      else if (e.key === 'ArrowDown' || e.key === 's' || e.key === 'S') next = pos + pcColumns < len ? pos + pcColumns : pos % pcColumns;
      else if (e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W') {
        if (pos - pcColumns >= 0) next = pos - pcColumns;
        else { const col = pos % pcColumns; next = col + pcColumns * Math.floor((len - 1 - col) / pcColumns); }
      }
      if (next === null) return;
      e.preventDefault();
      selectSlot(next);
      requestAnimationFrame(() => {
        document.querySelector(`[data-pc-idx="${next}"]`)?.scrollIntoView({ block: 'nearest' });
      });
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, confirm, boxCreatures.length, pcColumns, safeBox, boxCount, party, partyIdx, partyFocus, cardStored, inventory]);

  return (
    <div className="game-screen flex flex-col p-4 sm:p-6 overflow-hidden bg-[#0b1526]" data-menu-skin={skin?.id} data-menu-layout={pcMenuLayout.entryId} style={menuSkinVars(skin)}>
      <div className="flex justify-between items-center mb-4 shrink-0">
        <h2 className="game-title text-2xl">PC Storage</h2>
        <button onClick={() => { playCue('pc.off'); onBack(); }} className="game-button px-4 py-2 min-h-[48px]">Close</button>
      </div>
      {message && <div className="game-panel px-4 py-2 mb-4 text-white shrink-0" role="status">{message}</div>}
      <div className="text-sm text-slate-300 mb-3 shrink-0">Data Cards in bag: {inventory[DATA_CARD_ID] || 0} — buy them in the Shop, then store a PC creature&apos;s data on one. It stays swappable at the PC. Release is offered for a selected box creature (confirm dialog; egg block not yet enforceable — no egg flag).</div>

      <div className="flex gap-2 mb-4 shrink-0 flex-wrap">
        {Array.from({ length: boxCount }, (_, b) => (
          <button
            key={b}
            onClick={() => selectBox(b)}
            className={`game-button px-3 py-2 text-sm min-h-[48px] ${b === safeBox ? 'ring-2 ring-yellow-300' : 'opacity-80'}`}
          >
            Box {b + 1}
          </button>
        ))}
      </div>
      {/* SKELETON wallpaper row: preset select (ids only, no artwork shipped) + phone file upload. */}
      {pcMenuLayout.overrides.wallpaperRow !== false && (<div className="game-panel p-3 mb-4 shrink-0 flex flex-wrap items-center gap-2" data-wallpaper={resolveWallpaper(wallpapers[safeBox], safeBox).id}>
        <span className="text-sm text-white font-bold">Box {safeBox + 1} wallpaper:</span>
        <select
          aria-label="Box wallpaper preset"
          value={resolveWallpaper(wallpapers[safeBox], safeBox).kind === 'upload' ? '' : resolveWallpaper(wallpapers[safeBox], safeBox).id}
          onChange={(e) => { if (e.target.value) setBoxWallpaper(e.target.value); }}
          className="game-button px-2 py-2 text-xs min-h-[48px]"
        >
          <option value="">Custom upload</option>
          {WALLPAPER_PRESETS.map((p) => (
            <option key={p.id} value={p.id}>{p.id}{p.theme ? ` — ${p.theme}` : ''}</option>
          ))}
        </select>
        <label className="game-button px-3 py-2 text-xs min-h-[48px] cursor-pointer">
          Upload your own art
          <input type="file" accept="image/*" className="hidden" onChange={(e) => handleWallpaperUpload(e.target.files?.[0])} />
        </label>
        {uploadNotice && <span className="text-sm text-amber-300" role="status">{uploadNotice}</span>}
        {resolveWallpaper(wallpapers[safeBox], safeBox).kind === 'upload' && <span className="text-sm text-slate-300">Custom upload for this box.</span>}
      </div>)}

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 flex-1 overflow-hidden min-h-0">
      {/* Uncapped storage note: boxes are unlimited — a new box appears whenever the current boxes fill. No 24-box / 720-total cap. */}
      <div className="text-sm text-slate-300 shrink-0 col-span-full">Storage is unlimited: {boxCount} {boxCount === 1 ? 'box' : 'boxes'} so far, more appear as needed.</div>
        <div className="overflow-y-auto pr-1">
          {pcMenuLayout.overrides.boxHeader !== false && (<h3 className="text-white font-bold mb-2">Box {safeBox + 1} ({boxCreatures.length} / {BOX_SIZE})</h3>)}
          {boxCreatures.length === 0 ? (
            <div className="text-slate-400 text-sm">This box is empty. Extra catches go here automatically.</div>
          ) : (
            <div className={pcListMode || pcMenuLayout.overrides.gridColumns ? 'grid gap-2' : 'grid grid-cols-3 sm:grid-cols-5 gap-2'} style={pcListMode ? { gridTemplateColumns: 'minmax(0, 1fr)' } : pcMenuLayout.overrides.gridColumns ? { gridTemplateColumns: `repeat(${pcMenuLayout.overrides.gridColumns}, minmax(0, 1fr))` } : undefined}>
              {boxCreatures.map((m, i) => (
                <button
                  key={m.id}
                  data-pc-idx={i}
                  onClick={() => selectSlot(i)}
                  onMouseEnter={() => selectSlot(i)}
                  onFocus={() => selectSlot(i)}
                  className={`game-panel p-2 flex flex-col items-center gap-1 min-h-[48px] ${i === selected ? (skin ? 'skin-selected' : 'ring-2 ring-yellow-300') : 'opacity-80'}`}
                >
                  <CreaturePortrait speciesId={m.speciesId} view="front" size={48} />
                  <span className="text-xs text-white truncate w-full text-center">{i === selected && !partyFocus ? '► ' : ''}{m.nickname}</span>
                  <span className="text-[11px] text-slate-400">Lv. {m.level}</span>
                </button>
              ))}
            </div>
          )}
          {selectedCreature && (
            <div className="game-panel p-4 mt-4">
              <div className="font-bold text-white">{selectedCreature.nickname} — Lv. {selectedCreature.level} · {SPECIES_DB[selectedCreature.speciesId]?.name}</div>
              <div className="text-sm text-slate-400 mt-1">HP {Math.ceil(selectedCreature.hp)} / {selectedCreature.maxHp}</div>
              {cardStored[selectedCreature.id] && <div className="text-xs text-teal-300 mt-1">Stored on Data Card — swappable at the PC</div>}
              <div className="flex flex-wrap gap-2 mt-3">
                <button
                  disabled={party.length >= STORAGE_RULES.partyMax}
                  onClick={() => { playCue('ui.confirm'); setConfirm({ kind: 'withdraw', id: selectedCreature.id, name: selectedCreature.nickname }); }}
                  className="game-button px-3 py-2 text-xs min-h-[48px]"
                >
                  Withdraw to Team
                </button>
                <button
                  onClick={() => { playCue('ui.confirm'); setConfirm({ kind: 'release', id: selectedCreature.id, name: selectedCreature.nickname }); }}
                  className="game-button px-3 py-2 text-xs min-h-[48px]"
                >
                  Release
                </button>
                <button
                  disabled={!cardStored[selectedCreature.id] && (inventory[DATA_CARD_ID] || 0) <= 0}
                  onClick={() => { if (!cardStored[selectedCreature.id] && useItem(DATA_CARD_ID)) setCardStored(s => ({ ...s, [selectedCreature.id]: true })); }}
                  className="game-button px-3 py-2 text-xs min-h-[48px]"
                >
                  {cardStored[selectedCreature.id] ? 'On Card' : 'Store on Data Card'}
                </button>
              </div>
            </div>
          )}
        </div>

        <div className="overflow-y-auto pr-1">
          <h3 className="text-white font-bold mb-2">Party ({party.length}/{STORAGE_RULES.partyMax})</h3>
          {party.map((m, i) => (
            <div key={m.id} data-pc-party-idx={i} className={`game-panel p-3 mb-2 flex items-center gap-3 ${(boxCreatures.length === 0 || partyFocus) && i === Math.min(partyIdx, Math.max(0, party.length - 1)) ? 'ring-2 ring-yellow-300' : ''}`}>
              <CreaturePortrait speciesId={m.speciesId} view="front" size={48} />
              <div className="flex-1 min-w-0">
                <div className="font-bold text-white truncate">{(boxCreatures.length === 0 || partyFocus) && i === Math.min(partyIdx, Math.max(0, party.length - 1)) ? '► ' : ''}{m.nickname}</div>
                <div className="text-xs text-slate-400">Lv. {m.level} · {SPECIES_DB[m.speciesId]?.name}</div>
              </div>
              <button disabled={STORAGE_RULES.depositBlockedWhenItWouldEmptyParty && party.length <= 1} onClick={() => { playCue('ui.confirm'); setConfirm({ kind: 'deposit', id: m.id, name: m.nickname }); }} className="game-button px-2 py-2 text-xs min-h-[48px]">Deposit</button>
            </div>
          ))}
          {party.length === 0 && <div className="text-slate-400 text-sm">Party is empty.</div>}
        </div>
      </div>

      <div className="shrink-0 mt-3">
        <MenuHelpLine text={partyFocus && party.length > 0 ? 'Team focus — arrows choose a team member, Enter/Z deposits it here, Tab returns to the box.' : selectedCreature ? `${selectedCreature.nickname} — Box ${safeBox + 1}, slot ${selected + 1}. Arrows move, Enter/Z withdraws to your team, R releases, C stores on a Data Card; Q/E switch box; Tab switches to your team to deposit.` : party.length > 0 ? 'Box empty — arrows choose a team member, Enter/Z deposits it here.' : 'Select a box, then a slot.'} />
      </div>

      {confirm && (
        <div className="absolute inset-0 z-50 bg-black/70 flex items-center justify-center p-4">
          <div className="game-panel p-6 w-full max-w-sm">
            <div className="text-white font-bold text-lg mb-2">
              {confirm.kind === 'withdraw' ? `Withdraw ${confirm.name} to your team?` : confirm.kind === 'release' ? `Release ${confirm.name}?` : `Deposit ${confirm.name} to PC storage?`}
            </div>
            <p className="text-sm text-slate-400 mb-4">Nothing moves until you confirm.</p>
            <div className="flex gap-2">
              <button onMouseEnter={() => setConfirmIdx(0)} onClick={doConfirm} className={`game-button px-4 py-2 font-bold min-h-[48px] flex-1 ${confirmIdx === 0 ? 'ring-2 ring-yellow-300' : ''}`}>{confirmIdx === 0 ? '► ' : ''}Yes</button>
              <button onMouseEnter={() => setConfirmIdx(1)} onClick={() => { playCue('ui.cancel'); setConfirm(null); }} className={`game-button px-4 py-2 font-bold min-h-[48px] flex-1 ${confirmIdx === 1 ? 'ring-2 ring-yellow-300' : ''}`}>{confirmIdx === 1 ? '► ' : ''}No</button>
            </div>
            <div className="text-xs text-slate-400 mt-3">Arrows choose · Enter/Z confirm · Esc/X cancel</div>
          </div>
        </div>
      )}
    </div>
  );
}
