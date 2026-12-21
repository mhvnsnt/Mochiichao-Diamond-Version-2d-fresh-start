#!/usr/bin/env python3
"""DISC-TO-REPO lane: Human / Title-BG / UI-Art, 2026-10-27.
PR-only, additions only, no deletions, no force-push, no humanSheets.ts.
Uses the approved surrogate credential pattern (no token handled/stored here).
Run: python3 ship-human-ui-20261027.py   (creates 2 branches + 2 PRs, leaves them UNMERGED:
full npm gate is blocked by disk space, so per the lane order these stay opened-but-ungated.)
"""
import base64, json, os, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER, REPO = "mhvnsnt", "Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"https://api.github.com/repos/{OWNER}/{REPO}"

def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    if data: req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            body = r.read().decode()
            return r.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:600]}", flush=True)
        raise

H = "/home/hatch/workspace/mochiichao-work/human-characters"
U = "/home/hatch/workspace/mochiichao-work/ui-art"
SHOW = f"{H}/dialogue-2026-10-26/show-sheets-2026-10-26"
SHOW_NEW = ["index-and-owed-lists-2026-10-26.md", "ink-dialogue-draft-admins-faye-2026-10-26.json",
    "ink-draft-owed-list-2026-10-26.md", "show-sheet-admins-2026-10-26.md",
    "show-sheet-dojo_3_tetsu-2026-10-26.md", "show-sheet-dojo_4_kenji-2026-10-26.md",
    "show-sheet-dojo_5_phantom-2026-10-26.md", "show-sheet-dojo_6_shizuku-2026-10-26.md",
    "show-sheet-dojo_7_homura-2026-10-26.md", "show-sheet-elite_1_umi-2026-10-26.md",
    "show-sheet-elite_2_gin-2026-10-26.md", "show-sheet-elite_3_hono-2026-10-26.md",
    "show-sheet-elite_4_yoru-2026-10-26.md", "show-sheet-iwao-carryover-2026-10-26.md",
    "show-sheet-iwao-revision-owed-2026-10-26.md", "show-sheet-nurse-faye-battle-2026-10-26.md"]
# NOTE: index-update-2026-10-26.md and show-sheet-rename-picks-2026-10-26.md are EXCLUDED:
# they already exist on main with different content (modifications, not additions).

HUMAN_MANIFEST = """# Human staged ship — manifest 2026-10-27 (disc-to-repo lane)

Additions only, 0 deletions. No wiring, no humanSheets.ts change (PR #288 wiring is
merged and is NOT duplicated here). No file in this batch overwrites a Mars-seen file.

## Art (src/assets/human-characters/in-game-sheets/) — 5 files
- media-generation-threequarter-logo-v1-0-2138d285-026e-489a-b44a-699c7f7a1891.webp — logo townsperson, three-quarter v1 (draft, eye-checked 2026-10-26)
- media-generation-threequarter-junkyard-v1-0-825816fc-a0a4-47e1-aa08-2e02e009c62f.webp — junkyard townsperson, three-quarter v1 (draft)
- media-generation-threequarter-castagnoli-rose-v-0-284f973f-7d4e-44e5-9423-c6f185c86fff.webp — Castagnoli rose version, three-quarter v1 (draft)
- player-a-portrait-2026-10-27-brown-eyes.webp — Player A portrait correction, brown eyes (SHOW-FIRST ONLY, not wired; atlas cell untouched, see its JSON)
- player-a-portrait-show-sheet-2026-10-27.png — v1 (left) vs corrected 2026-10-27 (right) show sheet

Three-quarter count after this batch: 25/26 = 96%. Still owed: racing three-quarter set ONLY
(1/26 = 4%; generation failed at the tool 2026-10-26 and was not retried per tool instruction).
Do NOT claim three-quarters are 100% until the racing set exists and is eye-checked.

## Docs (docs/human-characters/) — 3 files + 16 dialogue show sheets
- player-a-portrait-2026-10-27.json — provenance/eye-check note; status STAGED ONLY, NOT WIRED
- falk-brief-and-gaps-2026-10-27.md — Falk (Dojo 2) is a GAP: art steps 0/8, team-lock conflict flagged for Mars; no look invented
- luigi-dojo8-identity-check-2026-10-27.md — Luigi (Dojo 8) IS Luigi Castagnoli (shipped in PR #286); NO duplicate Luigi art is created here
- dialogue-2026-10-26/show-sheets-2026-10-26/ — 16 files listed in the PR file list (the 2
  show-sheet files already on main with different content are deliberately NOT overwritten)

## Not in this batch (held, with reasons)
- Player A raw-generation duplicate webp (byte-identical to the clean-named portrait above) — not shipped twice.
- Falk art — none exists; blocked on Mars supplying look + team confirmation (see Falk brief).
- Any Luigi atlas/portrait — would duplicate the shipped castagnoli slot.
- Modified docs already on main (e.g. CANON-HUMAN-CHARACTERS.md, index-update show sheet) — additions-only rule.
- Raw media-generation takes / superseded model variants in the staging roots — intermediates, not final sets.
- Proprietary Pokemon/Sonic material — names only in the lane report; never in this public PR.
"""

UI_MANIFEST = """# UI-art docs ship — manifest 2026-10-27 (disc-to-repo lane)

Additions only, 0 deletions. Docs only — no code, no asset, no wiring change.
These reports were verified NOT on main (by git blob SHA against the main tree) at
2026-10-27; two press-start docs already on main are NOT duplicated here.

## Docs (docs/ui-art/) — 6 files
- fonts-status-20261027-report.md — font slots 16/25 shipped; pokemon-base is a structure/mapping slot only, never a font file
- intro-stale-closure-fix-20261027-report.md — intro stale-closure fix report
- skins-wiring-20261027-report.md — skins wiring verification (already wired on main via PR #156; report only)
- ui-lane-recount-20261027.md — UI lane recount: reconstructed 40-system count 24 done / 14 partial / 2 not started
- main-menu-need-list-100pct.md — main menu need list
- intro-title-scene-art-research-100pct.md — intro/title-scene art research

## Not in this batch (held, with reasons)
- menu-editor-pokemon-settings-trace-20261026.md — proprietary trace; private-mirror candidate / HELD per the 2026-10-25 boundary, never public.
- Title-bg v1 paintings — superseded by v2 files already on main (src/assets/title/).
- TitleScene v2 wiring in the title-bg-work clone — already on main (v2Streak / TITLE_CARD_ANIMATION_STYLES present; titleActionShots.ts blob SHA matches main exactly). Clone diff is stale, not shipped.
- UI iteration PNGs/GIFs/MP4s (menu v10–v31, cloudpos/cloudemblem takes, action videos) — superseded intermediates; locked v32 / v2 assets are already on main.
- ui-art/local-only/ — local-only by name; kept on disc.
"""

def ship(branch, title, body, files):
    """files: list of (repo_path, disc_path_or_None, content_bytes_or_None)"""
    _, main = call("GET", "/branches/main")
    head = main["commit"]["sha"]
    print(f"main head: {head}")
    try:
        call("POST", "/git/refs", {"ref": f"refs/heads/{branch}", "sha": head})
        print(f"branch created: {branch}")
    except urllib.error.HTTPError:
        print(f"branch {branch} may already exist; continuing (no force-push, no delete)")
    for repo_path, disc, content in files:
        if content is None:
            content = open(disc, "rb").read()
        local_sha = subprocess.check_output(["git", "hash-object", disc]).decode().strip() if disc else "(generated)"
        _, resp = call("PUT", f"/contents/{repo_path}",
                       {"message": f"{title} — add {os.path.basename(repo_path)}",
                        "content": base64.b64encode(content).decode(), "branch": branch})
        print(f"  PUT {repo_path} -> sha={resp.get('content', {}).get('sha')} (disc git-sha={local_sha}) match={resp.get('content', {}).get('sha') == local_sha}")
    _, pr = call("POST", "/pulls", {"title": title, "head": branch, "base": "main", "body": body})
    print(f"PR #{pr['number']}: {pr['html_url']} mergeable={pr.get('mergeable')} state={pr.get('mergeable_state')}")
    return pr

def main():
    human_files = []
    for name in ["media-generation-threequarter-logo-v1-0-2138d285-026e-489a-b44a-699c7f7a1891.webp",
                 "media-generation-threequarter-junkyard-v1-0-825816fc-a0a4-47e1-aa08-2e02e009c62f.webp",
                 "media-generation-threequarter-castagnoli-rose-v-0-284f973f-7d4e-44e5-9423-c6f185c86fff.webp"]:
        human_files.append((f"src/assets/human-characters/in-game-sheets/{name}", f"{H}/in-game-sheets/{name}", None))
    human_files.append(("src/assets/human-characters/in-game-sheets/player-a-portrait-2026-10-27-brown-eyes.webp",
                        f"{H}/player-a-portrait-2026-10-27-brown-eyes.webp", None))
    human_files.append(("src/assets/human-characters/in-game-sheets/player-a-portrait-show-sheet-2026-10-27.png",
                        f"{H}/player-a-portrait-show-sheet-2026-10-27.png", None))
    human_files.append(("docs/human-characters/player-a-portrait-2026-10-27.json", f"{H}/player-a-portrait-2026-10-27.json", None))
    human_files.append(("docs/human-characters/falk-brief-and-gaps-2026-10-27.md", f"{H}/falk-brief-and-gaps-2026-10-27.md", None))
    human_files.append(("docs/human-characters/luigi-dojo8-identity-check-2026-10-27.md", f"{H}/luigi-dojo8-identity-check-2026-10-27.md", None))
    for name in SHOW_NEW:
        human_files.append((f"docs/human-characters/dialogue-2026-10-26/show-sheets-2026-10-26/{name}", f"{SHOW}/{name}", None))
    human_files.append(("docs/human-characters/HUMAN-LANE-SHIP-MANIFEST-2026-10-27.md", None, HUMAN_MANIFEST.encode()))
    print(f"Human batch: {len(human_files)} files (expect 25)")
    pr1 = ship("feature/human-staged-20261027",
               "Human staged ship 2026-10-27: three-quarter x3, Player A portrait, Falk/Luigi docs, dialogue show sheets (additions only, no wiring)",
               HUMAN_MANIFEST + "\n\nLane note: PR #288 wiring merged and NOT duplicated; humanSheets.ts untouched. "
               "GATE STATUS: opened-but-ungated — full npm build/lint gate could not run (disc ~98% full; "
               "no clone + npm install attempted, to avoid data loss). Contents are art/docs/JSON only, no code touched; "
               "JSON files parsed OK locally. Do NOT merge until the gate runs.", human_files)

    ui_files = []
    for name in ["fonts-status-20261027-report.md", "intro-stale-closure-fix-20261027-report.md",
                 "skins-wiring-20261027-report.md", "ui-lane-recount-20261027.md",
                 "main-menu-need-list-100pct.md", "intro-title-scene-art-research-100pct.md"]:
        ui_files.append((f"docs/ui-art/{name}", f"{U}/{name}", None))
    ui_files.append(("docs/ui-art/UI-LANE-SHIP-MANIFEST-2026-10-27.md", None, UI_MANIFEST.encode()))
    print(f"UI batch: {len(ui_files)} files (expect 7)")
    pr2 = ship("feature/ui-art-docs-20261027",
               "UI-art docs ship 2026-10-27: fonts/intro/skins/recount reports (docs only, additions only)",
               UI_MANIFEST + "\n\nGATE STATUS: opened-but-ungated — full npm build/lint gate could not run (disc ~98% full). "
               "Docs only, no code touched. Do NOT merge until the gate runs.", ui_files)
    print("DONE", pr1["number"], pr2["number"])

if __name__ == "__main__":
    main()
