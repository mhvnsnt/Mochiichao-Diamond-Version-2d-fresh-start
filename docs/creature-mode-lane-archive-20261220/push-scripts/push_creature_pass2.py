#!/usr/bin/env python3
"""Push Creature Mode pass 2: 2 modified files + 1 new doc. No other files.
Modified files are uploaded with their existing branch sha; the doc is new.
No token printed."""
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/creature-mode-pass2"
BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-clean"
FILES = [
    "src/components/views/CreatureModeView.tsx",
    "src/components/game/PixiWorldCanvas.tsx",
    "docs/creature-mode-pass2.md",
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
    payload = {"message": "Creature Mode pass 2: real-time loop, stamina, cooldowns, dodge, wild AI, canonical damage, capture, XP (no file deletions)\n\nDeletions: NONE", "content": content, "branch": BRANCH}
    if sha:
        payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Creature Mode pass 2: real-time loop, wild AI, canonical damage, capture, XP",
        "head": BRANCH, "base": BASE,
        "body": "Pass 2 over pass 1 (tile-step + dummy + bp/2 damage).\n\n- Held-key movement, sprint stamina (8/s drain, 12/s refill), per-move cooldowns (prototype derivation from MOVES_DB, labelled in code — canonical table still owed)\n- Dodge exactly 250ms i-frames, Perfect Dodge refunds 50% of remaining cooldowns, Q hop, 2000ms tag-switch cooldown\n- 5 wilds (skittish/territorial/pack/curious) with 900ms temperament AI, telegraphed 600ms attacks, rendered in-world via PixiWorldCanvas wilds prop\n- Damage uses the same structure as BattleView (STAB 1.5, type multiplier, crit 1.5 at 6%, roll 85-100), no second damage table\n- Luigi Cube capture with Trainer Mode math, defeat XP via engine.gainExp, shared save/party HP\n- docs/creature-mode-pass2.md with Pokemon-first mapping and counted lane checklist: 17/23 = 74% done, 6 owed (smooth pixel movement, walk sprites, canonical cooldown table, easystar A*, GardenStats +9% sharing, Guardian persistence)\n\nFiles changed: 2 modified, 1 new doc. Deletions: NONE (no files deleted).\n\nMerge gate: PR mergeable + clean, diff deletions empty, build passes locally (Vite build passed in clean worktree from main 1027c60).",
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
