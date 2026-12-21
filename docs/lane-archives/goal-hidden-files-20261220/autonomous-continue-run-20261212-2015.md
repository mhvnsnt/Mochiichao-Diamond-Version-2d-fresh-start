# Autonomous continue run 2026-12-12 20:15 CST
- Start: main 9fad886f (PR #498 Save menu X-close), Pages 200 bundle index--GmjCybG.js, 14 open PRs incl #428/#429 pending Mars, no worker in flight.
- Audit: HubView has no keyboard handler but is dead code (0 references, code search) — not built on. BattleView comment flagged switch-choice keys NEED: SHIFT replacement list after a faint was click-only.
- PR #499 merged: main 454f784b, BattleView.tsx +39/-2 lines, 0 file deletions, gate clean (guard/playwright/budgets success; budgets incl typecheck+unit tests+validate:maps/dialogue+build), blob 59c5f6b183ed size 50555 verified on main, deploy-pages success, Pages 200 bundle index-CR3COpuq.js.
- Change: Arrows/WASD cycle switch cursor with wrap, highlight ring/skin-selected, deliberate mouse-move syncs (stationary hover never steals), Enter/Space (L in L_EQUALS_A) sends highlighted creature via exact click action, cursor resets on open, no cancel invented.
- Playtest: desktop keyboard-only dispatched (browser-task cf3a8bcb), switch-choice step may BLOCK if faint/SHIFT/multi-party not reachable. Phone playtest 0/1 = 0%. PR #428/#429 pending Mars.
