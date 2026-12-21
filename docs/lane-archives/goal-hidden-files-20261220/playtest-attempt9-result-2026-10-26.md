# PLAYTEST ATTEMPT 9 — PR #132 re-test — FAIL (2/4 steps pass)

- Live build: https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/, main f3febcf3, JS index-Dg0XP6Cs.js verified (not Dr3CawFm.js). Build gate PASS.
- Dispatched by autonomous run 05:01 CDT; browser task ran 05:02–05:25 CDT (runtime-measured, 23m).
- Overall: save-summary persistence fix does NOT pass. Steps (a) and (b) FAIL, steps (c) and (d) PASS.

## (a) START OVER hold — FAIL
- Baseline 5:03 AM CDT: SLOT1 TEST—aeon_lab, Badges:0, 10/26/2026, 5:02:51 AM; CONTINUE fuller baseline: Player TEST, Caught 1, Team 1, Dojos 0, CR 1100, Map aeon_lab, Saved 10/26/2026, 5:02:51 AM.
- After SLOT1 START OVER + brief play + ~60s idle + Quit to Title, NO manual save: slots view SLOT1 TEST—aeon_lab, 10/26/2026, 5:07:52 AM; CONTINUE same 5:07:52 AM.
- Content NOT overwritten (old 1100CR/1-caught preserved) — culprit stamps a new timestamp onto old content. Timestamp advanced 5:02:51 → 5:07:52 AM. NOT byte-identical. Same pattern as attempt 8.

## (b) Manual-save persistence — FAIL on strict unchanged test, with no-revert nuance
- Manual save in Aeon's Lab: PAUSE SAVE - aeon_lab, 10/26/2026, 5:09:16 AM, Px:6, Py:12 (an AUTOSAVE - Aeon's Lab, 10/26/2026, 5:08:51 AM, Px:6, Py:12 also listed).
- After quit to title + page reload: FIRST slots view SLOT1 TEST—aeon_lab, 10/26/2026, 5:09:16 AM — unchanged, no revert to older summary.
- SECOND slots view: SLOT1 TEST—aeon_lab, 10/26/2026, 5:10:51 AM — drifted forward. Same timestamp-drift pattern as (a), now observed across repeated slots views.

## (c) Pre-starter Hex prompt regression — PASS
- SLOT3 START OVER, no partner, talked to Hex in Sector 0 — Boot Harbor: dismissible prompt "You need a partner before you can battle. Go see Prof. Aeon at the lab, just north of here." Dismissed, movement restored (moved down/left away from Hex), no battle, no banner, HUD "No partner yet," 1000CR.
- SLOT3 old save untouched afterward: SLOT3 TEST3—route_1, Badges:0, 10/25/2026, 7:23:57 PM.

## (d) Hex win regression — PASS, damage-order nuance
- SLOT1 START OVER, Razorgater starter (second pedestal from left; center Tyrage declined), lab-exit battle vs Sproutle Lv.5.
- Razorgater Lv.5 (20/20 HP) won in 5 Tackles dealing 4/4/4/4/5 (total 21) — last pass was 4/5/4/4/4, so damage varies between runs; count, total, outcome match. Log: "Sproutle fainted!" + "Hex was defeated!", VICTORY! screen, CR 1000→1100. Razorgater finished 7/20 HP after taking 3, 4, 3, 3 across four enemy turns. Returned to Aeon's Lab at 1100CR, 1 in team.

## No changes by the playtest
No game settings changed, no Netlify action, nothing edited.

## Next step dispatched
Fix worker v3 (subagent) dispatched after this result: trace EVERY timestamp/slot write path (quit-to-title, slots view, interval autosave, load re-save, direct localStorage writes, plus whatever PR #132 missed), fix so (a) held slot stays byte-identical through world/map/idle/quit/slots-view and (b) manual-save summary stays unchanged across quit/reload/repeated slots views. PR-only, gate-checked merge only. Do NOT claim fixed until a later re-playtest passes all steps.
