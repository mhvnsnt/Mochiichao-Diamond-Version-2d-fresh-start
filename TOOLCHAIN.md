# TOOLCHAIN — the tools Mochiichao Diamond is built with

**Repo:** `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start` (public) · **Purpose:** every tool in the chain, with the version the repo itself declares. Versions below come from `package.json` (read 2026-12-04) — if a version is not listed there, this file says so instead of guessing. · **Set up:** 2026-12-04

---

## 1. Core build chain

| Tool | Version (per `package.json`) | Used for |
|---|---|---|
| Vite | `^6.2.3` (dependency and devDependency) | The build and dev server (`vite.config.ts`); dev on port 3000 |
| TypeScript | `~5.8.2` (devDependency) | All game code; `npm run lint` = `tsc --noEmit`. Config: `tsconfig.json` |
| Node.js | version not pinned in `package.json` (no `engines` field); CI uses Node **22** (both PR workflows) | Local scripts, Vitest, Playwright |
| npm | lockfile `package-lock.json` is committed | Install: `npm ci` in CI, `npm install` locally |
| tsx | `^4.21.0` (devDependency) | Runs the validation CLIs (`validate:reference`, `validate:maps`, `validate:dialogue`) |

Package identity note: `package.json` still carries the starter name `react-example` and version `0.0.0`. That is how the file is today — renaming it is a small cleanup PR, not something to slip into unrelated work.

## 2. Code quality and testing

| Tool | Version | Used for |
|---|---|---|
| Vitest | `^3.2.4` (devDependency) | Unit tests: `src/lib` (`npm run test`) plus the explicit `tests/*.test.ts` list (`npm run test:tests`) |
| Playwright | `@playwright/test` `^1.64.1` (devDependency) | E2E gates (`tests/e2e/gates.spec.ts`), config `playwright.config.ts`; CI installs Chromium with deps |
| axe-core | `^4.14.0` (devDependency) | Accessibility checks in the test stack |
| Bundle budget checker | repo's own `tests/check-bundle-budget.mjs`, budgets in `tests/bundle-budgets.json` (per the ci-budgets workflow) | `npm run check:budgets` — fails a build that exceeds the budget |

There is **no ESLint** in `package.json` — the script named `lint` is the TypeScript check. Do not tell an agent to "run the linter" and expect style checks; in this repo, lint = typecheck.

## 3. The game stack (key dependencies, all from `package.json`)

| Tool | Version | Used for |
|---|---|---|
| React / React DOM | `^19.0.1` | UI and screens |
| PixiJS | `pixi.js` `^8.22.0` | The 2D rendering layer — this is the 2D game (see `CANON.md`) |
| Tailwind CSS | `^4.1.14`, via `@tailwindcss/vite` `^4.1.14`, with `autoprefixer` `^10.4.21` | Styling |
| Zustand | `^5.0.13` | State |
| Tone.js | `tone` `^15.1.22` | Audio |
| inkjs | `^2.4.0` | Ink narrative/dialogue runtime |
| EasyStarJS | `easystarjs` `^0.4.4` | Pathfinding |
| motion | `^12.38.0` | UI motion |
| lucide-react | `^0.546.0` | Icons |
| @google/genai | `^1.29.0` | Gemini API client (the README's local-run key is `GEMINI_API_KEY` — name only, never a value in any doc) |
| Express | `^4.21.2` (with `@types/express`) | Server side (`app/` / server code) |
| dotenv `^17.2.3`, clsx `^2.1.1`, tailwind-merge `^3.5.0`, idb `^8.0.4` | as listed | Env loading, class merging, IndexedDB |

## 4. Repo structure as tooling

- `src/` — game source, including `src/lib/` (the unit-tested core) and `src/lib/wiring/` (map/dialogue validators).
- `tests/` — unit scaffolding, bundle budgets, and `tests/e2e/` Playwright specs.
- `tools/` — repo tooling folder (contents not inventoried file-by-file in this pass — **Unknown** beyond its existence).
- `show/` — the show/production tree, including the Agent Commons at `show/production/agent-commons/`.
- `staging/` — staged work awaiting composition (see the staging PRs in `WORK_QUEUE.md`).
- Sprite/source lanes: `sprite-art/`, `sprites-bake/`, `pokebw2/`, `pokefirered-leafgreen/`, `pokeheartgold/`, `human-characters/`, `avatar-animations-with-a-background/`, `public/`. Under the sanitize and DISC-TO-REPO rules, proprietary material from these lanes never ships in this public repo — it belongs in the private mirror.
- `.gitmodules` exists at root (301 bytes) — at least one submodule is declared; its contents were not read in this inventory (**Unknown** — read it before any clone/checkout work).

## 5. Env and secrets

| Piece | What it is |
|---|---|
| `.env.example` | The only committed env file (445 bytes). Placeholders only — real values live in a local `.env` / `.env.local` (git-ignored) or GitHub secrets, never in this file or any doc |
| `GEMINI_API_KEY` | The key the boilerplate README names for local runs. Name only; an agent never writes a value anywhere |

## 6. External / pipeline tools

| Piece | What it is |
|---|---|
| GitHub Actions | The CI in `PIPELINES.md` — `ci-budgets`, `ci-playwright`, `no-deletion-guard`, and `voice-render-mochiichao` (contents not read — see PIPELINES §3) |
| Kaggle runners | Named in open PR #312 (Tier 2 generation lane, `marsfmmg/mochiichao-comfyui-wan-v2` kernel). That lane's state is in PR #312 itself, not in `main`'s docs read here — treat its status as **that PR's claim**, to be verified in triage |
| Tiled | The map format behind `validate:maps` (`src/lib/wiring/validate-tiled.ts`) — maps are validated by the repo's own CLI in CI |
