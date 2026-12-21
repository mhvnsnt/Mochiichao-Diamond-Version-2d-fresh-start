#!/usr/bin/env python3
"""Resume disc push in batches. Branch already exists; skip files whose git
blob sha already matches the branch tree. Usage: disc_push_batch.py docs|small|large
Credential via connector surrogate pattern (never printed)."""
import base64, hashlib, json, os, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/ui-art-disc-archive-20261027"
UIART = "/home/hatch/workspace/mochiichao-work/ui-art"
PHONE = "/home/hatch/workspace/phone-repro"
SNOW = "/home/hatch/workspace/snow-repro"
MODE = sys.argv[1]
assert MODE in ("docs", "small", "large")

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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=300) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}

def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()

st, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
main_sha = main["commit"]["sha"]
st, tree = call("GET", f"/repos/{OWNER}/{REPO}/git/trees/{main_sha}?recursive=1")
main_paths = set(e["path"] for e in tree.get("tree", []))
st, bref = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
bsha = bref["object"]["sha"]
st, btree = call("GET", f"/repos/{OWNER}/{REPO}/git/trees/{bsha}?recursive=1")
branch_blobs = {e["path"]: e["sha"] for e in btree.get("tree", [])}
print("BRANCH_HEAD:", bsha, "BRANCH_ENTRIES:", len(branch_blobs), flush=True)

cands = []
for b in sorted(os.listdir(UIART)):
    lp = os.path.join(UIART, b)
    if not os.path.isfile(lp) or b == ".disk-test-20261027.txt":
        continue
    if os.path.getsize(lp) == 0:
        continue
    dest = f"docs/ui-art-options/{b}"
    if dest in main_paths:
        continue
    cands.append((lp, dest))
for name in sorted(os.listdir(PHONE)):
    lp = os.path.join(PHONE, name)
    if os.path.isfile(lp):
        dest = f"docs/ui-art-options/phone-repro/{name}"
        if dest not in main_paths:
            cands.append((lp, dest))
for name in sorted(os.listdir(SNOW)):
    lp = os.path.join(SNOW, name)
    if os.path.isfile(lp):
        dest = f"docs/ui-art-options/snow-repro/{name}"
        if dest not in main_paths:
            cands.append((lp, dest))

def keep(lp, dest):
    ext = os.path.splitext(lp)[1].lower()
    size = os.path.getsize(lp)
    if MODE == "docs":
        return ext in (".md", ".json", ".py", ".txt", ".log", ".mjs", ".html", ".css")
    if MODE == "small":
        return ext not in (".md", ".json", ".py", ".txt", ".log", ".mjs", ".html", ".css") and size < 1000000
    return ext not in (".md", ".json", ".py", ".txt", ".log", ".mjs", ".html", ".css") and size >= 1000000

todo, skipped = [], 0
for lp, dest in cands:
    if not keep(lp, dest):
        continue
    with open(lp, "rb") as fh:
        data = fh.read()
    if branch_blobs.get(dest) == blob_sha(data):
        skipped += 1
        continue
    todo.append((lp, dest, data))
print(f"MODE {MODE}: TODO {len(todo)} SKIPPED_ALREADY_ON_BRANCH {skipped} BYTES {sum(len(d) for _, _, d in todo)}", flush=True)
ok, fail = 0, []
for lp, dest, data in todo:
    st, res = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{dest}",
                   {"message": f"UI Art disc archive: add {os.path.basename(dest)} (additive only, 0 deletions)",
                    "content": base64.b64encode(data).decode(), "branch": BRANCH})
    if st in (200, 201):
        ok += 1
        print("UPLOADED", dest, len(data), flush=True)
    else:
        fail.append((dest, st, res))
        print("FAILED", dest, st, res, flush=True)
print(f"MODE {MODE} DONE: OK {ok} FAIL {len(fail)}", flush=True)
