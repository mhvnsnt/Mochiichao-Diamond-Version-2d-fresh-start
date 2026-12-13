import React, { useEffect, useMemo, useRef, useState } from 'react';
import HumanPortrait from './HumanPortrait';
import StdWindow from './StdWindow';
import { useGameStore } from '../../store/gameStore';
import { TEXT_SPEED_MS } from '../../lib/gameSettings';
import { messageWindowStyle } from '../../lib/hudCustom';
import type { MessageWindowStyle } from '../../lib/hudCustom';
import { isConfirmKey } from '../../lib/buttonMode';
import { isYesKey, isNoKey } from '../../lib/yesNoKeys';
import { getDayNightMenuVariant, getWorldMenuVariant } from '../../lib/dayNightMenuVariants';
import { useMenuSkin, menuSkinVars, menuSkinPanelShadow } from '../../lib/menuSkins';
import type { DialoguePresentationMode } from '../../lib/personaDialogue';
import { PERSONA_LETTERBOX_PX } from '../../lib/personaDialogue';
import type { HumanSlot } from '../../lib/humanSheets';
import { cellPos } from '../../lib/humanSheets';
import { playCue } from '../../lib/soundCues';

/**
 * DialogueBox — game-flow v4 dialogue system (field_message_box.c
 * structure only: NORMAL message box, one message at a time, continue
 * arrow; AUTO_SCROLL / HIDDEN are not used here).
 *
 * Rules, v4 spec:
 * - Bottom, full width (within safe margins), over the world canvas.
 * - 2 lines max per page: a long line is split at word boundaries
 *   into pages of at most ~85 characters, so no text is ever hidden
 *   by clamping. Empty lines are dropped (starter NPC dialogues carry
 *   a trailing empty line; dropping it is not a content change).
 * - Typewriter print: characters reveal over time; pressing advance
 *   while typing finishes the page instantly, pressing again moves on.
 * - Continue arrow (▼) while more pages remain; on the last page the
 *   arrow is hidden and advance completes the dialogue — unless this
 *   is a choice dialogue, in which case YES / NO buttons appear
 *   instead and advance does nothing (the player must choose).
 * - Portrait on the left: the speaker's human slot when it has art,
 *   otherwise HumanPortrait's silhouette placeholder — never emoji,
 *   never a text-only floating box. Speakers with no sheet yet
 *   (Aeon, Mochiko, Hex, Mom) therefore show the silhouette, which
 *   is the spec's placeholder, not a bug.
 * - Keyboard: Enter / Space advance (same as click / A button via
 *   registerAdvance). The caller must NOT also advance on those keys
 *   while this box is mounted, or a press would advance twice.
 *
 * Persona presentation (Tier 1, presentation only — see
 * src/lib/personaDialogue.ts): when the caller explicitly passes
 * presentationMode="persona", the box renders letterbox-style top /
 * bottom bars, a larger speaker portrait, and a gold accent emphasis
 * under the speaker name — framing only. Text, paging, typewriter,
 * choice behaviour, skins, and fonts are unchanged, and the default
 * path (presentationMode omitted or "default") renders exactly as
 * before. The bars live inside this component, so when the scene
 * ends and the box unmounts, the framing reverts with it.
 */
export function chunkDialogueLines(lines: string[]): string[] {
  const pages: string[] = [];
  for (const raw of lines || []) {
    const line = (raw || '').trim();
    if (!line) continue;
    if (line.length <= 85) { pages.push(line); continue; }
    const words = line.split(/\s+/);
    let cur = '';
    for (const w of words) {
      if (!cur) { cur = w; continue; }
      if ((cur + ' ' + w).length > 85) { pages.push(cur); cur = w; }
      else cur += ' ' + w;
    }
    if (cur) pages.push(cur);
  }
  return pages.length > 0 ? pages : ['...'];
}

export default function DialogueBox({ lines, speakerName, speakerSlot, choice, options, presentationMode = 'default', onComplete, onChoice, onOption, registerAdvance }: {
  lines: string[];
  speakerName?: string;
  speakerSlot?: HumanSlot | null;
  /** When set, YES/NO buttons appear on the last page instead of advancing. */
  choice?: boolean;
  /** When set, a multi-choice list appears on the last page instead of advancing (Pokemon multichoice). Pass options OR choice, never both. */
  options?: string[];
  onOption?: (index: number) => void;
  /**
   * Presentation framing. 'default' (the default) = the existing look,
   * untouched. 'persona' = Tier 1 persona-style framing (letterbox
   * bars, larger portrait, name emphasis) — presentation only, and
   * only a caller that explicitly selects it may pass it. Callers
   * must NOT pass 'persona' for speakers outside the Tier 1 list in
   * src/lib/personaDialogue.ts.
   */
  presentationMode?: DialoguePresentationMode;
  onComplete: () => void;
  onChoice?: (yes: boolean) => void;
  registerAdvance?: (fn: (() => void) | null) => void;
}) {
  const isPersona = presentationMode === 'persona';
  const pages = useMemo(() => chunkDialogueLines(lines), [lines]);
  const [pageIdx, setPageIdx] = useState(0);
  // v5.1: reset paging when the dialogue CONTENT changes. Before
  // v5.1 pageIdx persisted across dialogues while the box stayed
  // mounted (screen stays "dialog" when handleChoice replaces the
  // choice dialogue with the gift dialogue), so the gift dialogue
  // started at page 1 and its first line ("You chose your
  // partner!") was never shown in the v5 playtest. Resetting on
  // content (not array identity) avoids resetting on every render.
  const pagesKey = pages.join('\n');
  const optionsKey = (options || []).join('\n');
  useEffect(() => { setPageIdx(0); setShown(0); setChoiceIdx(0); }, [pagesKey, optionsKey]);
  const [shown, setShown] = useState(0);
  const [choiceIdx, setChoiceIdx] = useState(0);
  const choiceIdxRef = React.useRef(0);
  choiceIdxRef.current = choiceIdx;
  // Settings wiring: TEXT SPEED row controls this interval.
  // MID 18ms is the pre-existing interval, kept exactly.
  const textSpeed = useGameStore(s => s.settings.textSpeed);
  // BUTTON MODE: 'l' copies A (Enter / Space) when L_EQUALS_A —
  // buttonMode.ts. LR shoulders have no list to flip in a message
  // box, so they do nothing here (NEED, labelled in buttonMode.ts).
  const buttonMode = useGameStore(s => s.settings.buttonMode);
  const typeInterval = TEXT_SPEED_MS[textSpeed] ?? 18;
  // Batch A: message window style + border opacity / shadow rows.
  const hudSettings = useGameStore(s => s.settings);
  // Y2K skin wiring (skins PR #151 dialogue presets via menuSkins.ts):
  // null = default look, untouched. When set, the box restyles via
  // menuSkins.css (fill/border/text); placement, 2-lines-per-page,
  // typewriter and choice behaviour are unchanged, and the Batch B
  // radius row still wins on radius (it already equals the preset
  // 14px). Dialogue font/logo rules are untouched.
  const skin = useMenuSkin('dialogue');
  const msgStyle = messageWindowStyle(hudSettings.hudMessageStyle as MessageWindowStyle, hudSettings.panelOpacity || 100);
  // Day/night variants wiring (spec, stacked on PR #153): the
  // dialogue row changes panel / accent / text / tint, with NO
  // sky gradient over the world. The panel background itself is
  // the Batch A message-window style above and is NOT overridden
  // here — only the frame accent is wired, via StdWindow's accent
  // prop (border colour only). No label, margin, font, or cursor
  // change; the box sits over game art, which is never repainted.
  // S1 TAIL: dialogue reads the world clock when the save is
  // anchored; unanchored saves fall back to the device-clock
  // variant, exactly as before (the engine anchors on its first tick).
  const worldClockAnchor = useGameStore(s => s.worldClock);
  const dnVariant = worldClockAnchor
    ? (getWorldMenuVariant(worldClockAnchor) ?? getDayNightMenuVariant())
    : getDayNightMenuVariant();
  const page = pages[Math.min(pageIdx, pages.length - 1)];
  const typingDone = shown >= page.length;
  const isLast = pageIdx >= pages.length - 1;
  const stateRef = useRef({ pageIdx, shown, typingDone, isLast });
  stateRef.current = { pageIdx, shown, typingDone, isLast };

  // Typewriter: reveal ~1 char per typeInterval, where typeInterval
  // is the Settings TEXT SPEED row (SLOW 45 / MID 18 / FAST 6 ms).
  // Sound (2026-10-29): the dialogue-talk blip fires on every second
  // revealed character — the typewriter's voice (Gen 4 names the
  // class: SEQ_SE_DP_TALK2; pitch/duty measured from Gen 2's text
  // sound). Advance presses themselves stay silent, as in the
  // source: the blip stopping IS the feedback that the page is done.
  const blipCountRef = useRef(0);
  useEffect(() => {
    setShown(0);
    blipCountRef.current = 0;
    if (page.length === 0) return;
    const iv = setInterval(() => {
      blipCountRef.current += 1;
      if (blipCountRef.current <= page.length && blipCountRef.current % 2 === 0) {
        playCue('dialog.blip');
      }
      setShown(s => {
        if (s >= page.length) { clearInterval(iv); return s; }
        return s + 1;
      });
    }, typeInterval);
    return () => clearInterval(iv);
  }, [page, pageIdx, typeInterval]);

  // YES/NO answers speak the decision classes: YES = confirm,
  // NO = cancel, from keys and buttons alike (one choke point).
  const choose = React.useCallback((yes: boolean) => {
    playCue(yes ? 'ui.confirm' : 'ui.cancel');
    onChoice?.(yes);
  }, [onChoice]);

  // Multi-choice answers (step i, Ink): same confirm cue as YES.
  const pickOption = React.useCallback((index: number) => {
    playCue('ui.confirm');
    onOption?.(index);
  }, [onOption]);

  const advance = React.useCallback(() => {
    const st = stateRef.current;
    if (!st.typingDone) { setShown(page.length); return; }
    if (!st.isLast) { setPageIdx(i => i + 1); return; }
    if (choice) return; // must click YES / NO
    if (options && options.length > 0) return; // must pick an option
    onComplete();
  }, [choice, onComplete, page.length]);

  useEffect(() => {
    if (registerAdvance) {
      registerAdvance(advance);
      return () => registerAdvance(null);
    }
  }, [advance, registerAdvance]);

  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      // Held confirm must fire once: repeats would page through
      // dialogue unread and answer YES/multichoice by default
      // (repeat audit 2026-12-13, #551 shape).
      if (e.repeat) return;
      // v5.2: a choice dialogue must be keyboard-selectable too.
      // Before v5.2 Enter/Space called advance(), which returns
      // early for choice dialogues ("must click YES / NO"), so
      // keyboard users could not answer YES/NO at all — part of
      // the v5.1 playtest blocker (the other part was the A/B
      // cluster covering the YES/NO buttons; see WorldEngine).
      // Y/N now answer directly; Enter/Space are left alone for
      // choice dialogues so a focused YES/NO button can activate.
      if (options && options.length > 0 && onOption) {
        // Ink multichoice (step i): vertical option list on the last
        // page. Arrow keys / W/S move the cursor, A/Enter/Space picks
        // the highlighted option. No cancel key: an Ink choice must
        // be answered, exactly like the decomps' multichoice.
        if (stateRef.current.isLast && stateRef.current.typingDone) {
          if (e.key === 'ArrowUp' || e.key === 'w') { e.preventDefault(); setChoiceIdx(i => (i - 1 + options.length) % options.length); return; }
          if (e.key === 'ArrowDown' || e.key === 's') { e.preventDefault(); setChoiceIdx(i => (i + 1) % options.length); return; }
          if (isConfirmKey(e, buttonMode)) { e.preventDefault(); pickOption(choiceIdxRef.current); return; }
        }
        if (!stateRef.current.isLast && isConfirmKey(e, buttonMode)) {
          e.preventDefault();
          advance();
        }
        return;
      }
      if (choice && onChoice) {
        // M1 (2026-10-29): Pokemon-style YES/NO cursor on the last
        // page. Arrow keys / WASD move the cursor, A/Enter/Space
        // picks the highlighted answer (YES by default, as in the
        // decomps' YesNo menu), B/Escape/Backspace answers NO.
        // Answers go through choose() so the sound cues fire.
        if (stateRef.current.isLast && stateRef.current.typingDone) {
          if (['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','w','s','a','d'].includes(e.key)) { e.preventDefault(); setChoiceIdx(i => 1 - i); return; }
          if (isConfirmKey(e, buttonMode)) { e.preventDefault(); choose(choiceIdxRef.current === 0); return; }
          if (e.key === 'Escape' || e.key === 'Backspace' || e.key === 'x' || e.key === 'X') { e.preventDefault(); choose(false); return; }
        }
        if (isYesKey(e)) { choose(true); return; }
        if (isNoKey(e)) { choose(false); return; }
        // Sequence build (2026-10-28): before this, the early return
        // below swallowed Enter/Space on EVERY page of a choice
        // dialogue, so a keyboard player could never read past page
        // 1 before answering — the starter choice ("Razorgater! …"
        // / "Are you sure …?") could only be answered blind from
        // page 1, or paged by mouse. Enter/Space now page forward
        // exactly like a non-choice dialogue until the last page;
        // on the last page they still do nothing (advance() itself
        // no-ops there for choice dialogues), so a focused YES/NO
        // button keeps its native activation and Y/N keep working
        // from any page.
        if (!stateRef.current.isLast && isConfirmKey(e, buttonMode)) {
          e.preventDefault();
          advance();
        }
        return;
      }
      if (isConfirmKey(e, buttonMode)) {
        e.preventDefault();
        advance();
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, [advance, choice, onChoice, options, onOption, buttonMode]);

  // NOTE: data-menu-skin lives on this wrapper, not on StdWindow
  // itself (StdWindow does not forward data attributes): the CSS
  // rules are descendant selectors, so the wrapper still skins the
  // box. The wrapper is unpositioned, so the box's absolute
  // placement resolves exactly as before.
  return (
    <>
    {/* Tier 1 persona framing: letterbox-style bars over the world
        canvas, under the box (z 40 < box z 50), pointer-transparent
        so taps / controls pass through. Rendered ONLY when the scene
        explicitly selected persona mode; the default path renders no
        bars at all. */}
    {isPersona && (
      <>
        <div aria-hidden="true" style={{ position: 'absolute', left: 0, right: 0, top: 0, height: PERSONA_LETTERBOX_PX, background: '#000000', zIndex: 40, pointerEvents: 'none' }} />
        <div aria-hidden="true" style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: PERSONA_LETTERBOX_PX, background: '#000000', zIndex: 40, pointerEvents: 'none' }} />
      </>
    )}
    <div data-menu-skin={skin?.id} style={menuSkinVars(skin)}>
    <StdWindow
      accent={dnVariant.vars['--menu-daynight-accent']}
      style={{
        position: 'absolute', left: '0.75rem', right: '0.75rem', zIndex: 50,
        // Playtest 2026-12-12: on a 1920px desktop the message
        // window stretched the full ~1896px for two lines of text.
        // The Pokemon message window spans its (handheld) screen;
        // on a wide display the same window is capped and centred
        // so line length stays readable. Below the cap (phone,
        // small windows) nothing changes: left/right insets still
        // govern, and auto margins only absorb the excess.
        maxWidth: '880px', marginLeft: 'auto', marginRight: 'auto',
        padding: '16px', cursor: 'pointer',
        // Persona framing sits the box above the bottom letterbox
        // bar; the default bottom is unchanged.
        bottom: isPersona
          ? `max(calc(${PERSONA_LETTERBOX_PX}px + 1rem), calc(${PERSONA_LETTERBOX_PX}px + env(safe-area-inset-bottom)))`
          : 'max(1rem, env(safe-area-inset-bottom))',
        ...msgStyle,
        // Batch B radius row wins on DialogueBox only (its dedicated
        // row claims DialogueBox radius via this var); Batch A style
        // background / shadow / opacity above still apply, and Batch A
        // radii still apply fully on BattleView's message panel.
        borderRadius: 'var(--menu-dialogue-radius, 14px)',
        boxShadow: skin
          ? menuSkinPanelShadow(skin)
          : (hudSettings.panelShadow
            ? '0 10px 30px rgba(0,0,0,0.65)'
            : msgStyle.boxShadow),
      }}
      onClick={advance}
    >
      <div className="flex gap-3 items-start">
        {speakerSlot && (
          <div className="shrink-0">
            <HumanPortrait slot={speakerSlot} view="front" size={isPersona ? 96 : 56} cell={speakerSlot.portraitCell != null ? cellPos(speakerSlot.portraitCell) : undefined} />
          </div>
        )}
        <div className="flex-1 min-w-0">
          {speakerName && (
            <div className="text-teal-300 text-xs font-bold tracking-widest mb-2 uppercase" style={{ fontFamily: 'var(--small-font, "Trebuchet MS", sans-serif)', letterSpacing: isPersona ? '0.18em' : undefined }}>{speakerName}</div>
          )}
          {/* Persona emphasis: a gold accent rule under the speaker
              name (StdWindow palette gold #fbbf24, repo's own accent).
              Name text itself is unchanged; no nameplate work here. */}
          {isPersona && speakerName && (
            <div aria-hidden="true" style={{ width: 48, height: 3, background: '#fbbf24', marginTop: -4, marginBottom: 8 }} />
          )}
          {/* Dialogue text uses the DIALOGUE FONT placement
              (--dialogue-font, readable default Pokemon Base since
              Mars 2026-10-26); the speaker name above uses the
              MAIN FONT via the body stack. Text layers, Pokemon
              style (fg/bg/shadow): white fg on the dark box (bg),
              shadow offset — the DS message font is 11 wide x 16
              tall with a shadow palette entry. Effective shadow:
              the Settings TEXT SHADOW toggle, default ON since
              Mars 2026-10-26, gives '0 2px 0 rgba(0,0,0,0.6)' via
              applyMenuCustom; the 1px fallback below only fires
              when --menu-text-shadow is unset. */}
          <div className="text-white text-base leading-relaxed min-h-[3rem] whitespace-pre-wrap" style={{ fontFamily: 'var(--dialogue-font, "Trebuchet MS", "Segoe UI", system-ui, sans-serif)', fontSize: 'var(--menu-text-size, 16px)', lineHeight: 'var(--menu-line-height, 1.625)', color: skin ? skin.text.label : 'var(--menu-text-color, #ffffff)', textShadow: 'var(--menu-text-shadow, 1px 1px 0 rgba(0,0,0,0.7))' }}>
            {page.slice(0, shown)}
          </div>
          {!isLast && typingDone && (
            <div className="text-teal-300 text-xs text-right mt-2 animate-pulse">▼</div>
          )}
          {isLast && typingDone && !choice && !(options && options.length > 0) && (
            <div className="text-teal-300 text-xs text-right mt-2 animate-pulse">▼</div>
          )}
          {isLast && typingDone && choice && onChoice && (
            <div className="flex gap-3 mt-3 justify-end">
              <button onMouseEnter={() => setChoiceIdx(0)} onClick={(e) => { e.stopPropagation(); choose(true); }} className={`game-button px-6 py-2 font-bold min-h-[48px] ${choiceIdx === 0 ? 'ring-2 ring-yellow-300' : ''}`}>{choiceIdx === 0 ? '► ' : ''}YES</button>
              <button onMouseEnter={() => setChoiceIdx(1)} onClick={(e) => { e.stopPropagation(); choose(false); }} className={`game-button px-6 py-2 font-bold min-h-[48px] ${choiceIdx === 1 ? 'ring-2 ring-yellow-300' : ''}`}>{choiceIdx === 1 ? '► ' : ''}NO</button>
            </div>
          )}
          {isLast && typingDone && options && options.length > 0 && onOption && (
            <div className="flex flex-col gap-2 mt-3">
              {options.map((opt, i) => (
                <button key={i} onMouseEnter={() => setChoiceIdx(i)} onClick={(e) => { e.stopPropagation(); pickOption(i); }} className={`game-button px-4 py-2 font-bold min-h-[48px] text-left ${choiceIdx === i ? 'ring-2 ring-yellow-300' : ''}`}>{choiceIdx === i ? '► ' : ''}{opt}</button>
              ))}
            </div>
          )}
        </div>
      </div>
    </StdWindow>
    </div>
    </>
  );
}
