# BATCH 3028 GUARD - LAND SUMMARY (local staging verification)
Date: 2026-12-11 23:50 CST scheduled run (job mochiichao-autonomous-continue, run tag run2350w)
First run since 2026-12-05 15:55 (token-outage gap). Lane home: ~/workspace/mochiichao-work/western-heart-anims/

## Verdict
LANDED as local-staging verification batch only (land count 482). No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. No playable/deployable claim. Upstream unchanged, so nothing new to pull or wire; no new wiring invented. Restricted-origin files stay local-only, never staged for a public-repo push.

## Chain / duplicate guard
3027 DANCE (2026-12-05) -> 3028 GUARD (this batch) -> next 3029 WALK. BATCH-3028* absent before write; no workers in flight at start (subagent.list active []).

## Live repo state (firsthand, custom.github-api, login mhvnsnt id 197314870)
- fresh-start main 277164566d8266129ead9bf7825da28df746d805, 2026-12-06T19:47Z, Merge PR #433 (CI cascade) — advanced since Dec 5 (was 4d43886e, PR #432). No PR merged since the 23:48 UI-art check this evening.
- Open PRs 14: [47,48,49,51,52,53,54,55,56,57,58,312,428,429]. #428/#429 merged 0/2 = 0% (Mars decisions pending).
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10).
- gh-pages branch 404; Pages API 404. Title files unchanged: titleCardEffects.ts 13,998 B sha e7ff877d; title-backgrounds-layer-map.md 13,164 B sha 43686825.
- Goal files wc: verified-100pct-audit 15,285 B; canon-fill 38,128 B; five-region 25,549 B; unpulled 10,075 B (all unchanged sizes).

## Upstream fetch (firsthand)
Script hidden_files/fetch_upstream_3028_run2350w.py; output wh_batch3028_guard_run2350w_upstream.json 9,200 B md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to Dec 5 baseline (cmp rc=0). 6 dirs / 62 entries; changed 0/62 = 0%.

## Loader check (firsthand, bun rc=0)
128 clips; human-player 88/88 = 100% resolved; human-npc 88/88 = 100%. Guard first-resolved both slots cmu-guard-13-17, frames 3176-3296 TRIM (preview 3236). Strict guard 2 (indices 21, 56); family guard 3 (21, 56, 99 incl. ual2-guard-sword). Dance corroboration cmu-dance-lambada frames 1-72. pending_not_wired 3 (intro 1687, attack-kick 1227, A_TPose 143). Retargeted 0/128 = 0%. Output 2,403 B md5 4f7c740787204da01f92b3aef5e9ad92 — byte-identical to 3024 GUARD baseline. MATCH.

## Eye-check (firsthand)
previews/b2-guard-1317-3236.png (343,278 B, md5 572dbcce): gray stick figure boxing guard, fists up near head, staggered stance. PASS, not T-pose. Other guard preview md5s match Dec 5 exactly (b3-quat-Punch_Enter 6300c69d, b4-ual2-Sword_Block 808c2ceb, dance 8605a798).

## Manifest integrity
wiring-manifest.json md5 5fea771b; INVENTORY.md a34f1491; wiring-loader.ts e0f9940c; retarget-manifest.json 1ed2f6bc — 4/4 = 100% unchanged. Previews 209 PNGs.

## Pages live check
browser.open 404 + delegated live browser check 11:51 PM CST: title "Site not found · GitHub Pages", heading 404, error page, no JS bundle. Pages live 0/1 = 0%. pages-build/main-clone absent, so publish still needs fresh clean clone + build + dist-only orphan gh-pages preserving boot-sounds/ — not attempted this run (one step per run; rebuild/re-enable is a Mars decision per UI-art log).

## Owed / blocked (percentages)
- Pages live 0/1 = 0%; playtests (title show, Creature Mode, v5.3, phone/desktop) blocked on it.
- PR #428/#429 merged 0/2 = 0% — Mars decisions.
- Retargeted 0/128 = 0% (coordinator-gated).
- Title second action shot 0/10 = 0%; held Gabu forest-fill + Kittember night for Mars.
- Walk frames 15/50 = 30% (carried, not re-measured).
- Disk 76% used (37G free). Next batch: 3029 WALK.
