#!/usr/bin/env python3
"""Finalize disc push: create PR (if none open) + verify branch tree vs intended set.
Credential via connector surrogate pattern (never printed)."""
import hashlib, json, os, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/ui-art-disc-archive-20261027"
UIART = "/home/hatch/workspace/mochiichao-work/ui-art"
PHONE = "/home/hatch/workspace/phone-repro"
SNOW = "/home/hatch/workspace/snow-repro"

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

intended = []
for b in sorted(os.listdir(UIART)):
    lp = os.path.join(UIART, b)
    if not os.path.isfile(lp) or b == ".disk-test-20261027.txt" or os.path.getsize(lp) == 0:
        continue
    dest = f"docs/ui-art-options/{b}"
    if dest not in main_paths:
        intended.append((lp, dest))
for name in sorted(os.listdir(PHONE)):
    lp = os.path.join(PHONE, name)
    if os.path.isfile(lp):
        dest = f"docs/ui-art-options/phone-repro/{name}"
        if dest not in main_paths:
            intended.append((lp, dest))
for name in sorted(os.listdir(SNOW)):
    lp = os.path.join(SNOW, name)
    if os.path.isfile(lp):
        dest = f"docs/ui-art-options/snow-repro/{name}"
        if dest not in main_paths:
            intended.append((lp, dest))
print("INTENDED:", len(intended), "bytes:", sum(os.path.getsize(lp) for lp, _ in intended), flush=True)

st, bref = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
bsha = bref["object"]["sha"]
st, btree = call("GET", f"/repos/{OWNER}/{REPO}/git/trees/{bsha}?recursive=1")
bblobs = {e["path"]: e["sha"] for e in btree.get("tree", [])}
ver_ok, ver_bad = [], []
for lp, dest in intended:
    with open(lp, "rb") as fh:
        data = fh.read()
    if bblobs.get(dest) == blob_sha(data):
        ver_ok.append(dest)
    else:
        ver_bad.append(dest)
print("BRANCH_HEAD:", bsha, flush=True)
print("VERIFY_OK:", len(ver_ok), "VERIFY_BAD:", len(ver_bad), flush=True)
for d in ver_bad:
    print("VERIFY_BAD", d, flush=True)

st, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
if isinstance(prs, list) and prs:
    print("PR_ALREADY_OPEN:", prs[0]["number"], prs[0]["html_url"], flush=True)
else:
    body = ("UI Art lane disc-to-repo archive (Mars 2026-10-27 disc-to-repo rule).\n\n"
            "Additive only: 0 file deletions, no overwrites of files already on main, "
            "no changes to the locked default title or locked v32 main menu, no code touched "
            "(docs/renders/proofs only, so no build is required for this PR).\n\n"
            f"Files added: {len(ver_ok)} (see Files changed). Excluded: test artifact "
            ".disk-test-20261027.txt, 0-byte gif, everything already on main, title-backgrounds "
            "(other lane), cutouts (other lane), font binaries (licence pending), and the "
            "build_cloud_asset.py regenerator (banned traced cloud).\n\n"
            "These files are NOT in-repo until this PR merges (confirmation standard: "
            "present on remote AND merged). Merge is Mars's call; this PR only opens the archive.\n")
    st, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls",
                  {"title": "UI Art disc archive: lane specs, renders, proofs (additive only, 0 deletions)",
                   "head": BRANCH, "base": "main", "body": body})
    print("PR_CREATED:", st, pr.get("number") if isinstance(pr, dict) else pr,
          pr.get("html_url") if isinstance(pr, dict) else "", flush=True)
    if isinstance(pr, dict):
        st, prget = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{pr['number']}")
        print("PR_MERGEABLE:", prget.get("mergeable"), "PR_MERGED:", prget.get("merged"),
              "PR_ADDITIONS:", prget.get("additions"), "PR_DELETIONS:", prget.get("deletions"),
              "PR_CHANGED_FILES:", prget.get("changed_files"), flush=True)
