import React from 'react';
import { useGameStore } from '../../store/gameStore';
import { saveGame } from '../../lib/saveSystem';
import { m1PauseVisible } from '../../lib/m1';
import CreaturePortrait from './CreaturePortrait';
import { UiPanel } from './UiArt';
import { UI_ART } from '../../lib/uiArt';
import { MenuList, MenuHelpLine } from './MenuList';
import { useMenuLayout } from '../../lib/menuLayoutLive';
import { getActiveMenuConfig } from '../../lib/menuEditor';
import { getDayNightMenuVariant, getWorldMenuVariant, dayNightMenuVarStyle } from '../../lib/dayNightMenuVariants';
import { playCue } from '../../lib/soundCues';
import { announcementsBefore, announcementsForDay, announcementsSince } from '../../lib/calendar';
import { deriveWorldState } from '../../lib/worldClock';
import { PINNED_SUBTITLE_FONT } from '../../lib/fonts';

/**
 * Gap-fill S12 slice 4 — the pause menu's first announcement reader.
 * It reads ONLY the store's published list (slices 2–3) through slice
 * 1's announcementsForDay: when the save is clock-anchored, the
 * section shows today's announcements (dayIndex from S1's
 * deriveWorldState over the anchor, the same derivation the engine
 * uses); when no anchor exists yet it falls back to the whole list,
 * so a published announcement is never hidden by a missing clock.
 * It adds NO menu row — the pause rows, their order, and their
 * actions are the menu-editor config's job, untouched here — and it
 * publishes nothing, so an empty list honestly reads as no news
 * rather than borrowing another system's text. A published
 * announcement for any other day simply does not appear today;
 * history was a later slice's reader, not silently folded in here.
 *
 * Gap-fill S12 slice 5 — the history reader, in this same section.
 * When the save is clock-anchored, announcements published BEFORE
 * today read through slice 5's announcementsBefore under an
 * "Earlier" heading below today's list; the heading appears only
 * when earlier announcements exist, so an empty history adds no
 * clutter. When unanchored there is no Earlier block at all: with
 * no clock the whole list is already today's fallback, and splitting
 * it into today-vs-earlier without a day would invent a boundary.
 * Note the naming correction to slice 4's header: announcementsSince
 * looks forward (on or after), so it is NOT the history read — the
 * strict before-read is, and that is what this slice adds.
 *
 * Gap-fill S12 slice 6 — the upcoming reader, in this same section.
 * When the save is clock-anchored, announcements published AFTER
 * today read through slice 1's announcementsSince from today + 1
 * under an "Upcoming" heading below the Earlier block; the heading
 * appears only when upcoming announcements exist, so an empty
 * future adds no clutter. The +1 matters: announcementsSince is
 * inclusive, so reading from today would repeat today's list under
 * a second heading. When unanchored there is no Upcoming block at
 * all, for the same reason as Earlier: with no clock the whole
 * list is already today's fallback, and splitting it into
 * today-vs-future without a day would invent a boundary. The
 * section still publishes nothing and adds no menu row.
 */
function AnnouncementsSection() {
  const announcements = useGameStore(s => s.announcements);
  const anchor = useGameStore(s => s.worldClock);
  const today = anchor ? deriveWorldState(anchor, Date.now()).dayIndex : null;
  const shown = today === null ? announcements : announcementsForDay(announcements, today);
  const earlier = today === null ? [] : announcementsBefore(announcements, today);
  const upcoming = today === null ? [] : announcementsSince(announcements, today + 1);
  return (
    <div className="mt-4">
      <div className="font-bold text-white text-sm">Announcements</div>
      {shown.length === 0 ? (
        <div className="text-sm text-slate-100 mt-1 [text-shadow:0_1px_2px_rgba(0,0,0,0.65)]">{today === null ? 'No announcements yet.' : 'No announcements today.'}</div>
      ) : (
        <div className="text-sm text-slate-100 mt-1 space-y-1 [text-shadow:0_1px_2px_rgba(0,0,0,0.65)]">
          {shown.map((ann) => (
            <div key={ann.id}>{ann.text}</div>
          ))}
        </div>
      )}
      {earlier.length > 0 && (
        <div className="mt-3">
          <div className="font-bold text-white text-xs">Earlier</div>
          <div className="text-sm text-slate-100 mt-1 space-y-1 [text-shadow:0_1px_2px_rgba(0,0,0,0.65)]">
            {earlier.map((ann) => (
              <div key={ann.id}>{ann.text}</div>
            ))}
          </div>
        </div>
      )}
      {upcoming.length > 0 && (
        <div className="mt-3">
          <div className="font-bold text-white text-xs">Upcoming</div>
          <div className="text-sm text-slate-100 mt-1 space-y-1 [text-shadow:0_1px_2px_rgba(0,0,0,0.65)]">
            {upcoming.map((ann) => (
              <div key={ann.id}>{ann.text}</div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

// Playtest 2026-12-12: returning from a pause sub-screen reset
// the pause cursor to Team (index 0), so backing out of e.g.
// Gardens lost your place. Menu cursor memory: the last pause
// row stays selected across unmount/remount for the session
// (sub-screen return and reopening pause alike). safeSelected
// below clamps it if the visible row count ever shrinks.
let rememberedPauseCursor = 0;

/** In-game pause menu (X / Esc / Menu button). Real game buttons, no brackets. */
export function PauseMenu({ onClose, onRoster, onShop, onSaveLoad, onQuitToTitle, onNavigate }: {
  onClose: () => void;
  onRoster: () => void;
  onShop: () => void;
  onSaveLoad: () => void;
  onQuitToTitle: () => void;
  onNavigate?: (view: string) => void;
}) {
  const gameState = useGameStore(s => s);
  const saveSlot = useGameStore(s => s.saveSlot);
  // Sound cues (2026-10-29): the pause window speaks the measured
  // window-open voice on mount and its close voice on unmount —
  // one site covers every way the menu is opened or left.
  React.useEffect(() => {
    playCue('menu.open');
    return () => { playCue('menu.close'); };
  }, []);
  const [saved, setSaved] = React.useState(false);
  const [selected, setSelectedState] = React.useState(rememberedPauseCursor);
  const setSelected = (i: number) => { rememberedPauseCursor = i; setSelectedState(i); };
  // Day/night variants wiring (spec, stacked on PR #153): the
  // resolved variant is read ONCE per pause render from the same
  // Settings storage the DAY/NIGHT rows write. The vars ride on
  // the panel so any var-reading child picks them up, and the
  // scaled tint overlay is the visible variant on this menu.
  // Panel background, labels, margins, fonts, and cursor glyphs
  // are untouched here — the pause panel's background is the
  // Y2K skin class, which the skins work (PR #151) owns.
  // S1 TAIL: the pause menu reads the world clock when the save is
  // anchored; unanchored saves fall back to the device-clock
  // variant, exactly as before (the engine anchors on its first tick).
  const worldClockAnchor = useGameStore(s => s.worldClock);
  const dnVariant = worldClockAnchor
    ? (getWorldMenuVariant(worldClockAnchor) ?? getDayNightMenuVariant())
    : getDayNightMenuVariant();

  // Framed window OVER the world (overlay dims the world, the window is
  // centred, the world stays visible around it — not a blank
  // full-screen panel). Vertical list, one item per row, ~15px row
  // spacing, distinct cursor/selected row, bottom help line for the
  // selected item. Same items and actions as before, no items added
  // or removed; help lines only describe the existing items.
  // Batch 3 skin ONLY: .pause-y2k-panel (index.css) gives this panel the
  // Y2K skin — glossy gradient, white border, glow, star/heart accents.
  // Order, inputs, and behaviour are unchanged; the sparkles below are
  // decorative (aria-hidden, non-interactive).
  // Menu Editor wiring (2026-10-26): the pause rows below read
  // the ACTIVE menu config — working preset when saved, else the
  // shipped rows exactly. The pause menu keeps its overlay form
  // (Pokemon start-menu pattern: a window over the field, not a
  // full screen); the editor edits title, width, gap, sparkles,
  // labels, help lines, visibility and order only. Actions and
  // save behaviour are unchanged. Rows that need onNavigate
  // (Bag .. Cheat Console) still appear only when onNavigate
  // is provided, exactly as before.
  const pauseCfg = getActiveMenuConfig().pause;
  // Menu-layout live wiring: the pause menu's placement follows the
  // chosen catalogue entry (gen2 = right edge, gen4 = bottom sheet,
  // others centred — the catalogue's own placements, not invented
  // positions). Row spacing + help bar come from editor overrides;
  // items, actions, order and the existing menu-editor config are
  // untouched. Family-only entries keep current spacing.
  const pauseMenuLayout = useMenuLayout('pause');
  const pausePlacementStyle: React.CSSProperties =
    pauseMenuLayout.entryId === 'gen2.pause' ? { justifyContent: 'flex-end', paddingRight: '1rem' }
    : pauseMenuLayout.entryId === 'gen4.pause' ? { alignItems: 'flex-end', paddingBottom: '1rem' }
    : {};
  const base: Record<string, { label: string; help: string; action: () => void }> = {
    team: { label: 'Team', help: 'View and manage your team.', action: onRoster },
    shop: { label: 'Shop', help: 'Buy and sell items at the shop.', action: onShop },
    bag: { label: 'Bag', help: 'View your items, grouped by pocket.', action: () => onNavigate?.('BAG') },
    pc: { label: 'PC Storage', help: 'Move Mochiichao between your team and PC storage.', action: () => onNavigate?.('PC') },
    dex: { label: 'Dex', help: 'Browse the Mochiichao Dex — discovered creatures and undiscovered slots.', action: () => onNavigate?.('DEX') },
    garden: { label: 'Mainframe Gardens', help: 'Raise Mochiichao in the Mainframe Gardens.', action: () => onNavigate?.('GARDEN') },
    ring: { label: 'Ring Capture', help: 'Try the Ring Capture loop.', action: () => onNavigate?.('RING') },
    arena: { label: 'Arena Mode', help: 'Battle in Arena Mode doubles.', action: () => onNavigate?.('ARENA') },
    creature: { label: 'Creature Mode', help: 'Play as a Mochiichao in real time.', action: () => onNavigate?.('CREATURE') },
    cheats: { label: 'Cheat Console', help: 'Enter native cheat codes and save states.', action: () => onNavigate?.('CHEATS') },
    save: {
      label: saved ? 'Saved!' : 'Save Game',
      help: 'Save your current progress.',
      action: () => {
        // Explicit manual save releases a START OVER autosave hold.
        gameState.setAutosaveHeldForSlot(null);
        saveGame(saveSlot, 'manual', `PAUSE SAVE - ${gameState.currentMap}`, gameState);
        // The save jingle lands a beat after MenuList's confirm
        // tick (press, then jingle — the source's ordering).
        setTimeout(() => playCue('ui.save'), 160);
        setSaved(true);
        setTimeout(() => setSaved(false), 2000);
      },
    },
    loadsave: { label: 'Load / Save Files', help: 'Open your save files.', action: onSaveLoad },
    quit: { label: 'Quit to Title', help: 'Return to the title screen.', action: onQuitToTitle },
    back: { label: 'Back to Game', help: 'Close the pause menu and keep playing.', action: onClose },
  };
  const navKeys = new Set(['bag', 'pc', 'dex', 'garden', 'ring', 'arena', 'creature', 'cheats']);
  const items = pauseCfg.order
    .filter((k) => base[k] && pauseCfg.visible[k] !== false && m1PauseVisible(k) && (onNavigate || !navKeys.has(k)))
    .map((k) => ({
      label: k === 'save' && saved ? 'Saved!' : (pauseCfg.labels[k] ?? base[k].label),
      help: pauseCfg.help[k] ?? base[k].help,
      action: base[k].action,
    }));
  const safeSelected = Math.min(selected, items.length - 1);

  // Playtest 2026-12-12: the pause menu ignored arrows/WASD — only
  // Tab moved the cursor, Tab also reached HUD buttons behind the
  // panel, and focus could disagree with the help line (Enter then
  // opened a different entry). Pokemon start menus move on the
  // D-pad and confirm on A; here arrows/WASD move, Enter/Z confirms
  // the highlighted row. Escape/X close is WorldEngine's (PR #481).
  React.useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if (items.length === 0) return;
      if (e.key === 'ArrowDown' || e.key === 's' || e.key === 'S') {
        e.preventDefault();
        if (!e.repeat) playCue('ui.cursor');
        setSelected((safeSelected + 1) % items.length);
      } else if (e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W') {
        e.preventDefault();
        if (!e.repeat) playCue('ui.cursor');
        setSelected((safeSelected - 1 + items.length) % items.length);
      } else if ((e.key === 'Enter' || e.key === 'z' || e.key === 'Z') && !e.repeat) {
        e.preventDefault();
        playCue('ui.confirm');
        items[safeSelected]?.action();
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  });

  return (
    <div className="absolute inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4" style={pausePlacementStyle}>
      <div aria-hidden="true" className="pointer-events-none absolute inset-0" style={{ background: dnVariant.tint }} />
      <UiPanel slot={UI_ART.pause_menu_panel} className="pause-y2k-panel relative w-full max-w-sm p-6 flex flex-col gap-3 max-h-[92dvh] overflow-y-auto" data-menu-layout={pauseMenuLayout.entryId} style={{ ...dayNightMenuVarStyle(dnVariant), maxWidth: pauseCfg.panelMaxW, gap: pauseCfg.gap }}>
        {pauseCfg.sparkles && (<>
          <span aria-hidden="true" className="pointer-events-none select-none absolute top-2 left-3 text-pink-300"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z"/></svg></span>
          <span aria-hidden="true" className="pointer-events-none select-none absolute top-2 right-3 text-yellow-300"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg></span>
          <span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 left-3 text-cyan-200"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3 6.6 7 .8-5.2 4.8 1.4 6.8L12 17.3 5.8 21l1.4-6.8L2 9.4l7-.8z"/></svg></span>
          <span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 right-3 text-pink-300"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z"/></svg></span>
        </>)}
        <h2 className="game-title text-2xl text-center mb-2">{pauseCfg.title}</h2>
        <MenuList items={items} selected={safeSelected} onSelect={setSelected} gapPx={pauseMenuLayout.overrides.rowSpacing} />
        {pauseMenuLayout.overrides.helpBar !== false && <MenuHelpLine text={items[safeSelected]?.help || ''} />}
        <div className="text-center text-xs text-slate-200" role="note">Arrows / W S move - Enter / Z select - Esc / X back</div>
        <AnnouncementsSection />
      </UiPanel>
    </div>
  );
}

/** World HUD: location, party mini-bar, money, menu button — an overlay, not a box above the world. */
export function WorldHud({ mapName, timeLabel, goalLabel, onMenu, onRoster }: { mapName: string; timeLabel?: string; goalLabel?: string; onMenu: () => void; onRoster: () => void }) {
  const wallet = useGameStore(s => s.wallet);
  const party = useGameStore(s => s.party);
  return (
    <div
      className="absolute top-0 left-0 right-0 z-40 flex items-start justify-between gap-2 p-3 pointer-events-none"
      style={{ paddingTop: 'max(0.75rem, env(safe-area-inset-top))' }}
    >
      {/* Playtest 2026-12-12: HUD layout is fine at desktop size
          (no clipping/overlap), but in a saved display font the
          readout digits (sector number, clock, team count, route
          number, wallet amount) collapse into tiny dotted marks.
          Status readouts are functional text, not display text:
          pin the left panel + wallet to the readable stack (same
          pin as the subtitle and A/B key letters). Team/Menu
          buttons and every font-row choice keep the chosen font. */}
      <div className="game-panel px-3 py-2 pointer-events-auto" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>
        <div className="font-bold text-white text-sm leading-tight">{mapName}</div>
        {timeLabel && <div className="text-xs text-slate-100 font-semibold">{timeLabel}</div>}
        <div className="text-xs text-slate-100 font-semibold">{party.length === 0 ? 'No partner yet' : `${party.length} in team`}</div>
        {goalLabel && <div className="text-xs text-yellow-300 font-bold">{goalLabel}</div>}
      </div>
      <div className="flex gap-2 pointer-events-auto items-start">
        <div className="game-panel px-3 py-2 hidden sm:flex items-center gap-2">
          {party.slice(0, 3).map(m => (
            <div key={m.id}><CreaturePortrait speciesId={m.speciesId} view="front" size={28} /></div>
          ))}
        </div>
        <div className="game-panel px-3 py-2 font-bold text-yellow-300 text-sm min-h-[48px] flex items-center" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>{wallet} CR</div>
        <button onClick={onRoster} className="game-button px-3 py-2 text-sm min-h-[48px]">Team</button>
        <button onClick={onMenu} className="game-button px-3 py-2 text-sm min-h-[48px]">Menu</button>
      </div>
    </div>
  );
}
