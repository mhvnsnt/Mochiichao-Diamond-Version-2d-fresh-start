import React, { useEffect, useState } from 'react';
import { useGameStore } from '../../store/gameStore';
import { DATA_CARD_ID } from '../../lib/monster-tamer-systems';
import { displayFor, recordFor, isIdentified, keepsakeDesc } from '../../lib/itemMeaning';
import { ITEM_ICONS } from '../../lib/uiArt';
import { MenuHelpLine } from '../game/MenuList';
import { useMenuLayout } from '../../lib/menuLayoutLive';
import { playCue } from '../../lib/soundCues';
import { isYesKey, isNoKey } from '../../lib/yesNoKeys';

/**
 * Bag, v5.2 heal wiring: Mend Patch now actually heals (see Use
 * handler below) — before v5.2 Use only decremented the count and
 * said so, even though the item already said "Restores 50 HP."
 * Bag, v2 structure (bag_view.c / item_menu.c, structure/rules only):
 * a pocketed list grouped by pocket/type, cursor, icon + description
 * for the selected item, use/give/toss/quit context where the existing
 * inventory system supports them. Items, names, and descriptions are
 * the existing ShopView items only — nothing invented.
 *
 * Honest limits, stated in the UI itself: Mend Patch heals 50 HP
 * (v5.2); other items' Use only decrements a count, no other item
 * effect (revive, capture) is wired through the bag in this build,
 * so Use for those only changes the count and says so. Give is
 * not offered as a working action: there is no trade or held-item
 * system to give to. Toss discards one, with a confirm window,
 * using the same decrement.
 */
const ITEM_DETAILS: Record<string, { name: string; desc: string; pocket: string }> = {
  luigi_cube: { name: 'Luigi Cube', desc: 'A sketchy syndicate-brand capture device.', pocket: 'Capture' },
  mend_patch: { name: 'Mend Patch', desc: 'Restores 50 HP.', pocket: 'Medicine' },
  revive_core: { name: 'Revive Core', desc: 'Reboots a fainted Mochiichao to 50% capacity.', pocket: 'Medicine' },
  [DATA_CARD_ID]: { name: 'Data Card', desc: 'Stores a captured creature\u2019s data. Swap it at the PC.', pocket: 'Storage' },
};

// Playtest 2026-12-12: the two corner sparkles were the text glyph
// U+2726, which the player's chosen display font does not carry -
// both rendered as empty tofu boxes on the live Bag screen (the
// heart and star corners, U+2665/U+2605, render fine and stay as
// text). Draw the sparkle as inline SVG instead, same 4-point
// shape, colour, size and corner positions; font-independent.
function CornerSparkle({ className }: { className: string }) {
  return (
    <svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor" className={`pointer-events-none select-none absolute w-[18px] h-[18px] ${className}`}>
      <path d="M12 0c1.2 6.8 5.2 10.8 12 12-6.8 1.2-10.8 5.2-12 12-1.2-6.8-5.2-10.8-12-12C6.8 10.8 10.8 6.8 12 0z" />
    </svg>
  );
}

function ItemIcon({ id }: { id: string }) {
  const slot = ITEM_ICONS[id];
  if (slot?.assetUrl) return <img src={slot.assetUrl} alt="" className="w-8 h-8 shrink-0" />;
  return <span className="w-8 h-8 shrink-0 flex items-center justify-center bg-white/10 rounded text-xs font-bold text-slate-200">{id.slice(0, 1).toUpperCase()}</span>;
}

export default function BagView({ onBack }: { onBack: () => void }) {
  const inventory = useGameStore(s => s.inventory);
  const useItem = useGameStore(s => s.useItem);
  // Item meaning S-IM1: the bag reads the item REGISTRY
  // (src/lib/itemMeaning.ts) — an unidentified find shows its
  // unknown face, an identified one shows its true description
  // with provenance folded in, and Mom's Sprint Boots appear as
  // the key-item keepsake they always were (display row; the
  // boots live in the hasSprintBoots flag, not the inventory).
  const identifiedItems = useGameStore(s => s.identifiedItems);
  const keepsakeLog = useGameStore(s => s.keepsakeLog);
  const hasSprintBoots = useGameStore(s => s.hasSprintBoots);
  const party = useGameStore(s => s.party);
  const updatePartyMember = useGameStore(s => s.updatePartyMember);
  // Ranger companion health (ranger-defense package): the Ranger is
  // a healable member of the household — a Mend Patch used from the
  // bag works on him exactly as on a creature (same item, same 50
  // HP, same consume-only-on-use), including from DOWN (the patch is
  // the aid a downed companion needs — Fallout's shape). Revive Core
  // stays creature-only: its own text says "a fainted Mochiichao".
  const playerName = useGameStore(s => s.playerName);
  const rangerHp = useGameStore(s => s.rangerHp);
  const rangerMaxHp = useGameStore(s => s.rangerMaxHp);
  const healRangerBy = useGameStore(s => s.healRangerBy);
  const healRangerWithPatch = () => {
    if (rangerMaxHp <= 0 || rangerHp >= rangerMaxHp) return;
    if (!useItem('mend_patch')) { setMessage('No Mend Patches left.'); return; }
    healRangerBy(50);
    const healed = Math.min(rangerMaxHp, rangerHp + 50);
    setMessage(healed > 0 && rangerHp === 0
      ? `Used Mend Patch. ${playerName} is back on his feet at ${healed}/${rangerMaxHp} HP.`
      : `Used Mend Patch. ${playerName} restored to ${healed}/${rangerMaxHp} HP.`);
  };
  const [selected, setSelected] = useState(0);
  // Keyboard cursor for the item actions row: 0 Use, 1 Toss,
  // 2 Quit. Give stays disabled (no held-item system), so the
  // cursor skips it, like a Pokemon bag menu skipping a greyed row.
  const [actionIdx, setActionIdx] = useState(0);
  // Menu-layout live wiring: gen1.bag is a flat list (no pockets in
  // that gen), later gens group by pocket. Pocket-tab position and
  // per-pocket cursor come from the editor overrides; per-pocket
  // cursor defaults on for gen3+ entries (spec) and is a flagged
  // new cursor model when turned on for gen1/gen2. Items, actions
  // and counts are unchanged.
  const bagMenuLayout = useMenuLayout('bag');
  const bagFlatList = bagMenuLayout.entryId === 'gen1.bag';
  const bagSideTabs = bagMenuLayout.overrides.tabPosition === 'side';
  const bagPerPocketCursor = bagMenuLayout.overrides.perPocketCursor ?? (bagMenuLayout.gen >= 3);
  const [pocketCursors, setPocketCursors] = useState<Record<string, number>>({});
  const [sidePocket, setSidePocket] = useState<string | null>(null);
  const selectEntry = (i: number, pocket: string) => { if (i !== selected) playCue('ui.cursor'); setSelected(i); if (bagPerPocketCursor) setPocketCursors((c) => ({ ...c, [pocket]: i })); };
  const restorePocketCursor = (pocket: string) => { const i = pocketCursors[pocket]; if (i !== undefined) setSelected(i); };
  const [confirmToss, setConfirmToss] = useState(false);
  const [mendSelect, setMendSelect] = useState(false);
  // Mend picker cursor: index into the healable members, with
  // healable.length meaning Cancel. Cursor only, not game state.
  const [mendIdx, setMendIdx] = useState(0);
  const [message, setMessage] = useState<string | null>(null);

  const entries = Object.entries(inventory)
    .filter(([, count]) => count > 0)
    .map(([id, count]) => {
      const disp = displayFor(id, identifiedItems);
      const base = ITEM_DETAILS[id] || { name: id, desc: 'An item from your bag.', pocket: 'Other' };
      return {
        id, count,
        name: disp?.name ?? base.name,
        desc: disp?.desc ?? base.desc,
        pocket: disp?.pocket ?? base.pocket,
        identified: isIdentified(id, identifiedItems),
        unique: !!recordFor(id)?.meaning?.unique,
        virtual: false,
      };
    });
  if (hasSprintBoots) {
    const boots = recordFor('sprint_boots');
    if (boots) entries.push({
      id: 'sprint_boots', count: 1, name: boots.displayName,
      desc: keepsakeDesc(boots, keepsakeLog), pocket: boots.pocket,
      identified: true, unique: false, virtual: true,
    });
  }
  entries.sort((a, b) => a.pocket.localeCompare(b.pocket) || a.name.localeCompare(b.name));
  const current = entries[Math.min(selected, Math.max(0, entries.length - 1))];
  const pockets = [...new Set(entries.map(e => e.pocket))];

  // v5.3: Y/N keys for the Toss confirm prompt. DialogueBox already
  // answers Y/N for choice dialogues, but this prompt is a separate
  // component in BagView with no key handler at all — so in the
  // v5.2 playtest pressing N did nothing and the prompt had to be
  // clicked away. Y confirms the toss, N cancels it; wording and
  // behaviour are otherwise unchanged. Keys are read from the
  // shared yesNoKeys module (audit-plan Y/N unification).
  const doTossYes = () => {
    if (!current) return;
    playCue('ui.confirm');
    useItem(current.id);
    setMessage(`Tossed one ${current.name}.`);
    setConfirmToss(false);
  };
  useEffect(() => {
    if (!confirmToss) return;
    const handler = (e: KeyboardEvent) => {
      if (e.repeat) return; // held Y/N must not answer twice (repeat audit 2026-12-13)
      if (isYesKey(e)) doTossYes();
      else if (isNoKey(e)) { playCue('ui.cancel'); setConfirmToss(false); }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [confirmToss, current]);

  // Keyboard cursor (Pokemon bag shape, same as Dex #486 / Team
  // #487): ArrowUp/ArrowDown and W/S move the item cursor through
  // the visible rows with wrap; the detail panel follows because
  // it already reads `selected`. Held off while the Toss confirm
  // or the Mend Patch picker is open, so those prompts keep their
  // own keys. Mouse hover/click selection is unchanged.
  const bagEntriesKey = entries.map((e) => e.id).join(',');
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      if (!down && !up) return;
      if (confirmToss || mendSelect) return;
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const visiblePockets = bagSideTabs && !bagFlatList
        ? [sidePocket && pockets.includes(sidePocket) ? sidePocket : pockets[0]]
        : pockets;
      const visibleIdx = entries
        .map((entry, i) => (visiblePockets.includes(entry.pocket) ? i : -1))
        .filter((i) => i >= 0);
      if (visibleIdx.length === 0) return;
      e.preventDefault();
      const pos = visibleIdx.indexOf(Math.min(selected, entries.length - 1));
      const nextPos = ((pos < 0 ? 0 : pos) + (down ? 1 : -1) + visibleIdx.length) % visibleIdx.length;
      const next = visibleIdx[nextPos];
      selectEntry(next, entries[next].pocket);
      requestAnimationFrame(() => {
        document.querySelector(`[data-bag-idx="${next}"]`)?.scrollIntoView({ block: 'nearest' });
      });
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, confirmToss, mendSelect, bagEntriesKey, sidePocket, bagSideTabs, bagFlatList]);

  // Audit-plan Mend Patch selection (Pokemon bag flow shape):
  // the player CHOOSES which damaged, non-fainted member to heal.
  // 50 HP, clamped to maxHp, hp + currentHp in sync, fainted NOT
  // revived, nothing consumed when nobody needs healing or only
  // fainted members remain. Healing exactly one damaged member
  // needs no picker — the choice is unambiguous.
  const mendCur = (m: any) => m.hp ?? m.currentHp ?? 0;
  const mendDamaged = () => party.map((m, i) => ({ m, i })).filter(({ m }) => mendCur(m) > 0 && mendCur(m) < m.maxHp);
  const healMember = (idx: number) => {
    if (!useItem('mend_patch')) { playCue('ui.error'); return; }
    playCue('item.use');
    const m = party[idx];
    const healed = Math.min(m.maxHp, mendCur(m) + 50);
    updatePartyMember(idx, { ...m, hp: healed, currentHp: healed } as any);
    setMessage(`Used Mend Patch. ${m.nickname || 'Your Mochiichao'} restored to ${healed}/${m.maxHp} HP.`);
    setMendSelect(false);
  };

  // Item actions, shared by the buttons and the keyboard cursor
  // below so both paths run identical guards/effects.
  const useCurrent = () => {
    if (!current) return;
    if (current.virtual) {
      const boots = recordFor('sprint_boots');
      if (boots) setMessage(keepsakeDesc(boots, keepsakeLog));
      return;
    }
    if (!current.identified) {
      setMessage("You can't tell what it is yet. Prof. Aeon's Lab in Boot Harbor could say.");
      return;
    }
    if (current.id === 'mend_patch') {
      const damaged = mendDamaged();
      if (damaged.length === 0) {
        playCue('ui.error');
        setMessage(party.length === 0 ? 'You have no Mochiichao yet.' : party.every(m => mendCur(m) <= 0) ? 'Mend Patch cannot revive a fainted Mochiichao.' : 'No Mochiichao needs healing right now.');
        return;
      }
      if (damaged.length === 1) { healMember(damaged[0].i); return; }
      setMendIdx(0);
      setMendSelect(true);
      return;
    }
    if (useItem(current.id)) { playCue('item.use'); setMessage(`Used ${current.name}.`); }
    else playCue('ui.error');
  };
  const tossCurrent = () => {
    if (!current) return;
    playCue('ui.confirm');
    if (current.virtual || current.unique || !current.identified) {
      setMessage("That one's not something you throw away.");
      return;
    }
    setConfirmToss(true);
  };
  // Bag action keyboard (playtest queue 2026-12-13): Up/Down moved
  // the item cursor, but Use/Toss/Quit were mouse/Tab-only and
  // Enter/Z did nothing. Pokemon bag shape: Left/Right (A/D) move
  // across the action row, A (Enter/Z) confirms. Held off while
  // the Toss confirm or Mend Patch picker is open (their own keys),
  // and typing targets are never hijacked. Capture phase +
  // stopPropagation stops a focused button double-firing on Enter.
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if (confirmToss || mendSelect || !current) return;
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const right = e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D';
      const left = e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A';
      if (right || left) {
        e.preventDefault(); e.stopPropagation(); playCue('ui.cursor');
        setActionIdx(i => (i + (right ? 1 : -1) + 3) % 3);
        return;
      }
      // Held confirm must not leak into the Mend picker / Toss
      // prompt it just opened (repeat audit 2026-12-13, #527 shape).
      if (!e.repeat && (e.key === 'Enter' || e.key === 'z' || e.key === 'Z')) {
        e.preventDefault(); e.stopPropagation();
        if (actionIdx === 0) useCurrent();
        else if (actionIdx === 1) tossCurrent();
        else { playCue('ui.cancel'); onBack(); }
      }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [actionIdx, confirmToss, mendSelect, current, party]);
  // Bag pocket keyboard (audit 2026-12-13): pocket buttons were
  // mouse/Tab-only, and in the default grouped layout there was
  // no way to jump pockets at all — Left/Right
  // already move the Use/Toss/Quit cursor, so Q/E cycle pockets
  // (Pokemon bag L/R pocket shape, moved off the taken keys).
  // Switching restores that pocket's remembered cursor, or lands
  // on its first item so `current` never points into another
  // pocket. Held off while a prompt is open; typing never hijacked.
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if (confirmToss || mendSelect) return;
      if (bagFlatList || pockets.length < 2) return;
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const dir = (e.key === 'e' || e.key === 'E') ? 1 : (e.key === 'q' || e.key === 'Q') ? -1 : 0;
      if (!dir) return;
      // Held Q/E switches pocket once, not spin (repeat audit
      // 2026-12-13; PC Q/E #570 shape).
      e.preventDefault(); e.stopPropagation();
      if (e.repeat) return;
      playCue('ui.cursor');
      const cur = bagSideTabs
        ? (sidePocket && pockets.includes(sidePocket) ? sidePocket : pockets[0])
        : (entries[selected]?.pocket ?? pockets[0]);
      const next = pockets[(pockets.indexOf(cur) + dir + pockets.length) % pockets.length];
      if (bagSideTabs) setSidePocket(next);
      const saved = pocketCursors[next];
      if (saved !== undefined && entries[saved]?.pocket === next) setSelected(saved);
      else { const first = entries.findIndex(en => en.pocket === next); if (first >= 0) setSelected(first); }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [confirmToss, mendSelect, bagSideTabs, bagFlatList, sidePocket, selected, pocketCursors, pockets.join(','), entries.map(en => en.id).join(',')]);
  // Mend picker keyboard (playtest queue 2026-12-13): the picker
  // was mouse-only — arrows did nothing and Enter could re-fire a
  // focused button. Pokemon party-picker shape: Up/Down (W/S) move
  // through healable members then Cancel with wrap, A (Enter/Z)
  // confirms, B (Escape/X) cancels. Fainted/full members are
  // skipped, matching their disabled buttons. Capture phase +
  // stopPropagation keeps the bag handlers below out of it.
  useEffect(() => {
    if (!mendSelect) return;
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const options = mendDamaged().map(({ i }) => i);
      const total = options.length + 1; // + Cancel
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      if (down || up) {
        e.preventDefault(); e.stopPropagation(); playCue('ui.cursor');
        setMendIdx(i => (Math.min(i, total - 1) + (down ? 1 : -1) + total) % total);
      } else if (!e.repeat && (e.key === 'Enter' || e.key === 'z' || e.key === 'Z')) {
        e.preventDefault(); e.stopPropagation();
        if (mendIdx < options.length) healMember(options[mendIdx]);
        else { playCue('ui.cancel'); setMendSelect(false); }
      } else if (e.key === 'Escape' || e.key === 'x' || e.key === 'X') {
        e.preventDefault(); e.stopPropagation();
        playCue('ui.cancel'); setMendSelect(false);
      }
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mendSelect, mendIdx, party]);
  // Bag Y2K skin ONLY (per-menu skins 2/8): .bag-y2k (index.css) gives
  // this screen the Y2K skin — glossy green gradient, white border,
  // glow, star/heart accents. Pocket order, inputs, and behaviour are
  // unchanged; the sparkles below are decorative (aria-hidden,
  // non-interactive) and sit in the screen's padding corners.
  return (
    <div className="bag-y2k game-screen flex flex-col p-4 sm:p-6 overflow-hidden bg-[#0b1526]" data-menu-layout={bagMenuLayout.entryId}>
      <CornerSparkle className="top-2 left-3 text-lime-200" />
      <span aria-hidden="true" className="pointer-events-none select-none absolute top-2 right-3 text-yellow-300 text-lg">♥</span>
      <span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 left-3 text-emerald-200 text-base">★</span>
      <CornerSparkle className="bottom-2 right-3 text-lime-300" />
      <div className="flex justify-between items-center mb-4 shrink-0">
        <h2 className="game-title text-2xl">Bag</h2>
        <button onClick={() => { playCue('ui.cancel'); onBack(); }} className="game-button px-4 py-2 min-h-[48px]">Close</button>
      </div>
      {message && <div className="game-panel px-4 py-2 mb-4 text-white shrink-0" role="status">{message}</div>}
      {rangerMaxHp > 0 && rangerHp < rangerMaxHp && (
        <div className="game-panel px-4 py-2 mb-4 text-white shrink-0 flex items-center justify-between gap-3">
          <span>{playerName} (Ranger): {rangerHp}/{rangerMaxHp} HP{rangerHp <= 0 ? ' — DOWN' : ''}</span>
          <button onClick={healRangerWithPatch} className="game-button px-3 py-1.5 min-h-[48px]" disabled={(inventory['mend_patch'] || 0) <= 0}>
            Use Mend Patch ({inventory['mend_patch'] || 0})
          </button>
        </div>
      )}
      {entries.length === 0 ? (
        <div className="game-panel p-6 text-center text-slate-300">Bag is empty.</div>
      ) : (
        <div className="flex flex-col flex-1 min-h-0 gap-3">
          <div className="flex-1 overflow-y-auto flex flex-col gap-4 pr-1">
            {bagSideTabs && !bagFlatList && (
              <div className="flex flex-wrap gap-2 mb-2">
                {pockets.map((pocket) => (
                  <button key={pocket} onClick={() => { if ((sidePocket ?? pockets[0]) !== pocket) playCue('ui.cursor'); setSidePocket(pocket); restorePocketCursor(pocket); }} className={`game-button px-3 py-2 text-sm min-h-[48px] ${(sidePocket ?? pockets[0]) === pocket ? 'ring-2 ring-yellow-300' : 'opacity-80'}`}>{pocket}</button>
                ))}
              </div>
            )}
            {((bagSideTabs && !bagFlatList ? [sidePocket && pockets.includes(sidePocket) ? sidePocket : pockets[0]] : pockets) as string[]).map(pocket => (
              <div key={pocket}>
                {bagFlatList ? null : (<h3 className="text-white font-bold mb-2 text-sm">{pocket}{bagPerPocketCursor && pocketCursors[pocket] !== undefined ? (<button onClick={() => restorePocketCursor(pocket)} className="ml-2 text-xs text-yellow-300">↩ cursor</button>) : null}</h3>)}
                <div className="flex flex-col gap-2">
                  {entries.filter(e => e.pocket === pocket).map(entry => {
                    const i = entries.indexOf(entry);
                    return (
                      <button
                        key={entry.id}
                        data-bag-idx={i}
                        onClick={() => selectEntry(i, pocket)}
                        onMouseEnter={() => selectEntry(i, pocket)}
                        onFocus={() => selectEntry(i, pocket)}
                        className={`game-panel p-3 flex items-center gap-3 text-left min-h-[48px] ${i === selected ? 'ring-2 ring-yellow-300' : 'opacity-80'}`}
                      >
                        <ItemIcon id={entry.id} />
                        <span className="flex-1 font-bold text-white">{i === selected ? '► ' : ''}{entry.name}</span>
                        <span className="text-yellow-300 font-bold shrink-0">×{entry.count}</span>
                      </button>
                    );
                  })}
                </div>
              </div>
            ))}
          </div>
          {current && (
            <div className="game-panel p-4 shrink-0">
              <div className="flex items-center gap-3">
                <ItemIcon id={current.id} />
                <div className="flex-1 min-w-0">
                  <div className="font-bold text-white">{current.name} ×{current.count}</div>
                  <div className="text-sm text-slate-400">{current.desc}</div>
                </div>
              </div>
              <div className="flex flex-wrap gap-2 mt-3">
                <button onClick={useCurrent} onMouseEnter={() => setActionIdx(0)} className={`game-button px-3 py-2 text-sm min-h-[48px] ${actionIdx === 0 ? 'ring-2 ring-yellow-300' : ''}`}>{actionIdx === 0 ? '► ' : ''}Use</button>
                <button className="game-button px-3 py-2 text-sm min-h-[48px] opacity-60" disabled>Give</button>
                <button onClick={tossCurrent} onMouseEnter={() => setActionIdx(1)} className={`game-button px-3 py-2 text-sm min-h-[48px] ${actionIdx === 1 ? 'ring-2 ring-yellow-300' : ''}`}>{actionIdx === 1 ? '► ' : ''}Toss</button>
                <button onClick={() => { playCue('ui.cancel'); onBack(); }} onMouseEnter={() => setActionIdx(2)} className={`game-button px-3 py-2 text-sm min-h-[48px] ${actionIdx === 2 ? 'ring-2 ring-yellow-300' : ''}`}>{actionIdx === 2 ? '► ' : ''}Quit</button>
              </div>
              {current.id === 'mend_patch' && (
                <p className="text-xs text-slate-400 mt-2">Mend Patch restores 50 HP to a party member you choose.</p>
              )}
            </div>
          )}
          <MenuHelpLine text={current ? `${current.name} — ${current.desc} Arrows/W S choose item, Left/Right choose Use/Toss/Quit, Enter/Z confirm.${!bagFlatList && pockets.length > 1 ? ' Q/E switch pocket.' : ''}` : 'Select an item.'} />
        </div>
      )}
      {mendSelect && (
        <div className="absolute inset-0 z-50 bg-black/70 flex items-center justify-center p-4">
          <div className="game-panel p-6 w-full max-w-sm">
            <div className="text-white font-bold text-lg mb-2">Heal who with a Mend Patch?</div>
            <p className="text-sm text-slate-400 mb-4">Restores 50 HP. Fainted members cannot be revived by a Mend Patch. Arrows/W S choose, Enter/Z confirm, Escape/X cancel.</p>
            <div className="flex flex-col gap-2">
              {party.map((m: any, i: number) => {
                const cur = mendCur(m);
                const usable = cur > 0 && cur < m.maxHp;
                const pos = mendDamaged().findIndex(({ i: di }) => di === i);
                const cursor = usable && pos === mendIdx;
                return (
                  <button key={i} disabled={!usable} onClick={() => healMember(i)} onMouseEnter={() => { if (usable) setMendIdx(pos); }} className={`game-button px-4 py-2 font-bold min-h-[48px] text-left disabled:opacity-40 ${cursor ? 'ring-2 ring-yellow-300' : ''}`}>
                    {cursor ? '► ' : ''}{m.nickname || 'Your Mochiichao'} — {cur}/{m.maxHp} HP{usable ? '' : cur <= 0 ? ' (fainted)' : ' (full HP)'}
                  </button>
                );
              })}
              <button onClick={() => { playCue('ui.cancel'); setMendSelect(false); }} onMouseEnter={() => setMendIdx(mendDamaged().length)} className={`game-button px-4 py-2 font-bold min-h-[48px] ${mendIdx === mendDamaged().length ? 'ring-2 ring-yellow-300' : ''}`}>{mendIdx === mendDamaged().length ? '► ' : ''}Cancel</button>
            </div>
          </div>
        </div>
      )}
      {confirmToss && current && (
        <div className="absolute inset-0 z-50 bg-black/70 flex items-center justify-center p-4">
          <div className="game-panel p-6 w-full max-w-sm">
            <div className="text-white font-bold text-lg mb-2">Toss one {current.name}?</div>
            <p className="text-sm text-slate-400 mb-4">It will be removed from your bag.</p>
            <div className="flex gap-2">
              <button onClick={doTossYes} className="game-button px-4 py-2 font-bold min-h-[48px] flex-1">Yes</button>
              <button onClick={() => { playCue('ui.cancel'); setConfirmToss(false); }} className="game-button px-4 py-2 font-bold min-h-[48px] flex-1">No</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
