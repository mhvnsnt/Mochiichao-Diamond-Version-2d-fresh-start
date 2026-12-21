#!/usr/bin/env python3
"""Upload Human 432 art-ship Tier A + Tier B via GitHub Contents API, additions only.
Reads the inventory markdown written by the inventory agent, creates a branch
from main head b79529fc, uploads each file only if absent on that branch,
then opens a PR. No token printed. api.github.com only, no redirects."""
import base64, json, re, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE_SHA = "b79529fcfa6ece033c86f4c544daed6620a211dd"
BRANCH = "feature/human432-artship-20261027"
INV = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/human432-artship-inventory-2026-10-27.md"
LOCAL_ROOT = "/home/hatch/workspace/mochiichao-work/human-characters"
LOCAL_SHEETS = LOCAL_ROOT + "/in-game-sheets"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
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
        return e.code, {"body": e.read().decode(errors="replace")[:500]}

def parse_inventory():
    text = open(INV).read()
    files = []  # (local_path, repo_path)
    # Tier A: lines with [tag] `basename` (bytes) -> `dest`
    for m in re.finditer(r"- \[[^\]]+\] `([^`]+)` \(\d+ bytes\) → `([^`]+)`", text):
        files.append((LOCAL_SHEETS + "/" + m.group(1), m.group(2)))
    # Tier B: "- slug: local `relpath` exists=True (bytes) -> proposed `dest`"
    for m in re.finditer(r"- [a-z-]+: local `([^`]+)` exists=True \(\d+ bytes\) → proposed `([^`]+)`", text):
        files.append((LOCAL_ROOT + "/" + m.group(1), m.group(2)))
    # dedupe preserving order
    seen, out = set(), []
    for lp, rp in files:
        if rp not in seen:
            seen.add(rp); out.append((lp, rp))
    return out

def main():
    files = parse_inventory()
    print(f"parsed {len(files)} files", flush=True)
    # create branch
    status, out = req("POST", f"/repos/{REPO}/git/refs",
                      {"ref": f"refs/heads/{BRANCH}", "sha": BASE_SHA})
    print(f"branch create: {status} {out.get('ref', out)}", flush=True)
    if status not in (201, 422):
        print("BRANCH FAILED, aborting"); return 1
    uploaded, skipped, failed = [], [], []
    for lp, rp in files:
        # existence check on branch
        s, o = req("GET", f"/repos/{REPO}/contents/{rp}?ref={BRANCH}")
        if s == 200:
            skipped.append(rp); print(f"SKIP exists: {rp}", flush=True); continue
        try:
            raw = open(lp, "rb").read()
        except FileNotFoundError:
            failed.append((rp, "local missing")); print(f"FAIL local missing: {lp}", flush=True); continue
        s, o = req("PUT", f"/repos/{REPO}/contents/{rp}",
                   {"message": f"Human 432 art-ship: add {rp.split('/')[-1]}", "content": base64.b64encode(raw).decode(), "branch": BRANCH})
        if s in (201,):
            uploaded.append(rp); print(f"OK {rp} ({len(raw)} bytes)", flush=True)
        else:
            failed.append((rp, f"{s} {o}")); print(f"FAIL {rp}: {s} {o}", flush=True)
    print(json.dumps({"uploaded": len(uploaded), "skipped": len(skipped), "failed": failed}, indent=2))
    with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/human432_upload_result.json", "w") as f:
        json.dump({"uploaded": uploaded, "skipped": skipped, "failed": failed}, f, indent=2)
    return 0 if not failed else 2

if __name__ == "__main__":
    raise SystemExit(main())
