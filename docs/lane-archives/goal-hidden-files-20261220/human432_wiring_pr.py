#!/usr/bin/env python3
"""Create Human 432 wiring PR: upload draft humanSheets.ts to a new branch from current main, open PR."""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/human432-wiring-20261027"
DRAFT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/human432-wiring-draft-2026-10-27.ts"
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
        return e.code, {"body": e.read().decode(errors="replace")[:800]}
s, main = req("GET", f"/repos/{REPO}/branches/main")
base_sha = main["commit"]["sha"]
print("main head:", base_sha)
s, o = req("POST", f"/repos/{REPO}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": base_sha})
print("branch:", s, o.get("ref", o))
s, cur = req("GET", f"/repos/{REPO}/contents/src/lib/humanSheets.ts?ref={BRANCH}")
print("current humanSheets sha:", cur.get("sha"))
content = open(DRAFT, encoding="utf-8").read()
s, o = req("PUT", f"/repos/{REPO}/contents/src/lib/humanSheets.ts",
           {"message": "Human 432 wiring: wire remaining 16 characters (128 steps) into humanSheets.ts",
            "content": base64.b64encode(content.encode()).decode(), "branch": BRANCH, "sha": cur["sha"]})
print("upload:", s, o.get("content", {}).get("sha", o))
body = "\n".join([
 "Human 432 wiring: wire the remaining 16 characters into src/lib/humanSheets.ts, PR #265 pattern.",
 "",
 "Slots: 13 brand-new (announcer, cowboy, flame_tee, garden_race_official, hoshino, junkyard, lab_assistant, lin, logo_tee, pc_clerk, racing, terra, ferry_captain) + castagnoli, mythar (Champion Mythar, human), and hacker replaced from null slots with their new atlases = 16 characters x 8 steps = 128 steps. Wired total after this PR: 304 + 128 = 432/432 = 100%.",
 "",
 "Requires PR #286 (art-ship, merged) — all 16 atlas imports resolve on main after #286. Layouts per each atlas's own manifest: world 0-3, walk idle 4-7, step 8-11 (ROWS_WALK), battle 12, portrait 13, 4x4 grid. Tamsen custom slot untouched. Player A dialogue portrait STAYS withheld (eye drift). No boat_captain 'Capt. Neri' -> Ferry routing, no dockhand_juno -> Lark routing. Routes added only where an NPC id/name matches; no map NPC is invented here.",
 "",
 "Queued, not wired here: standalone battle backs for character-select (single battleCell holds the front only), exactly as in PR #265. Garden Race Official walk_back_step caveat carried (cell is a right-side step, ships as-is).",
 "",
 "Files: 1 changed (src/lib/humanSheets.ts), 0 deletions. No dialogue, town-name, trainer-team, or other-lane changes. No Pages publish.",
])
s, o = req("POST", f"/repos/{REPO}/pulls",
           {"title": "Human 432 wiring: wire remaining 16 characters (128 steps) into humanSheets.ts",
            "head": BRANCH, "base": "main", "body": body})
print("PR:", s, o.get("html_url", o), "number:", o.get("number"))
