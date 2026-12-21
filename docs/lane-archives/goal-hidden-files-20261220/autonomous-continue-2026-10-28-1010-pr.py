#!/usr/bin/env python3
"""IntroSequence PINNED_SUBTITLE_FONT import fix — 1 line, 0 deletions of files.
PR-only via GitHub Contents API. Never git push from any clone.
Base blob verified: src/components/IntroSequence.tsx on live main = f309f2a4e911236ef872ec4226e9cb08de54f8f6
(identical blob in the 0950 gate snapshot, whose tsc run below was done).
DO NOT MERGE in this script — tsc is still red on 25 pre-existing
docs/title-lane-archive errors, so the merge gate is NOT met. This script only opens the PR."""
import base64, hashlib, json, sys, urllib.error, urllib.request
from urllib.parse import quote

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/lint-fix-introsequence-subtitle-font-20261028"
FILE = "src/components/IntroSequence.tsx"
BASE_BLOB = "f309f2a4e911236ef872ec4226e9cb08de54f8f6"
FIXED = "/home/hatch/workspace/mochiichao-work/pages-build/tarball-20261028-0950/Mochiichao-Diamond-Version-2d-fresh-start-3573e63d4f02ee7c935f94613d11a2767eb36918/src/components/IntroSequence.tsx"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1010-pr.json"

PR_TITLE = "Lint fix: import PINNED_SUBTITLE_FONT in IntroSequence.tsx (1 line)"
PR_BODY = """Fixes the 1 remaining `tsc --noEmit` error in real game code, unmasked by PR #499's places.ts fix.

## Change (src/components/IntroSequence.tsx, line 10, 1 line, 0 files deleted)
- `import { fontById } from "../lib/fonts";` -> `import { fontById, PINNED_SUBTITLE_FONT } from "../lib/fonts";`

Line 471 uses `PINNED_SUBTITLE_FONT` for the locked TITLE render's DIAMOND VERSION subtitle (same coordinates as the synced copy in `src/components/game/TitleStartScreen.tsx:236`, which already imports it from `../../lib/fonts`). The constant itself is exported from `src/lib/fonts.ts:118` (`'"Trebuchet MS", "Segoe UI", system-ui, sans-serif'`) and already imported by `src/lib/menuEditor.ts:38` — IntroSequence was the only user missing the import. No value guessed, no behaviour change: the locked title already rendered with this stack via the synced copy's path, and the editor-config branch at IntroSequence:522/575 already resolves the same pinned stack through `subtitleFontStack()`.

## Gate (run on the 0950 gate snapshot, whose IntroSequence blob is byte-identical to live main's, with the places.ts fix also applied)
- `npx tsc --noEmit`: STILL exit 2 — but with 0 errors in src/. See "Remaining errors" below. DO NOT MERGE on a lint-green claim.
- `npm run validate:reference`: PASS (exit 0)
- `npx vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/`: PASS (exit 0, 55.33s, dist index-lnUdfsiN.js)

## Remaining errors (all pre-existing, none from this PR)
With both this fix and #499 applied, tsc reports exactly 25 errors, ALL in `docs/title-lane-archive/**` (TS2307 missing modules in archived work intermediates from PR #333: batch1-title-anim TitleScene 2, title-creatures-9-work StartScreenCreator/TitleScene variants 6+3+4+4+5, title-creatures-9-staging TitleCreatureFigure 1). 0 errors in src/, 0 in places.ts, 0 in IntroSequence.

## Next step (not this PR)
Decide the docs/title-lane-archive question before either #499 or this PR merges: fix the 7 archive files, exclude `docs/title-lane-archive` from the lint program (tsconfig currently has no include/exclude, so tsc covers docs/), or scope the lint gate to src/. That decision changes the gate for every lane, so it is recorded as the next segment, not silently bundled here.

## Not in this PR
- No Pages publish (separate step, only after #499 + this PR merge and a fresh head-pinned build passes).
- No other files, no renames, no deletions. Independent of #499 (different file, no conflict).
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
        f"CONFLICT: IntroSequence.tsx on branch differs from verified base "
        f"(branch {cur['sha']} vs base {BASE_BLOB}) — another lane touched it. Aborting.")
    print("NO CONFLICT: branch file matches verified base blob", flush=True)
    with open(FIXED, "rb") as f:
        new_content = f.read()
    assert b'import { fontById, PINNED_SUBTITLE_FONT } from "../lib/fonts";' in new_content
    assert b'import { fontById } from "../lib/fonts";' not in new_content
    _, put = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{quote(FILE)}",
                  {"message": "Lint fix: import PINNED_SUBTITLE_FONT in IntroSequence.tsx (1 line, matches TitleStartScreen)",
                   "content": base64.b64encode(new_content).decode(),
                   "sha": cur["sha"], "branch": BRANCH})
    print("UPLOADED:", put["content"]["sha"], put["commit"]["sha"], flush=True)
    assert put["content"]["sha"] == blob_sha(new_content), "uploaded blob sha mismatch"
    assert put["content"]["sha"] == "06c106ba84cfc626180505f1bd2b2a65ca884946", "patched blob mismatch vs gate snapshot"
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
