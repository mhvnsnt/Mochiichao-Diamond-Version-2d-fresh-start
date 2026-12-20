# Fresh-start lane local inventory — 2026-12-20

Mars order 2026-12-20 17:37 CST: push existing work, nothing held hostage.
Project paused for building since 2026-12-13 (MUSE_PAUSE.md): existing work only.

## Repo state at inventory
- mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start, public
- main bdf89fb981bef39c6b99848ce4818903ae84fd46 (merge PR #58, 2026-12-18)
- Open PRs 6: #429, #428 (pending Mars — do not merge), #312, #49, #48, #47 (still owed)

## Local holdings (this lane)
- ~/workspace/mochiichao-work: 74 GB, 496 top-level entries (201 dirs, 295 files),
  50+ clone folders. Shared with other Mochiichao lanes — only material
  attributable to this lane gets pushed from here; other lanes' folders untouched.
  The fresh-start clone inside it carries an execution-risk flag: no git/package
  commands run inside it; API route only.
- ~/workspace/goals/mochiichao-fresh-start-repo: 769 MB total
  - files/: 65 files, 1.1 MB (58 md, 6 json, 1 ts) — Batch 2 push target
  - references/: 4 files, 16 KB — Batch 2
  - crons/: 6 files, 40 KB — inventory only (job definitions, not game work)
  - hidden_files/: 46,040 files, 768 MB — run logs/checkpoints, still owed,
    needs classification before any push; never deleted
  - GOAL.md + probe txt files: small, Batch 2
- Home rule files: AGENTS.md 43,397 B sha256 d4f4de6571c86967…,
  SOUL.md 6,721 B sha256 516e8adc41bd1634… — Batch 1 copies in this folder.
  MEMORY.md not pushed to this public repo (personal record); lane excerpt instead.
- Storage at inventory: home 36 GB free (76% used), /tmp 206 MB free (60%).

## Classification
- In-repo: main at bdf89fb9 plus Batch 1 files once verified on main.
- Needs-Mars: PR #428, PR #429 (2/6 open PRs = 33%).
- Still-owed: PR #312, #49, #48, #47 (4/6 = 67%); goal files/ Batch 2;
  hidden_files 46,040 files classification; mochiichao-work attributable
  material beyond clones (unique/uncommitted) — file-by-file verification owed.
- Proprietary: Pokemon/Sonic material, if found, routes only to private mirror
  mhvnsnt/Mochiichao-Diamond-Version-2d--mirror, never here.
- ROMs/dumps: none identified in goal files; any found stay local, reported.
- Cleaned: 0 bytes. Nothing deleted; cleanup only after repo verification.
