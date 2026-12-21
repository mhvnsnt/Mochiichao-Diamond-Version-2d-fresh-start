#!/usr/bin/env python3
"""Audit-plan coding PR: Y/N unification + placeholder labels.

Scope (from the 2026-11-12 20:30 scope + the 21:10 worker's live-main
verification — items 1, 2, 4, and the substance of 5/6/7 are ALREADY on
main; this PR is only the remaining deltas):
- Item 3 (Y/N unification): new shared src/lib/yesNoKeys.ts
  (isYesKey/isNoKey, same shape as buttonMode.ts — each screen keeps
  its own handler and asks the module what a key means) + test,
  wired into DialogueBox, BagView (Toss), ShopView (buy/sell) and
  PcView (deposit/withdraw/release — had NO keyboard answer at all).
- Item 5 labels: cheat descs — MONEY-1000 'legacy amount' ->
  'placeholder cheat amount'; SHINY-ON/OFF, NOCLIP, WARP-SECTOR0 ->
  'emulator-style tool' labels.
- Item 6 labels: per-item '(Placeholder price — not Mars canon.)'
  on the three Shop descs that lacked it (Data Card already had it).
- Item 7 labels: GardenView quest list 'Reward ...' -> placeholder
  wording + stale 'bond +10 / Garden stat +5' comment fixed.
HELD, NOT touched: blackout 30% (item 15). 0 deletions.
Branch from main de6184a7 (PR #409 merge). Worker does NOT merge."""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/audit-plan-fixes-20261112"
MAIN_SHA = "de6184a7b316a5ba1582ddd82a64b4e5909a4d0f"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"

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

YESNOKEYS_TS = """/**
 * Yes/No keys — one shared translation for every yes/no prompt.
 * No second input system: each screen keeps its own keydown handler
 * and asks this module what a key means (same shape as buttonMode.ts,
 * which owns confirm/cancel translation for the other keys).
 *
 * Structure only, from the FireRed YesNo menu (structure/rules, no
 * Pokemon code copied): YES is the default answer, Y confirms, N
 * cancels — the same Y/N answers DialogueBox, Bag Toss, Shop
 * buy/sell and PC deposit/withdraw/release already used, now read
 * from one place so they cannot drift apart again.
 */
export function isYesKey(e: KeyboardEvent): boolean {
  return e.key === 'y' || e.key === 'Y';
}

export function isNoKey(e: KeyboardEvent): boolean {
  return e.key === 'n' || e.key === 'N';
}
"""

YESNOKEYS_TEST = """import { describe, it, expect } from 'vitest';
import { isYesKey, isNoKey } from './yesNoKeys';

/**
 * Yes/No keys (audit-plan Y/N unification): one shared translation
 * for every yes/no prompt. Y confirms, N cancels, nothing else
 * answers — the same answers every prompt already used.
 */
describe('yesNoKeys', () => {
  const key = (k: string) => ({ key: k }) as KeyboardEvent;
  it('answers YES on y/Y only', () => {
    expect(isYesKey(key('y'))).toBe(true);
    expect(isYesKey(key('Y'))).toBe(true);
    expect(isYesKey(key('n'))).toBe(false);
    expect(isYesKey(key('Enter'))).toBe(false);
  });
  it('answers NO on n/N only', () => {
    expect(isNoKey(key('n'))).toBe(true);
    expect(isNoKey(key('N'))).toBe(true);
    expect(isNoKey(key('y'))).toBe(false);
    expect(isNoKey(key('Escape'))).toBe(false);
  });
});
"""

EDITS = {
    "src/lib/cheatCodes.ts": [
        ("    description: 'Lustre display on.',",
         "    description: 'Lustre display on. (Emulator-style tool.)',"),
        ("    description: 'Lustre display off.',",
         "    description: 'Lustre display off. (Emulator-style tool.)',"),
        ("    description: 'Toggle: walk through solid tiles (debug tool — can soft-lock a run; the save keeps the flag).',",
         "    description: 'Toggle: walk through solid tiles (emulator-style debug tool — can soft-lock a run; the save keeps the flag).',"),
        ("    description: 'Warp to Boot Harbor.',",
         "    description: 'Warp to Boot Harbor. (Emulator-style tool.)',"),
        ("    description: '+1000 CR (legacy amount; wallet clamped at 999,999 as this code has always done).',",
         "    description: '+1000 CR (placeholder cheat amount; wallet clamped at 999,999 as this code has always done).',"),
    ],
    "src/components/views/ShopView.tsx": [
        ("import { recordFor, displayFor, isIdentified } from '../../lib/itemMeaning';",
         "import { recordFor, displayFor, isIdentified } from '../../lib/itemMeaning';\nimport { isYesKey, isNoKey } from '../../lib/yesNoKeys';"),
        ("      if (e.key === 'y' || e.key === 'Y') doConfirm();\n      else if (e.key === 'n' || e.key === 'N') { playCue('ui.cancel'); setConfirm(null); }",
         "      if (isYesKey(e)) doConfirm();\n      else if (isNoKey(e)) { playCue('ui.cancel'); setConfirm(null); }"),
        ("desc: 'A sketchy syndicate-brand capture device.'",
         "desc: 'A sketchy syndicate-brand capture device. (Placeholder price — not Mars canon.)'"),
        ("desc: 'Restores 50 HP.'",
         "desc: 'Restores 50 HP. (Placeholder price — not Mars canon.)'"),
        ("desc: 'Reboots a fainted Mochiichao to 50% capacity.'",
         "desc: 'Reboots a fainted Mochiichao to 50% capacity. (Placeholder price — not Mars canon.)'"),
    ],
    "src/components/game/DialogueBox.tsx": [
        ("import { isConfirmKey } from '../../lib/buttonMode';",
         "import { isConfirmKey } from '../../lib/buttonMode';\nimport { isYesKey, isNoKey } from '../../lib/yesNoKeys';"),
        ("        if (e.key === 'y' || e.key === 'Y') { choose(true); return; }\n        if (e.key === 'n' || e.key === 'N') { choose(false); return; }",
         "        if (isYesKey(e)) { choose(true); return; }\n        if (isNoKey(e)) { choose(false); return; }"),
    ],
    "src/components/views/BagView.tsx": [
        ("import { playCue } from '../../lib/soundCues';",
         "import { playCue } from '../../lib/soundCues';\nimport { isYesKey, isNoKey } from '../../lib/yesNoKeys';"),
        ("      if (e.key === 'y' || e.key === 'Y') doTossYes();\n      else if (e.key === 'n' || e.key === 'N') { playCue('ui.cancel'); setConfirmToss(false); }",
         "      if (isYesKey(e)) doTossYes();\n      else if (isNoKey(e)) { playCue('ui.cancel'); setConfirmToss(false); }"),
        ("  // behaviour are otherwise unchanged.\n  const doTossYes = () => {",
         "  // behaviour are otherwise unchanged. Keys are read from the\n  // shared yesNoKeys module (audit-plan Y/N unification).\n  const doTossYes = () => {"),
    ],
    "src/components/views/PcView.tsx": [
        ("import { useMenuLayout } from '../../lib/menuLayoutLive';",
         "import { useMenuLayout } from '../../lib/menuLayoutLive';\nimport { isYesKey, isNoKey } from '../../lib/yesNoKeys';"),
        ("    else { moveToPc(confirm.id); setMessage(`${confirm.name} deposited to PC storage.`); }\n    setConfirm(null);\n  };",
         "    else { moveToPc(confirm.id); setMessage(`${confirm.name} deposited to PC storage.`); }\n    setConfirm(null);\n  };\n\n  // Audit-plan Y/N scope: PC deposit/withdraw/release confirm had\n  // NO keyboard answer at all — Y confirms, N cancels, via the\n  // shared yesNoKeys module, like Bag Toss and Shop buy/sell.\n  // Wording and behaviour are otherwise unchanged.\n  useEffect(() => {\n    if (!confirm) return;\n    const handler = (e: KeyboardEvent) => {\n      if (isYesKey(e)) doConfirm();\n      else if (isNoKey(e)) { playCue('ui.cancel'); setConfirm(null); }\n    };\n    window.addEventListener('keydown', handler);\n    return () => window.removeEventListener('keydown', handler);\n    // eslint-disable-next-line react-hooks/exhaustive-deps\n  }, [confirm]);"),
    ],
    "src/components/views/GardenView.tsx": [
        ("  // are existing Mochiichao NPCs. Completing one raises bond +10 and\n  // one Garden stat +5 on the selected creature's Garden record.",
         "  // are existing Mochiichao NPCs. Rewards are placeholders (Bond +0 /\n  // Garden stat +0) until Mars sets canon numbers — NO SOURCE audit."),
        ('<div className="text-xs text-slate-400 mt-1">{q.text} Reward: Bond +{q.bondReward}, {q.gardenStat} +{q.gardenReward}.</div>',
         '<div className="text-xs text-slate-400 mt-1">{q.text} Reward (placeholder — not Mars canon): Bond +{q.bondReward}, {q.gardenStat} +{q.gardenReward}.</div>'),
    ],
}

NEW_FILES = {
    "src/lib/yesNoKeys.ts": YESNOKEYS_TS,
    "src/lib/yesNoKeys.test.ts": YESNOKEYS_TEST,
}

def fetch(path):
    s, o = req("GET", f"/repos/{REPO}/contents/{path}?ref=main")
    assert s == 200, f"fetch {path}: {s} {o}"
    return o["sha"], base64.b64decode(o["content"]).decode()

def apply_all(text, pairs, path):
    for old, new in pairs:
        n = text.count(old)
        assert n == 1, f"{path}: expected 1x {old[:70]!r}, found {n}"
        text = text.replace(old, new)
    return text

# 1. Main head must still be the verified head; abort (no side effects) if moved.
s, main = req("GET", f"/repos/{REPO}/git/ref/heads/main")
assert s == 200 and main["object"]["sha"] == MAIN_SHA, f"main moved: {main}"
print("main head OK:", MAIN_SHA[:7])

# 2. Branch must not exist.
s, o = req("GET", f"/repos/{REPO}/git/ref/heads/{BRANCH}")
assert s == 404, f"branch exists: {s} {o}"
print("branch absent")

# 3. Fetch + edit everything BEFORE creating the branch (fail fast, no partial PR).
built = {}
for path, pairs in EDITS.items():
    sha, cur = fetch(path)
    new = apply_all(cur, pairs, path)
    assert new != cur, f"{path}: no change"
    built[path] = (sha, new)
    print(f"edited {path}: {len(pairs)} replacements, {len(cur)} -> {len(new)} bytes")
for path, content in NEW_FILES.items():
    s, o = req("GET", f"/repos/{REPO}/contents/{path}?ref=main")
    assert s == 404, f"new file already exists on main: {path}"
    built[path] = (None, content)
    print(f"new file {path}: {len(content)} bytes")

# 4. Create branch.
s, o = req("POST", f"/repos/{REPO}/git/refs",
           {"ref": f"refs/heads/{BRANCH}", "sha": MAIN_SHA})
print("create branch:", s, o.get("ref", o))
assert s == 201, f"branch create failed: {o}"

# 5. Commit files via Contents API.
for path, (sha, content) in built.items():
    payload = {"message": f"Audit-plan: Y/N unification + placeholder labels ({path})",
               "content": base64.b64encode(content.encode()).decode(),
               "branch": BRANCH}
    if sha:
        payload["sha"] = sha
    s, o = req("PUT", f"/repos/{REPO}/contents/{path}", payload)
    print("upload:", path, s, o.get("content", {}).get("sha", o))
    assert s in (200, 201), f"upload {path} failed: {o}"

# 6. Open the PR.
body = "\n".join([
    "Audit-plan coding PR: Y/N unification + placeholder labels (cheats, shop, Garden quests).",
    "",
    "What this PR does (8 files, 0 deletions):",
    "- Y/N unification (item 3): new shared `src/lib/yesNoKeys.ts` (`isYesKey`/`isNoKey`, same shape as `buttonMode.ts` — each screen keeps its own keydown handler and asks the module what a key means) + `yesNoKeys.test.ts`, wired into DialogueBox (choice), BagView (Toss), ShopView (buy/sell) and PcView (deposit/withdraw/release — this confirm had NO keyboard answer at all). Behaviour and wording unchanged in all four.",
    "- Cheat labels (item 5): MONEY-1000 'legacy amount' -> 'placeholder cheat amount'; SHINY-ON/OFF, NOCLIP, WARP-SECTOR0 labelled 'emulator-style tool'. Clamps/amounts unchanged.",
    "- Shop labels (item 6): per-item '(Placeholder price — not Mars canon.)' on Luigi Cube, Mend Patch, Revive Core (Data Card already had it). Prices unchanged.",
    "- Garden labels (item 7): quest list 'Reward ...' -> 'Reward (placeholder — not Mars canon)' and the stale 'bond +10 / Garden stat +5' comment fixed to placeholder wording. Rewards stay 0/0.",
    "",
    "Already on main, verified live this run (NOT re-done here): Hex counter-pick (item 1), Mend Patch selection (item 2), Hex name edit limit (item 4 — `setRivalName` only called from IntroSequence, no rename path, no change needed), cheat clamps in substance (MAX-LVL to 100, wallet cap 999,999), shop placeholder note in substance, NO SOURCE zeros in substance (`FUSION_BONUS = 0`, quest rewards 0/0).",
    "",
    "HELD, not touched: blackout 30% (item 15).",
    "",
    "Tests: new `yesNoKeys.test.ts` (Y/N predicates only); `cheatCodes.test.ts` asserts descriptions are non-empty, so the label edits stay green. Gate is this PR's own CI run (budgets + guard).",
])
s, o = req("POST", f"/repos/{REPO}/pulls",
           {"title": "Audit-plan: Y/N unification + placeholder labels (cheats, shop, Garden quests)",
            "head": BRANCH, "base": "main", "body": body})
print("PR create:", s)
print(json.dumps(o, indent=2)[:2500])
result = {"status": s, "pr": o}
with open(f"{HF}/autonomous-20261112-2116-audit-pr-result.json", "w") as f:
    json.dump(result, f, indent=2)
print("result saved to hidden_files")
assert s == 201, f"PR create failed: {o}"
print("PR OPENED:", o.get("html_url"), "number", o.get("number"))
