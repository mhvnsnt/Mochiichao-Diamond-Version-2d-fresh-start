# PIPELINES — how Mochiichao Diamond builds, checks, and ships

**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (public) · **Purpose:** the build/release pipeline **as it actually is** in the repo today. Anything proposed but not yet real is labelled **PROPOSED**. · **Set up:** 2026-12-04, from `package.json` and `.github/workflows/` read the same day.

---

## 1. Local pipeline (from `package.json`, name `react-example`, version `0.0.0`)

| Step | Command | What it does |
|---|---|---|
| Run it | `npm run dev` | Vite dev server, port 3000, host `0.0.0.0` |
| Build | `npm run build` | `vite build` |
| Preview | `npm run preview` | Vite preview |
| Clean | `npm run clean` | Removes `dist/` — a local build folder only; never a repo-cleanup command |
| Type check | `npm run lint` | `tsc --noEmit`. Note the name: in this repo `lint` means typecheck — there is no ESLint script in `package.json` |
| Unit tests (src) | `npm run test` | `vitest run src/lib` |
| Unit tests (tests/) | `npm run test:tests` | Vitest over an explicit file list in `tests/` (ci-budgets, type-chart, opponent-direction, tiled-map-gates, dialogue-structure, dialogue-exit-flag, wiring, exitGate, region1-rescue, regions2-maps, regions3-5-maps) |
| All unit tests | `npm run test:all` | `test` + `test:tests` |
| E2E gates | `npm run test:e2e:gates` | Playwright over `tests/e2e/gates.spec.ts` only |
| E2E all | `npm run test:e2e` | Full Playwright run |
| Bundle budget | `npm run check:budgets` | `node tests/check-bundle-budget.mjs dist` — run after a build, against `dist/` |

## 2. Validation scripts (the repo's own gates)

| Gate | Command | Guards |
|---|---|---|
| Reference validation | `npm run validate:reference` | `tsx src/lib/validate-reference.ts` |
| Tiled map validation | `npm run validate:maps` | `tsx src/lib/wiring/validate-tiled.ts` |
| Dialogue validation | `npm run validate:dialogue` | `tsx src/lib/wiring/validate-dialogue-cli.ts` |

The full local gate before a PR, in order: `lint` (typecheck) → `test:all` → `validate:maps` → `validate:dialogue` → `build` → `check:budgets`, plus `test:e2e:gates` when your work touches anything the gates cover. If a gate is red, the work is not done.

## 3. CI (GitHub Actions — what exists today)

Four workflows in `.github/workflows/`:

### `ci-budgets.yml` — "ci-budgets"
- **Trigger:** pull requests (opened, synchronize, reopened).
- **Runs on:** `ubuntu-latest`, Node 22, `npm ci`, with `NODE_OPTIONS=--max-old-space-size=6144` — the file's own comment records why: typecheck OOM'd at the default ~2 GB heap, and again at 4 GB on PR #410, so every Node step gets 6 GB.
- **Steps:** typecheck (`npx tsc --noEmit`) → existing unit tests (`npm run test`) → new unit-test scaffolding (an explicit Vitest file list — the comment warns a glob would also pick up the Playwright spec, which must never run under Vitest) → `validate:maps` → `validate:dialogue` → production build (`npx vite build --base=./`) → bundle budget check (`node tests/check-bundle-budget.mjs dist`).
- **By design it does NOT run Playwright or Lighthouse** — those need a live browser and belong to the separate workflow / playtest session (the file's header says so).

### `ci-playwright.yml` — "ci-playwright"
- **Trigger:** pull requests (opened, synchronize, reopened). Concurrency group per ref, cancel-in-progress.
- **Runs on:** `ubuntu-latest`, Node 22, `npm ci`, Playwright Chromium installed with deps.
- **Steps:** production build → serve `vite preview` on port 4173 → run `npm run test:e2e:gates` against the local preview (`MOCHIICHAO_BASE_URL=http://localhost:4173/`). The header is explicit: never against a live site — Pages is not enabled on this repo and the Netlify site is paused. Only the active tests in `gates.spec.ts` run; skipped tests still need a live playtest session to un-skip.

### `no-deletion-guard.yml` — "no-deletion-guard"
- **Trigger:** pull requests (opened, synchronize, reopened, labeled, unlabeled).
- **Runs on:** `ubuntu-latest`, full-history checkout.
- **Rule:** if the PR deletes any file, the job fails — unless the PR carries the `approved-deletion` label, which only the boss adds. This is the machine form of the Anti-Clobber Laws in `AGENTS.md` and `docs/NO-DATA-LOSS-RULES.md`.

### `voice-render-mochiichao.yml` — "voice-render-mochiichao"
- Present in `.github/workflows/` (4,159 bytes at inventory). Its steps were **not read** in this inventory — do not cite it as a gate until someone reads it and updates this file. Label: **Unknown** content, verified existence only.

### CI state, honestly
Whether these workflows are green on today's `main` (head `2f544714…`) is **not verified** — no check-run results were read in this inventory. Do not tell the boss CI is green until a run on current `main` has been seen green. That is `WORK_QUEUE.md` item 3.

## 4. Release pipeline

- There is **no release workflow, no tagging convention doc, and no deploy workflow** among the workflows read. The README's AI Studio / Netlify notes are boilerplate and a paused site, not a live deploy pipeline (per the ci-playwright header).
- The game's "ship" step today is: merge to `main` → CI checks on the next PR. Anything beyond that is manual and undocumented.
- Diamond → Crystal porting is a manual, one-at-a-time process by canon law (`CANON.md` rule 4), not a pipeline.

## 5. PROPOSED additions (not real yet — do not cite as gates)

1. **PROPOSED — read and document `voice-render-mochiichao.yml`.** One workflow in the set is undocumented here because it was not read. Small docs PR, closes an honest gap.
2. **PROPOSED — committed manifest check.** After `WORK_QUEUE.md` item 5 lands a committed checksum manifest, add a CI step that regenerates it and fails if it differs from the committed one.
3. **PROPOSED — push-to-main CI.** The three PR workflows trigger on pull requests; no workflow read in this inventory runs on push to `main`. A post-merge run on `main` would prove the merged line itself is green, not just each PR.

Each proposal needs its own PR and the boss's go-ahead where it changes a gate. Until merged, they are plans, not pipeline.
