#!/usr/bin/env python3
"""Lint fix PR: places.ts binary-woods apostrophe — 1 line, 0 deletions of files.
PR-only via GitHub Contents API. Never git push from any clone.
Base blob verified: src/lib/tilesets/places.ts on live main = 3561b326fb25b205eb902483d51832b0892ae30d
(the same blob as the 3573 snapshot the gate ran on). Abort on any drift.
DO NOT MERGE in this script — lint is still red (26 unmasked pre-existing errors), so the merge gate is NOT met. This script only opens the PR."""
import base64, hashlib, json, sys, urllib.error, urllib.request
from urllib.parse import quote

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/lint-fix-places-dark-forest-20261028"
FILE = "src/lib/tilesets/places.ts"
BASE_BLOB = "3561b326fb25b205eb902483d51832b0892ae30d"
FIXED = "/home/hatch/workspace/mochiichao-work/pages-build/tarball-20261028-0950/Mochiichao-Diamond-Version-2d-fresh-start-3573e63d4f02ee7c935f94613d11a2767eb36918/src/lib/tilesets/places.ts"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1000-pr.json"

PR_TITLE = "Lint fix: binary-woods placeName apostrophe in places.ts (1 line)"
PR_BODY = """Fixes the 1 remaining `tsc --noEmit` error on main, found by the 2026-10-28 09:50 autonomous-continue build gate.

## Change (src/lib/tilesets/places.ts, line 23, 1 line, 0 files deleted)
- `placeName: 'The Dark Forest's` -> `placeName: "The Dark Forest's"`

The unescaped apostrophe inside a single-quoted string terminated the string early (TS1005: ',' expected). The fix is punctuation only — NOT a rename: the place is still The Dark Forest's. Double quotes match the neighbouring apostrophe names in the same file (Aeon's Lab, Castagnoli Island — Luigi's Reserve).

## Gate (run on the 0950 snapshot, whose places.ts blob is byte-identical to live main's)
- `npx tsc --noEmit`: STILL exit 2 — but NOT because of this file. See "Unmasked errors" below. DO NOT MERGE on a lint-green claim.
- `npm run validate:reference`: PASS (exit 0)
- `vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/`: PASS (exit 0, dist index-klOb417Y.js — same JS name as the pre-fix build)
- places.ts is not imported by the bundle (no import matches in src), so Vite built even with the error; this fix removes the syntax error, it does not change the built output.

## Unmasked errors (found by this fix — the 09:50 run's "exactly 1 error" was a masking artifact)
Reproduced twice: with the broken places.ts, tsc reports exactly 1 error (TS1005 in places.ts); with this fix, tsc reports 26 errors, 0 in places.ts. The syntax error masked the rest.
- 25 errors in docs/title-lane-archive/** (archived work intermediates, PR #333): TS2307 missing modules (titleBiomes, titleAnimations, titleActionShots, titleCardEffects, titleCryGate, StdWindow, OpenSourceAssetPicker, startScreenPreset, introVideoExport, openSourceAssets, ./TitleScene).
- 1 error in real game code: src/components/IntroSequence.tsx(471,174) TS2304 Cannot find name 'PINNED_SUBTITLE_FONT' (used in a style, never defined/imported in that file).
These 26 are pre-existing on main, NOT introduced by this PR. Next step (not this PR): fix IntroSequence PINNED_SUBTITLE_FONT and decide the docs-archive question (fix the archive files, or exclude docs/title-lane-archive from the lint program) — that decision is for the next gate run, not silently bundled here.

## Not in this PR
- No Pages publish (separate step, only after this merges and a fresh head-pinned build passes).
- No other files, no renames, no deletions.
"""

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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:800]}", flush=True)
        raise

def blob_sha(content: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest()

def main():
    _, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
    main_sha = main["commit"]["sha"]
    print("LIVE MAIN HEAD:", main_sha, flush=True)
    try:
        call("POST", f"/repos/{OWNER}/{REPO}/git/refs",
             {"ref": f"refs/heads/{BRANCH}", "sha": main_sha})
        print("BRANCH CREATED:", BRANCH, flush=True)
    except urllib.error.HTTPError as e:
        if e.code != 422:
            raise
        print("BRANCH ALREADY EXISTS — checking it points at live main", flush=True)
        _, ref = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
        assert ref["object"]["sha"] == main_sha, "existing branch is NOT at live main — aborting"
    _, cur = call("GET", f"/repos/{OWNER}/{REPO}/contents/{quote(FILE)}?ref={quote(BRANCH)}")
    assert cur["sha"] == BASE_BLOB, (
        f"CONFLICT: places.ts on branch differs from verified base "
        f"(branch {cur['sha']} vs base {BASE_BLOB}) — another lane touched it. Aborting.")
    print("NO CONFLICT: branch file matches verified base blob", flush=True)
    with open(FIXED, "rb") as f:
        new_content = f.read()
    assert b'placeName: "The Dark Forest\'s"' in new_content
    assert b"placeName: 'The Dark Forest's" not in new_content
    _, put = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{quote(FILE)}",
                  {"message": "Lint fix: binary-woods placeName apostrophe (1 line, double quotes per neighbours)",
                   "content": base64.b64encode(new_content).decode(),
                   "sha": cur["sha"], "branch": BRANCH})
    print("UPLOADED:", put["content"]["sha"], put["commit"]["sha"], flush=True)
    assert put["content"]["sha"] == blob_sha(new_content), "uploaded blob sha mismatch"
    _, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls",
                 {"title": PR_TITLE, "head": BRANCH, "base": "main", "body": PR_BODY})
    print("PR:", pr["number"], pr["html_url"], "state:", pr["state"], flush=True)
    with open(OUT, "w") as f:
        json.dump({"pr": pr["number"], "url": pr["html_url"], "state": pr["state"],
                   "branch": BRANCH, "base_main": main_sha,
                   "upload_commit": put["commit"]["sha"]}, f, indent=2)
    _, files = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{pr['number']}/files")
    print("PR FILES:", [(x["filename"], x["additions"], x["deletions"], x["status"]) for x in files], flush=True)
    assert len(files) == 1 and files[0]["filename"] == FILE
    assert files[0]["deletions"] == 1 and files[0]["additions"] == 1, "expected exactly +1/-1"
    _, pr2 = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{pr['number']}")
    print("MERGEABLE:", pr2.get("mergeable"), "STATE:", pr2.get("mergeable_state"), flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
