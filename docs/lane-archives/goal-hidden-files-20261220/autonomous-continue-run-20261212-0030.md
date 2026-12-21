# Autonomous-continue run 2026-12-12 00:30 CST

- No workers in flight at start. Live check (check_live_20261212_0015.py, read-only): main 64f78a4a (PR #435 title fix), Pages HTTP 200 serving title "Mochiichao: Diamond Version", 14 open PRs [429,428,312,58,57,56,55,54,53,52,51,49,48,47]. PR #428/#429 still pending Mars (0/2 merged).
- This run's step: deeper playtest of live build at 1920x959 (browser, 00:31-00:34 CST). Phone-size 390x844 NOT done — browser window cannot be resized; still owed.
- Playtest by named step: 5/6 PASS = 83%.
  1. Load + tab title PASS.
  2. Title PRESS START FAIL: cut off at bottom edge (only upper portion visible; copyright line above it fully visible). Root-cause read: LockedStage scales min(hostW/1200, hostH/1500) so the locked overlay cannot clip; PRESS START is baked into the selected preset video, rendered object-cover full-host in TitleStartScreen.tsx layer 0, so a wide host crops the video top/bottom. Fix candidate next run: video object-contain (painted background layer -1 fills the bars), preset path only, locked default untouched. Verify which preset was stored in the test profile before/after.
  3. Title -> main menu PASS (CONTINUE/NEW GAME/SETTINGS/BACK TO TITLE).
  4. NEW GAME flow PASS end to end: confirm dialog -> save slots (3/3 occupied TEST10/TEST2/TEST3, nothing erased, no save made) -> professor intro dialogue -> boy/girl -> name entry -> rival Hex confirm -> closing dialogue -> Moving Truck Sector 0 world with HUD/goal/D-pad/A-B.
  5. Movement PASS: arrows, WASD, and on-screen D-pad all move the player.
  6. Other issues logged, not fixed this run: font word-spacing collapses visually everywhere (welcome line reads as one word; B glyph looks like 3; lowercase name grid renders uppercase); diamond/star glyphs by DIAMOND VERSION render as tofu boxes; dialogue pagination splits sentences awkwardly, one box only "Professor!"; professor intro mostly black with small portrait; player sprite much smaller than NPCs; HUD text tiny; empty pill top-right by 1000CR.
- No code changed, nothing deleted this run. Next step: PRESS START preset-video crop fix PR (object-contain), gate-checked, then re-playtest title; after that font spacing/glyph investigation. Phone-size playtest still owed (needs a resizable viewport route).
- Mars decisions still pending: PR #428/#429, disk cleanup approval, held show-first items unchanged.
