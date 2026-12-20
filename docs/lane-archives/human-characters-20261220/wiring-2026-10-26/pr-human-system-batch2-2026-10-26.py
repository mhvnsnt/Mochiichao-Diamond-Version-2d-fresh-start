#!/usr/bin/env python3
"""Human System Wiring Batch 2 PR via GitHub Contents API only.
Gate: validators + tsc strict + runtime smoke pass (see reconciliation
note); full Vite build + full-repo lint NOT run from the dirty work clone
and NOT claimed. This script CREATES the PR and reports mergeable status
only — it NEVER merges. No token printed. Additions only, 0 deletions.
Staged humanSheets.ts -> src/lib/humanSheetsBatch2.ts to avoid overwriting
the live src/lib/humanSheets.ts already on main."""
import base64
import json
import sys
import urllib.error
import urllib.request
from urllib.parse import quote

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/human-system-batch2-20261026"
LANE = "/home/hatch/workspace/mochiichao-work/human-characters/wiring-2026-10-26"
BUNDLE = [
    ("src/lib/humanSystem.ts", LANE + "/humanSystem.ts"),
    ("src/lib/humanSystemBatch2.ts", LANE + "/humanSystemBatch2.ts"),
    ("src/lib/humanSheetsBatch2.ts", LANE + "/humanSheets.ts"),
    ("src/lib/generated/human-system-batch2.json", LANE + "/dojo-elite-batch2.json"),
]

BODY = """Human System Wiring Batch 2 (STAGED modules only — NOT wired to the live game).

What lands (4 files, 0 deletions, 0 overwrites):
- NEW src/lib/humanSystem.ts — creator/crowd/dojo-elite/heal/clothing/proportions system wiring (22 units staged).
- NEW src/lib/humanSystemBatch2.ts — 8 creator presets, parents screen P1-P4 with independent parentsSkin, 8 dojos, Elite Four, 10 syndicate admin slots, teamMode fixed (default) / randomized (ephemeral, never persisted), heal shape, clothing 7 slots + 5 proprietary brands, save/settings shapes.
- NEW src/lib/humanSheetsBatch2.ts — 14-cell 64x64 atlas map (portrait 13, battle_back 12), 18 delivered atlases, trainer-card 8 badges. NOTE: staged humanSheets.ts is uploaded under this Batch2 name because src/lib/humanSheets.ts ALREADY EXISTS on main (the live game human loader) and must not be overwritten.
- NEW src/lib/generated/human-system-batch2.json — batch-2 data (dojo/elite teams, settings, save shape).

Coverage staged: creator presets 8/8 slots, parents screen 4/4 slots, dojo leaders 8/8 named + 7/8 fixed teams, Elite 4/4 named+teamed, admin slots 10/10 staged, fixed teams overall 11/24 leader slots, randomized as settings.teamMode (fixed default), heal shape 5/5, clothing 7/7 slots + 5/5 proprietary brands (prices placeholders), proportions 2/2 (World default Chibi, Battle default Full), save/settings shapes incl. independent parentsSkin and healPoint, sheet/atlas mapping 14/14 cells, 18/18 delivered atlases verified on disk.

Gate evidence (lane staging dir, this turn):
- validate-human-system.mjs: 16/16 PASS, 0 FAIL.
- validate-human-system-batch2.mjs: 50/50 PASS, 0 FAIL.
- TypeScript strict (tsc --noEmit --strict, staged modules): PASS.
- Runtime smoke (transpiled copies): 14/14 PASS (fixed dojo_5, fixed persisted / randomized ephemeral, dojo_8 awaiting, parents independent + fallback, proportions, Hex atlas cells, 8 badges).
- Drift reconciliation vs roster wins (003 AquariiOS, 005 Chromejaww, 038 Sproutle 55/68/64/45/55/31, 039 Shellguard, 040 Dreadtoise, Bug Catcher Rick = Squirmite #016): 0 stale IDs fixed, 0 staged files changed — 003/005 usages match roster, Dreadtoise name = 040 correct species, 038/039/016 do not occur as team members. Full note in lane staging (not uploaded): reconciliation-2026-10-26-1545.md.
- Version-lock check: docs/locked-versions.json/.md both 404 on main (registry gap, reported not assumed); no Razorgater/superseded asset is used in this batch.

NOT in this PR / NOT claimed:
- No App/BattleView/world import of these modules. Live wiring is 0% until a separate wiring pass imports them, this PR merges, the site publishes, and the result is verified live. Do NOT call this live.
- No Mars decisions made here: creator E-H identities, parents P1-P4 identities, dojo_8 team, Iwao placement (batch2 says Rock; step-8 note records Earth+Chrome — unresolved), Hex team, Mythar level/moves/reward, champion after Elite, named healer, hacker leader, clothing prices, crowd density.
- Full Vite build + full-repo lint (repo lint = tsc --noEmit) were NOT run from the dirty work clone and are NOT claimed. DO NOT MERGE until the merger runs the full build + full lint (or CI passes) AND mergeable is CLEAN. This PR is prepared gated, not merged.

Deletions: NONE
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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
            raw = resp.read().decode()
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as err:
        raw = err.read().decode()
        try:
            return err.code, json.loads(raw) if raw else {"raw": raw[:300]}
        except Exception:
            return err.code, {"raw": raw[:300]}


def enc(rel):
    return "/".join(quote(p) for p in rel.split("/"))


_, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
main_sha = main["commit"]["sha"]
print("main_sha:", main_sha, flush=True)

for rel, _local in BUNDLE:
    status, _data = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc(rel)}?ref=main")
    if status != 404:
        print(f"ABORT: new path already exists on main: {rel} (HTTP {status})", flush=True)
        sys.exit(2)
    print(f"404 OK (new): {rel}", flush=True)

status, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs",
                   {"ref": f"refs/heads/{BRANCH}", "sha": main_sha})
if status == 422:
    _, existing = call("GET", f"/repos/{OWNER}/{REPO}/branches/{BRANCH}")
    if existing.get("commit", {}).get("sha") != main_sha:
        print(f"ABORT: branch {BRANCH} already exists off a different base", flush=True)
        sys.exit(2)
    print(f"branch {BRANCH} already exists at main_sha, reusing", flush=True)
elif status not in (200, 201):
    print(f"ABORT: branch create HTTP {status}: {ref}", flush=True)
    sys.exit(2)
else:
    print(f"branch created: {BRANCH}", flush=True)

for rel, local in BUNDLE:
    with open(local, "rb") as fh:
        content = base64.b64encode(fh.read()).decode()
    status, data = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc(rel)}",
                        {"message": f"Add Human System Wiring Batch 2: {rel} (additions only)",
                         "content": content, "branch": BRANCH})
    if status not in (200, 201):
        print(f"ABORT: upload {rel} HTTP {status}: {data}", flush=True)
        sys.exit(2)
    print(f"uploaded: {rel}", flush=True)

status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls",
                  {"title": "Human System Wiring Batch 2 (staged modules only, NOT live-wired)",
                   "head": BRANCH, "base": "main", "body": BODY})
if status not in (200, 201):
    print(f"ABORT: PR create HTTP {status}: {pr}", flush=True)
    sys.exit(2)
print(f"PR: {pr.get('html_url')} number={pr.get('number')} mergeable={pr.get('mergeable')} mergeable_state={pr.get('mergeable_state')}", flush=True)
print("NOT MERGED — gated: full build + full lint + mergeable CLEAN required before merge.", flush=True)
