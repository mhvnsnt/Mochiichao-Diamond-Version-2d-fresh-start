import React from 'react';
import { playCue } from '../../lib/soundCues';

/**
 * Vertical menu list, translated from the decomp start-menu structure
 * (structure/rules only, no Pokemon code, art, text, or names copied):
 * one item per row, ~15px row spacing, a distinct cursor/selected row,
 * and a bottom help line describing the selected item. Used by the
 * pause/overlay menu; full-screen screens keep their own layout and
 * only gain a help line where they already have a list selection.
 */
export interface MenuListItem {
  label: string;
  help: string;
  action: () => void;
}

export function MenuList({ items, selected, onSelect, gapPx }: {
  items: MenuListItem[];
  selected: number;
  onSelect: (index: number) => void;
  gapPx?: number;
}) {
  // Playtest 2026-12-12: the pause menu has 14 entries and only ~12
  // fit on screen; wrapping ArrowUp from Team to Back to Game (or
  // stepping down to it) left the cursor highlight off-screen with
  // no visible cursor. Keep the selected row scrolled into view.
  const selectedRef = React.useRef<HTMLButtonElement | null>(null);
  React.useEffect(() => {
    selectedRef.current?.scrollIntoView({ block: 'nearest' });
  }, [selected]);
  return (
    <div className="flex flex-col" style={{ gap: `${gapPx ?? 15}px` }}>
      {items.map((item, i) => (
        <button
          key={item.label}
          ref={i === selected ? selectedRef : undefined}
          onClick={() => { playCue('ui.confirm'); item.action(); }}
          // Playtest 2026-12-12: hover on mouse-enter let the list
          // scrolling under a stationary mouse steal the keyboard
          // cursor. Select on actual mouse movement only, so
          // keyboard navigation (PR #483) keeps the cursor.
          onMouseMove={() => { if (i !== selected) { playCue('ui.cursor'); onSelect(i); } }}
          onFocus={() => { if (i !== selected) playCue('ui.cursor'); onSelect(i); }}
          className={`game-button px-4 py-2.5 min-h-[48px] font-bold text-left flex items-center gap-2 ${
            i === selected ? 'ring-2 ring-yellow-300 brightness-125' : 'opacity-90'
          }`}
        >
          <span aria-hidden="true">{i === selected ? '►' : '·'}</span>
          <span className="flex-1">{item.label}</span>
        </button>
      ))}
    </div>
  );
}

/** Bottom help line: describes the selected item, nothing more. */
export function MenuHelpLine({ text }: { text: string }) {
  return (
    <div className="game-panel px-3 py-2 text-sm text-slate-200 shrink-0" role="note">
      {text}
    </div>
  );
}
