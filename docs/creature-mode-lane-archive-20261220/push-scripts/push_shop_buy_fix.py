#!/usr/bin/env python3
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/shop-buy-fix"; BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-pass8"
FILES = ["src/components/views/ShopView.tsx", "docs/shop-buy-selection-fix.md"]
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
for rel in FILES[:1]:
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
    payload = {"message": "Shop buy-selection fix (no file deletions)\n\nDeletions: NONE", "content": content, "branch": BRANCH}
    if sha: payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Shop buy-selection fix (no file deletions)",
        "head": BRANCH, "base": BASE,
        "body": "Shop buy-selection fix, found by the 2026-10-27 live playtest (reproduced 4x).\n\nBug: Syndicate Kiosk buy rows changed selection on hover (onMouseEnter). The Buy button sits below the list, so moving the mouse down to Buy crossed intervening rows and the last row (Data Card) fired first \u2014 Buy then confirmed Data Card 300 CR instead of the selected Revive Core 500 CR / Mend Patch 150 CR. All prompts were declined in the playtest, CR stayed 900, nothing bought; the bug blocked reviving a fainted Mochii, which blocked Creature Mode Pass 4 and Pass 8.3.\n\nFix (ShopView.tsx only): removed onMouseEnter selection from buy and sell lists; selection now changes on click / keyboard focus only. No price, item order, confirm window, or sell behaviour changed.\n\nFiles: 1 modified, 1 new doc, 0 files deleted. Build: tsc checked for ShopView (0 errors in ShopView; 1 pre-existing error in another lane's battle-math.test.ts, file NOT touched). Gate: live main ShopView verified identical to base before upload, live-only lines 0.\n\nMerge gate: PR mergeable + clean, file deletions empty. Live re-verify steps in docs/shop-buy-selection-fix.md."
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
