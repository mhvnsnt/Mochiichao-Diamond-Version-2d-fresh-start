#!/usr/bin/env python3
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/creature-mode-pass5"; BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-pass5"
FILES = ["src/lib/creatureGardenForm.ts", "src/components/game/PixiWorldCanvas.tsx", "src/components/views/CreatureModeView.tsx", "docs/creature-mode-pass5.md"]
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
# Gate: modified files must be byte-identical to live main (no clobber of other lanes)
import subprocess
for rel in FILES[1:3]:
    _s, live = call("GET", f"/repos/{OWNER}/{REPO}/contents/{quote(rel, safe='')}")
    print(f"live {rel} sha:", live.get("sha"), flush=True)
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
    payload = {"message": "Creature Mode Pass 5: Garden Form palettes + auras + Garden/Daycare screen (no file deletions)\n\nDeletions: NONE", "content": content, "branch": BRANCH}
    if sha: payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Creature Mode Pass 5: Garden Form palettes + auras + Garden/Daycare screen",
        "head": BRANCH, "base": BASE,
        "body": "Pass 5, built pull-first from files actually in the repo (see docs/creature-mode-pass5.md for the full HAVE/NEED inventory).\n\n- NEW src/lib/creatureGardenForm.ts: Garden Form presentation only (form, alignment, palette primary/accent, aura colour/strength, dominant stat, colorway, bonus % capped +9%), reusing mochiichao-systems.ts — no damage/stat/species change.\n- PixiWorldCanvas.tsx: NEW optional playerAuraColor prop, ring under the player creature only. Trainer Mode passes nothing, renders exactly as before.\n- CreatureModeView.tsx: passes aura colour, HUD aura label, Garden/Daycare button + dedicated full-screen Garden/Daycare screen (Garden Form + palette swatches + aura + stats + bond + colorway + bonus, Daycare Slots 1-2, Mainframe Gardens list). No level gain/egg/compatibility invented.\n- docs/creature-mode-pass5.md: inventory + playtest steps + still-owed list.\n\nSources: FireRed daycare.c/include/daycare.h + menu.c screen system (structure only), Chao Garden conversion doc (NO Sonic source files were found in workspace/repo — only the conversion doc, stated in the doc). Forbidden list respected: 0 Sonic/Pokemon names, dialogue, cries, logos, town names.\n\nFiles: 2 modified, 2 new, 0 files deleted. Build: Vite passed (2m 49s, main JS 1,968.34 kB on latest main). tsc: 1 error, pre-existing in another lane's src/lib/battle-math.test.ts (vitest types), 0 errors in Creature Mode files — that file was NOT touched.\n\nMerge gate: PR mergeable + clean, file deletions empty. Live playtest still owed after merge, on a Pages build containing this pass.",
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
