# Save-hold persisted fix — checkpoint
- PR #133 MERGED, merge commit 5abfe2ece29c611fec6b65f4834afb632b3f09ef, main now 5abfe2ec (branched from verified main f3febcf3, main unchanged during work).
- Files: src/lib/saveSystem.ts, src/store/gameStore.ts, src/world/WorldEngine.tsx — 3 modified, +43/-7, 0 file deletions. Contents API only, no force-push, no dirty-clone commits, package-lock drift restored (not in PR).
- Root cause: hold was memory-only; Quit to Title does window.location.reload(), wiping it, so any auto-write after a reload saw hold=null and stamped a fresh timestamp onto old content. No in-session saveGame bypass exists (3 call sites, all through saveGame's gate).
- Fix: hold persisted in localStorage (mochii_autosave_hold), restored on import + store init, checked by saveGame on every auto call; interval notifies only on a real write.
- Gates: tsc PASS 0 errors, validate:reference PASS, Vite build PASS (branch JS index-BUs1Bqq5.js), manual secret check clean, mergeable True + clean after 90s settle.
- Still owed (parent): Pages rebuild from main 5abfe2ec + live re-playtest (hold byte-identical through world/map/65s idle/quit; manual-save persists across quit/reload/repeated slots views; Hex prompt + win regressions). Do NOT claim fixed until that passes.
