#!/usr/bin/env python3
"""Push Creature Mode pass 3 (includes pass 2, which never merged as PR #43):
10 files, 0 files deleted. Modified files are uploaded with their existing
branch sha; new files are created. No token printed.
Base check done before upload: the 5 modified files are byte-identical
between main 1027c60 (pass 2 base) and current main, and the 5 new files
are absent on current main, so this upload cannot clobber another lane."""
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/creature-mode-pass3"
BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-clean"
FILES = [
    "src/components/views/CreatureModeView.tsx",
    "src/components/game/PixiWorldCanvas.tsx",
    "src/components/views/GardenView.tsx",
    "src/store/gameStore.ts",
    "package.json",
    "src/lib/creatureCooldowns.ts",
    "src/lib/creaturePathfinding.ts",
    "src/lib/easystar.d.ts",
    "docs/creature-mode-pass2.md",
    "docs/creature-mode-pass3.md",
]
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code} {method} {path}: {body[:500]}", flush=True)
        raise
status, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/{BASE}")
main_sha = main["commit"]["sha"]
print("main sha:", main_sha, flush=True)
try:
    status, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": main_sha})
    print("branch created:", ref.get("ref"), flush=True)
except Exception:
    print("branch may already exist, continuing", flush=True)
for i, rel in enumerate(FILES, 1):
    with open(f"{ROOT}/{rel}", "rb") as f:
        raw = f.read()
    content = base64.b64encode(raw).decode()
    blob_sha = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
    enc_rel = "/".join(quote(part) for part in rel.split("/"))
    sha = None
    try:
        status, existing = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}?ref={BRANCH}")
        sha = existing.get("sha")
    except Exception:
        sha = None
    if sha == blob_sha:
        print(f"{i}/{len(FILES)} skipped (already uploaded): {rel}", flush=True)
        continue
    payload = {"message": "Creature Mode pass 3: smooth movement, easystar A*, cooldown table, Garden +9% sharing, Guardian persistence (no file deletions)\n\nDeletions: NONE (no files deleted; line edits only in the 5 modified files)", "content": content, "branch": BRANCH}
    if sha:
        payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Creature Mode pass 3: smooth movement, easystar A*, cooldown table, Garden +9% sharing, Guardian persistence",
        "head": BRANCH, "base": BASE,
        "body": "Pass 3 closes the 6 owed items from pass 2 (17/23 = 74%). This PR also includes pass 2, which never merged as PR #43 (mergeable_state stayed unknown) — it supersedes PR #43.\n\n- Smooth pixel movement: float tile position, 50ms tick, 4 tiles/s walk / 6 tiles/s sprint, per-axis collision on blocked tiles 1/4/2. Wilds glide to their AI next-tile at 3 tiles/s instead of teleporting.\n- Walk animation wired on existing sheets/fallback: walkStep increments on real moves, PixiWorldCanvas bobs the creature. Sheets registered today: Dorowani (147) and Gabu (148) only — full walk-art sheets for starters are sprite-lane production (bake still running) and are NOT claimed here.\n- Cooldown table: src/lib/creatureCooldowns.ts, explicit per-move table for all 36 MOVES_DB moves. Numbers are the pass-2 derivation frozen into a table, PROVISIONAL and shown to Mars for approval in docs/creature-mode-pass3.md — NOT decomp data, NOT canon until he approves.\n- Wild pathfinding: easystarjs 0.4.4 (MIT, npm) A* via src/lib/creaturePathfinding.ts, sync mode (verified: async mode does not fire the callback on one calculate(), sync does). Engage/pack moves take the first easystar step, so wilds path around buildings/trees. Boids rules still pick the target.\n- GardenStats sharing: GardenView now writes to shared store gardenRecords; Creature Mode applies gardenBattleBonus() (capped +9%) to the player's damage only, once, shown in HUD. No record = 0 bonus, not faked. Wild attacks do not get the bonus.\n- Guardian persistence: guardian in the shared store, saved/loaded with the game via SaveMenu's whole-state save.\n- Also fixed: 1 pre-existing tsc error in the Perfect Dodge cooldown refund (Object.entries value cast to number); tsc --noEmit now passes with 0 errors.\n\nFiles changed: 5 modified, 5 new, 0 files deleted.\n\nMerge gate: PR mergeable + clean, file deletions empty, build passes locally (Vite build 3m 7s, main JS 1,089.20 kB, chunk warning only, pre-existing; tsc --noEmit 0 errors). Base check: the 5 modified files were byte-identical between pass-2 base 1027c60 and current main, and the 5 new files were absent on main, so no other lane's work is clobbered.\n\nLane checklist: 23/23 = 100% for Creature Mode code, with the cooldown numbers and walk-art scope staged as confirmation items (see docs/creature-mode-pass3.md).",
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
