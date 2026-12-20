#!/usr/bin/env python3
"""Push Creature Mode pass 4: 1 modified file + 1 new doc, 0 files deleted."""
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/creature-mode-pass4"; BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-pass4"
FILES = ["src/components/views/CreatureModeView.tsx", "docs/creature-mode-pass4.md"]
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json"); req.add_header("X-GitHub-Api-Version", "2022-11-28"); req.add_header("User-Agent", "Muse-GitHub-Api")
    if data: req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            body = resp.read().decode(); return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:500]}", flush=True); raise
status, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/{BASE}")
print("main sha:", main["commit"]["sha"], flush=True)
try:
    status, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": main["commit"]["sha"]})
    print("branch created:", ref.get("ref"), flush=True)
except Exception: print("branch may already exist, continuing", flush=True)
for i, rel in enumerate(FILES, 1):
    with open(f"{ROOT}/{rel}", "rb") as f: raw = f.read()
    content = base64.b64encode(raw).decode()
    blob_sha = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
    enc_rel = "/".join(quote(part) for part in rel.split("/"))
    sha = None
    try:
        status, existing = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}?ref={BRANCH}"); sha = existing.get("sha")
    except Exception: sha = None
    if sha == blob_sha: print(f"{i}/{len(FILES)} skipped: {rel}", flush=True); continue
    payload = {"message": "Creature Mode pass 4: hitstop 90ms, tag-team pack engagement, territorial strafe (no file deletions)\n\nDeletions: NONE", "content": content, "branch": BRANCH}
    if sha: payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Creature Mode pass 4: hitstop 90ms, tag-team pack engagement, territorial strafe",
        "head": BRANCH, "base": BASE,
        "body": "Pass 4 over pass 3 (23/23 = 100% code, PR #72 merged). Fan / mod pulls, mechanics only, no ROMs, patches, franchise files, art, or music copied.\n\n- Hitstop 90ms, HP drains AFTER hitstop: from sprite-art/arena-combat/ARENA-COMBAT-SPEC.md (treatment beats 250/90/300/400 ms, hitstop 90 ms default) and FAN-MECHANICS-SUMMARY.md (capped 90 ms). Movement tick freezes for 90 ms after a hit, then HP/defeat/XP apply. Damage 0 gets no hitstop.\n- Tag-team pack engagement (5 s): from pull-list #19 Pokemon Battle Advanced (real-time, tag-team wild fights, design note only). Attacking a pack wild engages packmates within 4 tiles for 5 s; they path to the player via easystar even outside normal range.\n- Territorial strafe: from fanMechanics AI (timed strafe / lateral movement). Territorial wild at distance 2-3 sidesteps 30% of AI ticks instead of always charging straight in.\n- Deliberately NOT wired, with reasons in docs/creature-mode-pass4.md: dash-pool 200 ms invulnerability (dodge is already 250 ms i-frames), speed compression 1.6-2.3 u/s (arena units, not world tiles — would slow movement from 4 tiles/s to under 2), softened type steps (would be a second damage table, which pass 2 removed).\n\nFiles changed: 1 modified, 1 new doc, 0 files deleted.\n\nMerge gate: PR mergeable + clean, file deletions empty, Vite build passes locally (2m 3s, main JS 1,134.01 kB, chunk warning only, pre-existing). tsc --noEmit: 2 errors, BOTH pre-existing in src/lib/battleTreatments.ts (lines 77, 166, readonly assignment) on main c34e5f80, 0 errors in Creature Mode files — that file is another lane's work and is NOT touched here.",
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
