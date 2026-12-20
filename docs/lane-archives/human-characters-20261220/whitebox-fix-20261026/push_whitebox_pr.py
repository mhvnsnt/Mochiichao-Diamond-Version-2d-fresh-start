#!/usr/bin/env python3
"""PR the human-atlas white-box fix: 12 fixed atlas PNGs + method doc.
Updates existing files (content change, NOT deletions): each PUT carries the
file's current main blob sha. Branch from latest main, PR-only, no force-push.
"""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/human-atlas-whitebox-fix-20261026"
BASE = "main"
FIX_DIR = "/home/hatch/workspace/mochiichao-work/human-characters/whitebox-fix-20261026/fixed"
ATLASES = ["dojo-student", "garden-keeper", "krix", "liberation-front",
           "mom-black", "mom-east-asian", "mom-latina", "mom-white",
           "player-a", "shopkeeper", "syndicate-grunt", "tech-tinkerer"]
DOC = "/home/hatch/workspace/mochiichao-work/human-characters/whitebox-fix-20261026/METHOD-20261026.md"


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
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:600]}", flush=True)
        raise


def main():
    _, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/{BASE}")
    main_sha = main["commit"]["sha"]
    print("main sha:", main_sha, flush=True)
    _, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs",
                  {"ref": f"refs/heads/{BRANCH}", "sha": main_sha})
    print("branch created:", ref["ref"], flush=True)
    files = []
    for a in ATLASES:
        repo_path = f"src/assets/human-characters/in-game-sheets/{a}-atlas-64x64.png"
        _, cur = call("GET", f"/repos/{OWNER}/{REPO}/contents/{repo_path}?ref={BASE}")
        with open(f"{FIX_DIR}/{a}-atlas-64x64.png", "rb") as f:
            content = base64.b64encode(f.read()).decode()
        _, res = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{repo_path}",
                      {"message": f"fix: cut light-grey background from {a} atlas (white-box fix)",
                       "content": content, "sha": cur["sha"], "branch": BRANCH})
        print(f"updated {repo_path} -> {res['content']['sha']}", flush=True)
        files.append(repo_path)
    with open(DOC, "rb") as f:
        doc_b64 = base64.b64encode(f.read()).decode()
    _, res = call("PUT", f"/repos/{OWNER}/{REPO}/contents/docs/human-atlas-whitebox-fix-20261026.md",
                  {"message": "docs: human atlas white-box fix method + verification (2026-10-26)",
                   "content": doc_b64, "branch": BRANCH})
    print("doc ->", res["content"]["sha"], flush=True)
    body = (
        "White-box fix for all 12 human in-game atlases (168 cells).\n\n"
        "Problem: every human atlas cell was 0.0% transparent — the cutter detected "
        "the light-grey background but never set it transparent, so the game drew "
        "the whole 64x64 square around every human in the world (the white box Mars "
        "saw in every playtest).\n\n"
        "Method (scripted, no hand edits, no chroma-key on figure pixels): per cell, "
        "seed = median of the 4 corner pixels; flood-fill from the cell border through "
        "pixels within RGB distance 20 of the seed; masked pixels get alpha=0, RGB untouched. "
        "Border-connected background only is removed, so interior light figure pixels are never eaten.\n\n"
        "Verification: 168/168 cells now transparent (Player A 43.5-79.2% per cell, "
        "was 0.0% everywhere); 0 figure pixels changed outside the mask (byte-identical check); "
        "eye-checked on dark background: Player A world_front, Mom Latina world_front, "
        "Shopkeeper world_front — figures intact, no background slab, no box. "
        "Originals preserved in the fix staging dir + git history (no file deleted, "
        "12 content updates + 1 new doc = 13 files, 0 deletions).\n\n"
        "NOT in this PR: creature sprite wiring (separate PR in flight) — this PR only "
        "fixes human atlases. No code changes, so the game build is unaffected except for "
        "the atlas asset bytes."
    )
    _, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls",
                 {"title": "Fix human atlas white box: cut background from all 12 atlases (168 cells)",
                  "head": BRANCH, "base": BASE, "body": body})
    print("PR:", pr["number"], pr["html_url"], flush=True)


if __name__ == "__main__":
    main()
