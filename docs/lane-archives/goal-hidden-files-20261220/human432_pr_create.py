#!/usr/bin/env python3
"""Create the Human 432 art-ship PR: upload manifest file to the branch, then open PR."""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/human432-artship-20261027"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data: r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:800]}

up = json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/human432_upload_result.json"))
files = up["uploaded"]
manifest_lines = [
 "# Human 432 art-ship manifest — 2026-10-27",
 "",
 "Ships the staged Human Characters 432 remainder to main, additions only, 0 deletions.",
 "Base at branch creation: main b79529fc. Branch: feature/human432-artship-20261027.",
 "",
 "## Counts (with the recount discrepancy stated plainly)",
 "",
 "- Art on main before this PR: 319/432 = 73.8% (38 atlas characters x 8 = 304 wired slots + 15 cleaned battle backs).",
 "- This PR adds 16 new atlases (15 back-only core characters + Ferry Captain), taking atlas characters 38 -> 54, i.e. art on main 319/432 -> 432/432 = 100% under the established atlas convention.",
 "- Files in this PR: 115 (99 Tier A segment files + 16 Tier B step-1 model sheets).",
 "- Step-count note: the brief's claimed 113 staged steps matches neither consistent convention. Segment-delta = 112 steps (99 Tier A files); strict file-absence = 128 steps (112 + 16 model sheets). Shipping Tier A + Tier B removes the ambiguity: every file absent from main for these 16 characters is now on the branch.",
 "- Wiring is NOT in this PR. Wiring follows in a separate PR on src/lib/humanSheets.ts (PR #265 pattern). Nothing here is wired or live until that PR merges and Pages is rebuilt (Pages publish is separately held).",
 "",
 "## Flags carried, not hidden",
 "",
 "- Ferry Captain: only the 8/8 b-file step-8 JSON ships (ferry-captain-step8-2026-10-26b.json); the 4/8 partial is superseded and does NOT ship. Ferry has no cleaned battle-back webp; its raw back ships under its own media-generation basename.",
 "- Garden Race Official: atlas cell named walk_back_step actually shows a right-side step (no true back-step frame exists); ships as-is.",
 "- Castagnoli: rose-default only; the staff battle-front special is a separate dramatic-only file, not the default and not an atlas cell.",
 "- Old Tamsin files: DO NOT USE / superseded, none shipped; only the Tamsen redesign (already on main) is current.",
 "- The 15 back-only step-8 JSONs record eye-check as 'PASS as draft' with Mars eye-check still owed; Ferry 8/8 is recorded as locked 2026-10-26 17:34 CDT. This PR ships Mars-confirmed lane art per the 2026-10-27 lane order; it does not re-adjudicate that JSON wording.",
 "",
 "## Files shipped (115)",
 "",
]
for f in files:
    manifest_lines.append(f"- {f}")
manifest = "\n".join(manifest_lines) + "\n"
mpath = "human-characters/HUMAN-LANE-432-ARTSHIP-MANIFEST-2026-10-27.md"
s, o = req("GET", f"/repos/{REPO}/contents/{mpath}?ref={BRANCH}")
if s == 200:
    print("manifest already on branch, skipping upload")
else:
    s, o = req("PUT", f"/repos/{REPO}/contents/{mpath}",
               {"message": "Human 432 art-ship manifest (115 files)", "content": base64.b64encode(manifest.encode()).decode(), "branch": BRANCH})
    print(f"manifest upload: {s} {o.get('content', {}).get('sha', o)}")
body = "\n".join([
 "Human 432 art-ship: staged remainder to main, additions only, 0 deletions.",
 "",
 "Art on main before: 319/432 = 73.8%. This PR adds 16 atlases (15 back-only core characters + Ferry Captain) + their source sheets and step-8 JSONs, taking atlas characters 38 -> 54 and art on main to 432/432 = 100% under the established atlas convention.",
 "",
 "Files: 115 total (99 Tier A segment files + 16 Tier B step-1 model sheets) + this manifest file = 116 files in the PR, all added, 0 deleted, 0 overwritten (every basename was verified absent from main before upload). Full file list is in human-characters/HUMAN-LANE-432-ARTSHIP-MANIFEST-2026-10-27.md on this branch.",
 "",
 "Recount note: the brief's claimed 113 staged steps matches neither consistent convention (segment-delta 112 steps; strict file-absence 128 steps). Tier A + Tier B ships every absent file for these 16 characters, so the count ambiguity does not survive this PR.",
 "",
 "Flags: Ferry b-file only (4/8 partial superseded, not shipped); Ferry has no cleaned battle-back webp (raw back ships under its own basename); Garden Race Official walk_back_step cell is a right-side step (ships as-is); Castagnoli rose-default only (staff = dramatic-only separate file); old Tamsin files DO NOT USE, none shipped; back-only step-8 JSONs record draft PASS wording (see manifest).",
 "",
 "Not in this PR: wiring (separate humanSheets.ts PR follows), Pages publish (held separately), PRs #279/#282/#256 (untouched).",
])
s, o = req("POST", f"/repos/{REPO}/pulls",
           {"title": "Human 432 art-ship: staged 16 characters to main (115 files + manifest, 0 deletions)",
            "head": BRANCH, "base": "main", "body": body})
print(f"PR create: {s}")
print(json.dumps(o, indent=2)[:3000])
