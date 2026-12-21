#!/usr/bin/env python3
"""Open the battle-math PWR remainder PR (step (c) of the audit plan).

Prepared by the 21:40 and 21:52 workers; both timed out before opening the
PR. This run only uploads the already-written, already-green test file and
opens the PR. No new code is written here.

What the file adds (verified this run vs live main cdce0625):
- 1 file changed, 0 deletions: src/lib/worldBattleCore.test.ts
  (+148 lines, main blob f66c6cef50a11545d102386bac53efc14fb7c927, 515 lines
  -> 663 lines).
- New describe "live wild encounter (v5.2 acceptance: wild Mochii damage
  3-6)": 8 tests using REAL inputs — createMochii("038", 5) Lv5 Sproutle
  instance + wild Lv5 Mochii flat shape exactly as WorldEngine
  .triggerWildBattle builds it — through worldBattleHit (the live path
  -> calculateDamage), deterministic rngs. Player TACKLE 4/4/5,
  QUICK_ATTACK 4, wild TACKLE 3/3/4, Lv6 VINE_LASH (STAB) 9.
- Local verification by the 21:52 worker: vitest run
  src/lib/worldBattleCore.test.ts 59/59 PASS (51 pre-existing + 8 new);
  tsc --noEmit on the changed file exit 0. Full gate runs on the PR's CI.
- No code fix: PWR display traced to WorldEngine.tsx:3509 via
  resolveBattleMove -> worldMoveBridge; every reachable starter/wild/
  trainer/GameData key resolves on current main, and the v5.2 "damage
  0-1" report is dead on current main (wild stats are createMochii
  level-scaled since v5.3). The gap this PR closes is test coverage:
  no test on main exercised real low-level wild-encounter inputs.

HELD, untouched: blackout 30%, Draco-gated type chart (tests pass neutral
multipliers), slots 047-146. Do NOT merge in this run; report number/URL/
checks/mergeable state."""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/battle-math-pwr-fix-20261112"
MAIN_SHA = "cdce0625b77e4e0c1c472f0a26b1a19ccc174f60"
PATH = "src/lib/worldBattleCore.test.ts"
CLONE = "/home/hatch/workspace/mochiichao-work/battle-math-pwr-clone/src/lib/worldBattleCore.test.ts"
MAIN_BLOB = "f66c6cef50a11545d102386bac53efc14fb7c927"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:800]}

# 1. Branch must not already exist.
s, o = req("GET", f"/repos/{REPO}/git/ref/heads/{BRANCH}")
if s == 200:
    print("branch already exists, aborting:", o.get("object", {}).get("sha"))
    sys.exit(1)
print("branch absent, creating from main", MAIN_SHA[:7])
s, o = req("POST", f"/repos/{REPO}/git/refs",
           {"ref": f"refs/heads/{BRANCH}", "sha": MAIN_SHA})
print("create branch:", s, o.get("ref", o))
if s != 201:
    sys.exit(1)

# 2. Read the prepared file, verify it still matches the verified diff.
with open(CLONE, "rb") as f:
    content = f.read()
assert b"live wild encounter (v5.2 acceptance: wild Mochii damage 3-6)" in content
assert content.count(b"\n") + 1 in (663, 664), content.count(b"\n")
print("file bytes:", len(content), "lines:", content.count(b"\n") + 1)

# 3. Commit the file to the branch (Contents API).
s, o = req("PUT", f"/repos/{REPO}/contents/{PATH}",
           {"message": "Battle-math: live wild-encounter damage tests (v5.2 acceptance 3-6)",
            "content": base64.b64encode(content).decode(),
            "branch": BRANCH, "sha": MAIN_BLOB})
print("upload:", s, o.get("content", {}).get("sha", o))
if s not in (200, 201):
    sys.exit(1)

# 4. Open the PR.
body = "\n".join([
    "Battle-math step (c) remainder: the v5.2 wild-damage report is dead on current main, but no test proved it. This PR adds the proof — tests only, 1 file, +148 lines, 0 deletions.",
    "",
    "What it adds — new describe block \"live wild encounter (v5.2 acceptance: wild Mochii damage 3-6)\" in `src/lib/worldBattleCore.test.ts` (8 tests):",
    "- REAL inputs, not synthetic fixtures: Lv5 Sproutle via `createMochii(\"038\", 5)` + wild Lv5 Mochii flat shape exactly as `WorldEngine.triggerWildBattle` builds it, driven through `worldBattleHit` (the live wild path -> `calculateDamage`), with deterministic rngs.",
    "- Player TACKLE: roll 92 -> 4, roll 85 -> 4, roll 100 -> 5. QUICK_ATTACK roll 92 -> 4 (same bp 40, priority 1, acts). Wild TACKLE vs player: 3 / 3 / 4. All inside the audit acceptance band 3-6.",
    "- Lv6 Sproutle VINE_LASH (STAB, neutral type) roll 92 -> 9: above the neutral band, expected for a STAB hit.",
    "",
    "Why no code change:",
    "- PWR display traced to `WorldEngine.tsx:3509` via `resolveBattleMove` -> `worldMoveBridge` (4 branches); coverage is locked by `worldMoveBridge.test.ts` — every reachable starter/wild/trainer/GameData key resolves on current main.",
    "- Live wild battles run the WorldEngine inline UI -> `doBattleAction` -> `worldBattleHit` -> `calculateDamage` (BattleView's `resolveTurn` is the unreachable route; `setBattleEnemy` is never called in WorldEngine). Wild stats are `createMochii` level-scaled since v5.3, so the v5.2 \"damage 0-1\" report cannot recur; `calculateDamage` floor is 1 and the 3-6 band comes from real stats, not the floor.",
    "",
    "Verification: `vitest run src/lib/worldBattleCore.test.ts` 59/59 PASS locally (51 pre-existing + 8 new); `tsc --noEmit` on the changed file exit 0. Full gate runs on this PR's CI.",
    "",
    "Held, untouched: blackout 30%, Draco-gated type chart (tests pass neutral multipliers), slots 047-146. Live re-playtest of the 3-6 band is still blocked on the Pages deploy being down (HTTP 404) — separate step.",
])
s, o = req("POST", f"/repos/{REPO}/pulls",
           {"title": "Battle-math: live wild-encounter damage tests (v5.2 acceptance 3-6)",
            "head": BRANCH, "base": "main", "body": body})
print("PR create:", s)
print(json.dumps(o, indent=2)[:2500])
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/battle-math-pwr-20261112-pr-result.json", "w") as f:
    json.dump({"status": s, "pr": o}, f, indent=2)
