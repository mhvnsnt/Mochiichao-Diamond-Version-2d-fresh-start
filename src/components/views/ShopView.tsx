import React, { useEffect, useRef, useState } from 'react';
import { playCue } from '../../lib/soundCues';
import { useGameStore } from '../../store/gameStore';
import { DATA_CARD_COST, DATA_CARD_ID } from '../../lib/monster-tamer-systems';
import { ITEM_ICONS } from '../../lib/uiArt';
import { MenuHelpLine } from '../game/MenuList';
import { useMenuLayout, cssAlignment } from '../../lib/menuLayoutLive';
import { sellPrice } from '../../lib/playableWiring';
import { shopBuyPrice } from '../../lib/shopPricing';
import { applyMusic } from '../../lib/musicPlacement';
import { recordFor, displayFor, isIdentified } from '../../lib/itemMeaning';
import { isYesKey, isNoKey } from '../../lib/yesNoKeys';

/**
 * Shop, v2 structure (shop.c, structure/rules only, no Pokemon code,
 * art, text, or names copied): Buy / Sell / Quit FIRST, not a direct
 * item list. Buy list rows = icon + name + price, cursor at the row,
 * scroll arrows when the list scrolls, description + icon for the
 * selected item, confirm window BEFORE money is taken, then back to
 * the item list (NOT back to the world). CR is the money, same flow.
 * Items and prices are the existing ShopView items only — nothing new.
 * Audit-plan: ALL shop prices here are PLACEHOLDER prices, NOT
 * Mars canon, until Mars sets the CR economy (starting wallet is
 * 1000 CR in gameStore, verified in this PR; trainer rewards must
 * be checked against that same economy in the same PR — reward
 * numbers were NOT changed here, they have no source either).
 * Tiers are kept (capture low, 50-HP heal mid, 50% revive high);
 * no CR exchange rate is invented. The placeholder status is
 * stated in the buy screen itself, not only in this comment.
 */
const SHOP_ITEMS = [
  { id: 'luigi_cube', name: 'Luigi Cube', cost: 250, desc: 'A sketchy syndicate-brand capture device. (Placeholder price — not Mars canon.)' },
  { id: 'mend_patch', name: 'Mend Patch', cost: 150, desc: 'Restores 50 HP. (Placeholder price — not Mars canon.)' },
  { id: 'revive_core', name: 'Revive Core', cost: 500, desc: 'Reboots a fainted Mochiichao to 50% capacity. (Placeholder price — not Mars canon.)' },
  { id: DATA_CARD_ID, name: 'Data Card', cost: DATA_CARD_COST, desc: 'Stores a captured creature\u2019s data. Swap it at the PC. (Placeholder price — not Mars canon.)' },
];

function ItemIcon({ id }: { id: string }) {
  const slot = ITEM_ICONS[id];
  if (slot?.assetUrl) return <img src={slot.assetUrl} alt="" className="w-8 h-8 shrink-0" />;
  return <span className="w-8 h-8 shrink-0 flex items-center justify-center bg-white/10 rounded text-xs font-bold text-slate-200">{id.slice(0, 1).toUpperCase()}</span>;
}

export default function ShopView({ onBack }: { onBack: () => void }) {
  // Menu-layout live wiring: every gen's shop is a single-column
  // list, so the visible catalogue effect here is the editor's
  // alignment + row spacing, not a different arrangement family.
  // Prices, order, stock and confirm flow are unchanged. Quantity
  // selector is stored by the editor but NOT live (new UI, flagged).
  const shopMenuLayout = useMenuLayout('shop');
  const shopListStyle: React.CSSProperties = {
    ...(shopMenuLayout.overrides.rowSpacing ? { gap: `${shopMenuLayout.overrides.rowSpacing}px` } : {}),
    ...(cssAlignment(shopMenuLayout.overrides.alignment) ? { textAlign: cssAlignment(shopMenuLayout.overrides.alignment) } : {}),
  };
  const wallet = useGameStore(s => s.wallet);
  const inventory = useGameStore(s => s.inventory);
  const buyItem = useGameStore(s => s.buyItem);
  const useItem = useGameStore(s => s.useItem);
  const gainWallet = useGameStore(s => s.gainWallet);
  // INFINITE MONEY cheat (Settings > Cheat Codes): while the toggle
  // is on, affordability never blocks a purchase — buyItem already
  // grants without deducting; this read keeps the button honest.
  const infiniteMoney = useGameStore(s => s.infiniteMoney);
  // Honor P1 (List 28): buy prices derive from the deed ledger at
  // render through lib/shopPricing — the player simply sees the
  // adjusted price; no standing is ever displayed (RDR2 grammar).
  // An empty ledger leaves every price at its catalogue value.
  const deedLedger = useGameStore(s => s.deedLedger);
  const bandPrice = (cost: number) => shopBuyPrice(cost, deedLedger);
  const [mode, setMode] = useState<'menu' | 'buy' | 'sell'>('menu');
  const [menuCursor, setMenuCursor] = useState(0);
  // Selection changes on click / keyboard focus ONLY. Hover selection
  // was removed after the 2026-10-27 live playtest: moving the mouse
  // down to the Buy button crossed intervening rows, and the last
  // row's hover fired first, so Buy confirmed Data Card instead of
  // the selected Revive Core / Mend Patch. No price, order, or
  // confirm behaviour changes.
  const [selected, setSelected] = useState(0);
  const [confirm, setConfirm] = useState<{ kind: 'buy' | 'sell'; id: string; name: string; price: number } | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const [canUp, setCanUp] = useState(false);
  const [canDown, setCanDown] = useState(false);
  const listRef = useRef<HTMLDivElement>(null);

  const updateArrows = () => {
    const el = listRef.current;
    if (!el) return;
    setCanUp(el.scrollTop > 0);
    setCanDown(el.scrollTop + el.clientHeight < el.scrollHeight - 1);
  };

  // Item meaning S-IM1: the sell list also reads the item
  // REGISTRY — an identified item with a registry sell price (the
  // Scrap Core is the first) can be sold even though the Kiosk
  // never stocks it. Unidentified finds cannot be sold: a
  // question is not currency.
  const identifiedItems = useGameStore(s => s.identifiedItems);
  const registrySellable = Object.entries(inventory)
    .filter(([id, count]) => count > 0 && !SHOP_ITEMS.some(i => i.id === id))
    .flatMap(([id, count]) => {
      const rec = recordFor(id);
      if (!rec || rec.price.sell == null || !isIdentified(id, identifiedItems)) return [];
      const disp = displayFor(id, identifiedItems);
      return [{ id, name: disp?.name ?? rec.displayName, cost: rec.price.buy ?? 0, desc: disp?.desc ?? rec.desc, count, sellPrice: rec.price.sell }];
    });
  const sellable = [
    ...SHOP_ITEMS
      .map(item => ({ ...item, count: inventory[item.id] || 0, sellPrice: sellPrice(item.cost, 1) }))
      .filter(item => item.count > 0),
    ...registrySellable,
  ];
  const buySelected = SHOP_ITEMS[Math.min(selected, SHOP_ITEMS.length - 1)];
  const sellSelected = sellable[Math.min(selected, Math.max(0, sellable.length - 1))];

  // Sound-full-coverage: the shop is a place with its own music
  // (MUS_POKE_MART's slot). This view unmounts the world engine, so
  // it applies the shop placement on mount; leaving remounts
  // WorldEngine, whose placement effect restores the field track.
  useEffect(() => { applyMusic({ screen: 'shop', mapId: '', battleKind: null }); }, []);

  // Audit-plan Y/N scope: YES/NO key handling must cover ALL
  // yes/no prompts, not only DialogueBox choices and Bag Toss.
  // Shop buy/sell confirm: Y confirms, N cancels. Wording and
  // behaviour are otherwise unchanged.
  useEffect(() => {
    if (!confirm) return;
    const handler = (e: KeyboardEvent) => {
      if (e.repeat) return; // held Y/N must not answer twice (repeat audit 2026-12-13)
      if (isYesKey(e)) doConfirm();
      else if (isNoKey(e)) { playCue('ui.cancel'); setConfirm(null); }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [confirm]);

  // Keyboard cursor (Pokemon mart shape, same as Dex #486 / Team
  // #487 / Bag #488): ArrowUp/ArrowDown and W/S move the item
  // cursor through the buy/sell list with wrap; the detail panel
  // follows because it already reads `selected`. Held off while
  // the buy/sell confirm is open, so that prompt keeps its Y/N
  // keys. Click/focus selection is unchanged; hover still never
  // selects (2026-10-27 playtest note above).
  const shopListLength = mode === 'buy' ? SHOP_ITEMS.length : mode === 'sell' ? sellable.length : 0;
  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      // B from buy/sell returns to the Buy/Sell/Quit menu (Pokemon
      // mart shape), not straight out of the shop. Capture phase +
      // stopPropagation so App's pause back-out does not also fire.
      // In menu mode Escape/X falls through to App (back to pause,
      // the Quit equivalent). Confirm open: Y/N keys own the prompt.
      if ((e.key === 'Escape' || e.key === 'x' || e.key === 'X') && mode !== 'menu' && !confirm) {
        e.preventDefault(); e.stopPropagation();
        playCue('ui.cancel'); setMode('menu');
        return;
      }
      if (confirm) return;
      const down = e.key === 'ArrowDown' || e.key === 's' || e.key === 'S';
      const up = e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W';
      // Buy/Sell/Quit menu cursor: arrows/W/S cycle the three rows,
      // Enter/Space/Z confirms the row under the cursor.
      if (mode === 'menu') {
        // Stop propagation: this handler is capture-phase, and the
        // confirm key that activates Quit must not leak into the
        // pause/world handlers that mount on the way back out
        // (playtest 2026-12-12: Quit by Enter/Z left a black screen,
        // while Escape out of the menu worked).
        if (down || up) {
          e.preventDefault(); e.stopPropagation();
          const next = (menuCursor + (down ? 1 : -1) + 3) % 3;
          if (next !== menuCursor) playCue('ui.cursor');
          setMenuCursor(next);
        } else if (!e.repeat && (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z')) { // held confirm once (repeat audit 2026-12-13)
          e.preventDefault(); e.stopPropagation();
          if (menuCursor === 2) { playCue('ui.cancel'); onBack(); }
          else { playCue('ui.confirm'); setMode(menuCursor === 0 ? 'buy' : 'sell'); setSelected(0); }
        }
        return;
      }
      // A on the item (Pokemon mart shape): Enter/Space/Z opens
      // the same buy/sell confirm the Buy/Sell button opens, for
      // the row under the cursor. Previously the list cursor moved
      // by keyboard but confirming was mouse-only. Buy keeps the
      // button's affordability guard (error cue, no confirm); an
      // empty sell list does nothing. Capture + stopPropagation so
      // a focused row button does not also fire.
      if (!e.repeat && (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z')) {
        e.preventDefault(); e.stopPropagation();
        if (mode === 'buy') {
          const price = bandPrice(buySelected.cost);
          if (!infiniteMoney && wallet < price) { playCue('ui.error'); return; }
          playCue('ui.confirm');
          setConfirm({ kind: 'buy', id: buySelected.id, name: buySelected.name, price });
        } else if (sellSelected) {
          playCue('ui.confirm');
          setConfirm({ kind: 'sell', id: sellSelected.id, name: sellSelected.name, price: sellSelected.sellPrice });
        }
        return;
      }
      if (!down && !up) return;
      if (shopListLength === 0) return;
      e.preventDefault();
      const pos = Math.min(selected, shopListLength - 1);
      const next = (pos + (down ? 1 : -1) + shopListLength) % shopListLength;
      if (next !== selected) playCue('ui.cursor');
      setSelected(next);
      requestAnimationFrame(() => {
        document.querySelector(`[data-shop-idx="${next}"]`)?.scrollIntoView({ block: 'nearest' });
      });
    };
    window.addEventListener('keydown', handler, true);
    return () => window.removeEventListener('keydown', handler, true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected, confirm, mode, shopListLength, menuCursor, buySelected, sellSelected, wallet, infiniteMoney, deedLedger]);

  const doConfirm = () => {
    if (!confirm) return;
    // Sound (2026-10-29): a completed transaction rings the
    // register (measured SE_SHOP); a refused one speaks the error
    // class. Both keys (Y) and the Yes button arrive here.
    if (confirm.kind === 'buy') {
      if (buyItem(confirm.id, confirm.price)) { playCue('shop.register'); setMessage(`Bought ${confirm.name}!`); }
      else { playCue('ui.error'); setMessage('Not enough Credits for that one.'); }
    } else {
      if (useItem(confirm.id)) { playCue('shop.register'); gainWallet(confirm.price); setMessage(`Sold ${confirm.name} for ${confirm.price} CR.`); }
      else { playCue('ui.error'); setMessage(`No ${confirm.name} to sell.`); }
    }
    setConfirm(null);
    // Back to the item list, NOT back to the world.
    setSelected(0);
  };

  // Shop Y2K skin ONLY (per-menu skins 3/8): .shop-y2k (index.css) gives
  // this screen the Y2K skin — glossy yellow gradient, white border,
  // glow, star/heart accents. Buy/Sell/Quit order, stock, prices,
  // wording, item order, inputs, and behaviour are unchanged; the
  // sparkles below are decorative (aria-hidden, non-interactive)
  // and sit in the screen's padding corners.
  return (
    <div className="shop-y2k game-screen flex flex-col p-4 sm:p-6 overflow-hidden bg-[#0b1526]" data-menu-layout={shopMenuLayout.entryId}>
      <span aria-hidden="true" className="pointer-events-none select-none absolute top-2 left-3 text-yellow-200 text-lg">✦</span>
      <span aria-hidden="true" className="pointer-events-none select-none absolute top-2 right-3 text-amber-300 text-lg">♥</span>
      <span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 left-3 text-yellow-300 text-base">★</span>
      <span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 right-3 text-amber-200 text-base">✦</span>
      <div className="flex justify-between items-end mb-4 shrink-0">
        <div>
          <h2 className="game-title text-2xl">Syndicate Kiosk</h2>
          <p className="text-sm text-slate-400">No returns, no refunds. — Luigi</p>
        </div>
        <div className="game-panel px-4 py-2 text-yellow-300 font-bold shrink-0">{wallet} CR</div>
      </div>

      {message && <div className="game-panel px-4 py-2 mb-4 text-white shrink-0" role="status">{message}</div>}

      {mode === 'menu' && (
        <div className="flex flex-col gap-3 max-w-md">
          <button onClick={() => { playCue('ui.confirm'); setMenuCursor(0); setMode('buy'); setSelected(0); }} className={`game-button px-4 py-3 text-left font-bold min-h-[48px] ${menuCursor === 0 ? 'ring-2 ring-yellow-300' : ''}`}>► Buy</button>
          <button onClick={() => { playCue('ui.confirm'); setMenuCursor(1); setMode('sell'); setSelected(0); }} className={`game-button px-4 py-3 text-left font-bold min-h-[48px] ${menuCursor === 1 ? 'ring-2 ring-yellow-300' : ''}`}>► Sell</button>
          <button onClick={() => { playCue('ui.cancel'); onBack(); }} className={`game-button px-4 py-3 text-left font-bold min-h-[48px] ${menuCursor === 2 ? 'ring-2 ring-yellow-300' : ''}`}>► Quit</button>
          <MenuHelpLine text="Buy items, sell items from your bag, or leave the shop." />
        </div>
      )}

      {mode === 'buy' && (
        <div className="flex flex-col flex-1 min-h-0">
          <div className="flex gap-2 mb-3 shrink-0">
            <button onClick={() => { playCue('ui.cancel'); setMode('menu'); }} className="game-button px-3 py-2 text-sm min-h-[48px]">◄ Back to Buy / Sell / Quit</button>
          </div>
          <p className="text-xs text-slate-400 mb-3 shrink-0">Shop prices are placeholders until Mars sets the CR economy — not canon. Tiers only: capture low, 50-HP heal mid, 50% revive high.</p>
          {canUp && <div className="text-center text-slate-300 text-sm shrink-0" aria-hidden="true">▲</div>}
          <div ref={listRef} onScroll={updateArrows} className="flex-1 overflow-y-auto flex flex-col gap-2 pr-1" style={shopListStyle}>
            {SHOP_ITEMS.map((item, i) => (
              <button
                key={item.id}
                data-shop-idx={i}
                onClick={() => { if (i !== selected) playCue('ui.cursor'); setSelected(i); }}
                onFocus={() => setSelected(i)}
                className={`game-panel p-3 flex items-center gap-3 text-left min-h-[48px] ${i === selected ? 'ring-2 ring-yellow-300' : 'opacity-80'}`}
              >
                <ItemIcon id={item.id} />
                <span className="flex-1 font-bold text-white">{i === selected ? '► ' : ''}{item.name}</span>
                <span className="text-sm font-bold text-yellow-300 shrink-0">{bandPrice(item.cost)} CR</span>
              </button>
            ))}
          </div>
          {canDown && <div className="text-center text-slate-300 text-sm shrink-0" aria-hidden="true">▼</div>}
          <div className="game-panel p-4 mt-3 shrink-0 flex items-center gap-3">
            <ItemIcon id={buySelected.id} />
            <div className="flex-1 min-w-0">
              <div className="font-bold text-white">{buySelected.name} — {bandPrice(buySelected.cost)} CR</div>
              <div className="text-sm text-slate-400">{buySelected.desc}</div>
              {/* Uncapped stacks (Mars 2026-10-27): no 99 / 999 cap. buyItem already increments without a cap check; this line states it. */}
              <div className="text-sm text-slate-400">In bag: {inventory[buySelected.id] || 0} — stacks are unlimited.</div>
            </div>
            <button
              onClick={() => { playCue('ui.confirm'); setConfirm({ kind: 'buy', id: buySelected.id, name: buySelected.name, price: bandPrice(buySelected.cost) }); }}
              disabled={!infiniteMoney && wallet < bandPrice(buySelected.cost)}
              className="game-button px-3 py-2 text-sm disabled:opacity-40 min-h-[48px] shrink-0"
            >
              Buy
            </button>
          </div>
        </div>
      )}

      {mode === 'sell' && (
        <div className="flex flex-col flex-1 min-h-0">
          <div className="flex gap-2 mb-3 shrink-0">
            <button onClick={() => { playCue('ui.cancel'); setMode('menu'); }} className="game-button px-3 py-2 text-sm min-h-[48px]">◄ Back to Buy / Sell / Quit</button>
          </div>
          {sellable.length === 0 ? (
            <div className="game-panel p-6 text-center text-slate-300">Nothing to sell — your bag is empty.</div>
          ) : (
            <>
              <div className="flex-1 overflow-y-auto flex flex-col gap-2 pr-1" style={shopListStyle}>
                {sellable.map((item, i) => (
                  <button
                    key={item.id}
                    data-shop-idx={i}
                    onClick={() => { if (i !== selected) playCue('ui.cursor'); setSelected(i); }}
                    onFocus={() => setSelected(i)}
                    className={`game-panel p-3 flex items-center gap-3 text-left min-h-[48px] ${i === selected ? 'ring-2 ring-yellow-300' : 'opacity-80'}`}
                  >
                    <ItemIcon id={item.id} />
                    <span className="flex-1 font-bold text-white">{i === selected ? '► ' : ''}{item.name} ×{item.count}</span>
                    <span className="text-sm font-bold text-yellow-300 shrink-0">{item.sellPrice} CR</span>
                  </button>
                ))}
              </div>
              {sellSelected && (
                <div className="game-panel p-4 mt-3 shrink-0 flex items-center gap-3">
                  <ItemIcon id={sellSelected.id} />
                  <div className="flex-1 min-w-0">
                    <div className="font-bold text-white">{sellSelected.name} — sell for {sellSelected.sellPrice} CR</div>
                    <div className="text-sm text-slate-400">{sellSelected.desc}</div>
                  </div>
                  <button
                    onClick={() => { playCue('ui.confirm'); setConfirm({ kind: 'sell', id: sellSelected.id, name: sellSelected.name, price: sellSelected.sellPrice }); }}
                    className="game-button px-3 py-2 text-sm min-h-[48px] shrink-0"
                  >
                    Sell
                  </button>
                </div>
              )}
            </>
          )}
        </div>
      )}

      {confirm && (
        <div className="absolute inset-0 z-50 bg-black/70 flex items-center justify-center p-4">
          <div className="game-panel p-6 w-full max-w-sm">
            <div className="text-white font-bold text-lg mb-2">
              {confirm.kind === 'buy' ? `Buy ${confirm.name} for ${confirm.price} CR?` : `Sell ${confirm.name} for ${confirm.price} CR?`}
            </div>
            <p className="text-sm text-slate-400 mb-4">No money or items change until you confirm.</p>
            <div className="flex gap-2">
              <button onClick={doConfirm} className="game-button px-4 py-2 font-bold min-h-[48px] flex-1">Yes</button>
              <button onClick={() => { playCue('ui.cancel'); setConfirm(null); }} className="game-button px-4 py-2 font-bold min-h-[48px] flex-1">No</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
