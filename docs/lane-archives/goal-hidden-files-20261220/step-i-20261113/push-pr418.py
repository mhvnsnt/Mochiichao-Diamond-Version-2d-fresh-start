#!/usr/bin/env python3
"""Step (i): create branch, upload 7 files, open PR #418 — 2026-11-13."""
import json, sys, base64, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "91386daea12c7493837dcac92e9fd494e223d60b"
BRANCH = "feature/ink-dialogue-live-20261113"
CK = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/step-i-20261113"
FILES = [
    ("src-lib-inkStory.ts", "src/lib/inkStory.ts"),
    ("src-components-game-InkDialogueBox.tsx", "src/components/game/InkDialogueBox.tsx"),
    ("src-lib-inkStory.test.ts", "src/lib/inkStory.test.ts"),
    ("docs-region1-ink-dialogue-20261113.md", "docs/region1-ink-dialogue-20261113.md"),
    ("src-components-game-DialogueBox.tsx", "src/components/game/DialogueBox.tsx"),
    ("src-world-WorldEngine.tsx", "src/world/WorldEngine.tsx"),
    ("src-world-FullWorldMaps.ts", "src/world/FullWorldMaps.ts"),
]
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data: r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:1000]}

# 1. create branch
s, res = req("POST", f"/repos/{REPO}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": BASE})
print("BRANCH POST:", s, json.dumps(res)[:300])
assert s in (201, 422), res
# 2. upload files
results = {}
for local, repo_path in FILES:
    with open(f"{CK}/{local}", "rb") as f:
        data = f.read()
    # get current blob sha for edits (new files 404 -> no sha)
    s0, cur = req("GET", f"/repos/{REPO}/contents/{repo_path}?ref={BASE}")
    payload = {"message": f"ink dialogue (i): live DialogueBox Ink wiring — {repo_path}",
               "content": base64.b64encode(data).decode(), "branch": BRANCH}
    if s0 == 200 and isinstance(cur, dict) and cur.get("sha"):
        payload["sha"] = cur["sha"]
    s, res = req("PUT", f"/repos/{REPO}/contents/{repo_path}", payload)
    print(f"PUT {repo_path}: {s} sha={res.get('content', {}).get('sha', '')[:12] if isinstance(res, dict) else res}")
    assert s in (200, 201), res
    results[repo_path] = {"status": s, "sha": res.get("content", {}).get("sha"), "size": len(data)}
with open(f"{CK}/pr418-upload.json", "w") as f:
    json.dump(results, f, indent=2)
# 3. open PR
body = """ink dialogue (i): live DialogueBox Ink wiring — truck-start story + choices

Step (i), first PR. Audit first (all verified on main 91386dae): truck
start already spawns in sector0_truck; Phase A (cave <-> neon) done in
TS + Tiled JSON; all 46 FULL_WORLD keys exist; the compiled Ink story
region1-truck-start.json already existed with knots mom_truck ->
house_1f -> house_2f_clock -> rival_house -> route_rescue -> lab ->
mom_boots -> END — but NOTHING played it: DialogueBox had 0 inkjs
refs and inkjs was an unused dependency.

This PR wires it live:
- src/lib/inkStory.ts (new): InkSession driver over inkjs — speaker
  split, knot-scoped (default) + full-story modes, declared-var
  reads, createInkSession null-fallback (never an empty box).
- src/components/game/InkDialogueBox.tsx (new): drives DialogueBox
  line-by-line; choices render as a vertical option list in the same
  window (FireRed multichoice shape, not a popup).
- src/components/game/DialogueBox.tsx: additive options?/onOption?
  props (undefined = old behaviour, untouched).
- src/world/WorldEngine.tsx: inkDialog state + render branch; NPC
  talk plays npc.inkStory/inkKnot, else plain dialog[] fallback;
  finishInkDialog records set flags as ink:<story>:<flag>.
- src/world/FullWorldMaps.ts: truck Mom (mom_truck) plays the
  mom_truck knot live. Same two lines, verbatim. Sprint Boots grant
  unaffected (keys on mom/mom_house, not mom_truck).
- src/lib/inkStory.test.ts (new): vitest — speaker split, null
  fallbacks, mom_truck scoped play, house_2f_clock (clock_set),
  full-story walk with the 5-starter choice to END (all 3 flags).
- docs/region1-ink-dialogue-20261113.md (new): audit + how-to-add.

Audit notes: Phase B content still owed (dojo_4-8 leaders, Elite
Four/Champion on mainframe_plateau, later wild pools — teams are a
Mars gap). .ink/.json drift found, NOT changed (locked content):
lab knot says "Route Topaz" in the .ink but "Route 1.0" in the
compiled JSON; JSON is the runtime source of truth.

PR-only, 0 file deletions, no force-push. Manual secret check done;
no gitleaks claim. Merge stays with the parent run.
"""
s, res = req("POST", f"/repos/{REPO}/pulls",
             {"title": "ink dialogue (i): live DialogueBox Ink wiring — truck-start story + choices",
              "head": BRANCH, "base": "main", "body": body})
print("PR POST:", s)
print(json.dumps(res, indent=2)[:2000])
with open(f"{CK}/pr418-open.json", "w") as f:
    json.dump({"status": s, "result": res}, f, indent=2)
