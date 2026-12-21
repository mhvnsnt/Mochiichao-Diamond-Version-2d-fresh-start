#!/usr/bin/env python3
"""Open PR: GitHub Actions Pages deploy + preserved boot-sounds/quickest files.
Additions only, 0 deletions. Branch from live main verified via API."""
import base64, hashlib, json, os, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER, REPO = "mhvnsnt", "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "muse/pages-deploy-workflow-20261212"
EXPECTED_MAIN = "277164566d8266129ead9bf7825da28df746d805"
PRESERVED_DIR = os.path.expanduser("~/workspace/mochiichao-work/pages-build/preserved-staging")
PRESERVED = {
    "boot-sounds/boot-sound-option-a-two-note-chime.wav": "fde18a28a3173c02cf59535da5c4b14445f40bc8",
    "boot-sounds/boot-sound-option-b-rising-arpeggio.wav": "1fd2440cbcfe7ca279e84a5e6c316610ec88d281",
    "boot-sounds/boot-sound-option-c-melodic-logo.wav": "3ecc2dcfafcc5a90b368b46f9f026e2c29ba4233",
    "boot-sounds/index.html": "51eb6e6e6749b09e0b8204914e6718c874bba702",
    "quickest-2026-ways/index.html": "ec10b0d4d47756a42ae77af6d62f4f41ace1ff52",
}
WORKFLOW = """name: deploy-pages
# Publish the playable build to GitHub Pages on every merge to main.
# Why: this repo has no gh-pages branch and no Pages site configured
# (verified 2026-12-12: GET /pages and GET /branches/gh-pages both 404,
# live URL 404), so the game link Mars shares does not load. The old
# local publish flow (dist-only orphan gh-pages commit) also cannot run
# from the workspace right now (home disk quota exceeded on clone).
# This workflow is the standard producer route: GitHub builds from main
# and deploys; boot-sounds/ and quickest-2026-ways/ live in public/ so
# Vite copies them into dist on every build (preserved in every publish).
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: false
jobs:
  build:
    runs-on: ubuntu-latest
    env:
      NODE_OPTIONS: --max-old-space-size=6144
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "22"
          cache: npm
      - name: Install (lockfile)
        run: npm ci
      - name: Production build for Pages base path
        run: npx vite build --base=/Mochiichao-Diamond-Version-2d-fresh-start/
      - name: Verify preserved pages are in dist
        run: |
          test -f dist/index.html
          test -f dist/boot-sounds/index.html
          test -f dist/boot-sounds/boot-sound-option-b-rising-arpeggio.wav
          test -f dist/quickest-2026-ways/index.html
          ls dist/assets | head
      - uses: actions/upload-pages-artifact@v3
        with:
          path: dist
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
"""
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def call(method, path, payload=None, ok=(200,201)):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com"+path, data=data, method=method)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212")
    if data: req.add_header("Content-Type","application/json")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=120) as r:
            body=r.read(); return r.status, (json.loads(body.decode()) if body else {})
    except urllib.error.HTTPError as e:
        body=e.read().decode(errors="replace")[:600]
        if e.code in ok: return e.code, body
        print("HTTP ERROR",method,path,e.code,body,file=sys.stderr); raise

def blob_sha(data): return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\x00"+data).hexdigest()

_, main = call("GET", f"/repos/{OWNER}/{REPO}/commits/main")
assert main["sha"] == EXPECTED_MAIN, f"main moved: {main['sha']}"
base_tree = main["commit"]["tree"]["sha"]
print("main verified", main["sha"], "tree", base_tree, flush=True)
# branch must not already exist
try:
    st,_ = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
    print("BRANCH ALREADY EXISTS - abort"); sys.exit(2)
except urllib.error.HTTPError as e:
    assert e.code == 404, e.code
entries = []
files = {".github/workflows/deploy-pages.yml": WORKFLOW.encode()}
for rel, sha in PRESERVED.items():
    with open(os.path.join(PRESERVED_DIR, rel), "rb") as f: data = f.read()
    assert blob_sha(data) == sha, f"preserved hash mismatch {rel}"
    files[f"public/{rel}"] = data
print("preserved hashes verified", len(PRESERVED), flush=True)
for path, data in sorted(files.items()):
    _, blob = call("POST", f"/repos/{OWNER}/{REPO}/git/blobs",
                   {"content": base64.b64encode(data).decode(), "encoding": "base64"})
    if path.startswith("public/"):
        assert blob["sha"] == PRESERVED[path[len("public/"):]], path
    entries.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print("blob ok", path, blob["sha"][:12], len(data), flush=True)
_, tree = call("POST", f"/repos/{OWNER}/{REPO}/git/trees", {"base_tree": base_tree, "tree": entries})
print("tree", tree["sha"], flush=True)
msg = ("Add GitHub Actions Pages deploy workflow + preserved boot-sounds/quickest pages\n\n"
       "The repo has no gh-pages branch and no Pages site (both API 404,\n"
       "live URL 404 on 2026-12-12), so the playable build link does not\n"
       "load. This adds the standard deploy-pages workflow (build from\n"
       "main on every merge, base /Mochiichao-Diamond-Version-2d-fresh-start/)\n"
       "and puts the preserved boot-sounds/ (A/B/C + index) and\n"
       "quickest-2026-ways/ files under public/ so Vite copies them into\n"
       "dist on every build. Preserved blob SHAs verified identical to\n"
       "the last gh-pages publish. Additions only, 0 deletions.")
_, commit = call("POST", f"/repos/{OWNER}/{REPO}/git/commits",
                 {"message": msg, "tree": tree["sha"], "parents": [EXPECTED_MAIN]})
print("commit", commit["sha"], flush=True)
_, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs",
              {"ref": f"refs/heads/{BRANCH}", "sha": commit["sha"]})
print("ref", ref["ref"], ref["object"]["sha"], flush=True)
body = ("## What\n"
        "- `.github/workflows/deploy-pages.yml`: on every merge to `main` (plus manual dispatch), "
        "GitHub builds with `vite build --base=/Mochiichao-Diamond-Version-2d-fresh-start/` and deploys to GitHub Pages.\n"
        "- `public/boot-sounds/` (options A/B/C + index) and `public/quickest-2026-ways/index.html`: "
        "the preserved pages from the old gh-pages publishes, now in `public/` so Vite copies them into `dist` every build. "
        "Blob SHAs verified identical to the last publish.\n\n"
        "## Why\n"
        "Verified 2026-12-12 via API: no `gh-pages` branch, no Pages site configured, live URL returns 404 — "
        "the playable-build link does not load. Local dist publishing is also blocked (workspace disk quota). "
        "Actions deploy is the permanent fix: every merge republishes automatically.\n\n"
        "## After merge\n"
        "Enable Pages with source = GitHub Actions (API `POST /pages` build_type=workflow), then the workflow "
        "deploys and the live URL must be playtested by named step before anyone claims playable.\n\n"
        "Additions only: 6 files, 0 deletions. No secrets, no proprietary material (boot sounds are Mochiichao originals).")
_, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls",
             {"title": "Deploy playable build to GitHub Pages via Actions (+ preserved boot-sounds in public/)",
              "head": BRANCH, "base": "main", "body": body})
print(json.dumps({"pr": pr["number"], "url": pr["html_url"], "head_sha": pr["head"]["sha"]}))
# diff check: additions only
_, cmp_ = call("GET", f"/repos/{OWNER}/{REPO}/compare/main...{BRANCH}")
print(json.dumps({"ahead": cmp_["ahead_by"], "behind": cmp_["behind_by"],
                  "files": [{"f": f["filename"], "status": f["status"], "add": f["additions"], "del": f["deletions"]} for f in cmp_["files"]]}))
