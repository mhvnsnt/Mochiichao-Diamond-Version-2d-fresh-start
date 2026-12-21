# Parent verification — 22:35 CDT main-replacement alert (2026-10-28)

Parent verification, NOT a worker run. The 22:35 worker alert claimed main was replaced and 25 PRs closed unmerged. Independently verified via authenticated GitHub API at ~22:43 CDT:

- Main head now: 93114e0dd7729c7032dc0992b44cad6866d6d745 (2026-10-29T03:35:37Z, "Restore full FREE-STACK-PRODUCTION-NOTES.md..."), parents: [] (root commit), files: only docs/FREE-STACK-PRODUCTION-NOTES.md added.
- New main tree: exactly 2 entries — docs/ (tree) + docs/FREE-STACK-PRODUCTION-NOTES.md (blob). Previous main content is off main head.
- Previous head b803f13db828a1a7633f21199f65e345a9722c17 still fetchable as a commit object (message: "Restore full notes and append OpenToonz Rhubarb lip-sync + Blender Grease Pencil"). Restore is possible but was NOT done — it would need a force-push and Mars's explicit yes.
- Open PRs: 3 only (#10, #11, #12), down from 28. Spot-checked PRs #4, #1, #52: all closed, merged=False, closed_at 2026-10-29T03:36:25–26Z.
- gh-pages index unchanged: still references assets/index-hSqu3Sll.js (#285 build). Live Pages still 404.
- No restore, push, merge, deletion, or cleanup done by this verification. Decision owed from Mars: intentional or not, and restore-vs-keep direction.
