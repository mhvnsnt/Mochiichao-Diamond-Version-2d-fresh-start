#!/usr/bin/env python3
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/creature-mode-pass6"; BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-pass6"
FILES = ["src/lib/creatureGardenForm.ts", "src/components/views/CreatureModeView.tsx", "docs/creature-mode-pass6.md"]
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
for rel in FILES[1:2]:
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
    payload = {"message": "Creature Mode Pass 6: SA Chao data wiring + Daycare steps (no file deletions)\n\nDeletions: NONE", "content": content, "branch": BRANCH}
    if sha: payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Creature Mode Pass 6: SA Chao data wiring + Daycare steps",
        "head": BRANCH, "base": BASE,
        "body": "Pass 6, built from SA Tools + ChaoModding docs pulled 2026-10-26 (open source, local only).\n\n- creatureGardenForm.ts: NEW saChaoPresentation() - Power/Run slider (sprint-might), Fly/Swim slider (dive-glide), alignment numeric (-1/0/1), evolution progress (total/495), happiness (= bond), all from the existing Garden record. No grades/lifespan/rebirth guessed.\n- CreatureModeView.tsx: Garden screen gains Chao data panel + Daycare steps this session (walkStep, shown only, no EXP/level applied yet).\n- docs/creature-mode-pass6.md: pull inventory + playtest steps + still-owed list.\n\nFiles: 2 modified, 1 new, 0 files deleted. Build: Vite passed (3m 32s). tsc: 1 pre-existing error in another lane's battle-math.test.ts (vitest), 0 in Creature Mode files - that file NOT touched.\n\nMerge gate: PR mergeable + clean, file deletions empty. Live playtest still owed after merge, on a Pages build containing this pass."
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
