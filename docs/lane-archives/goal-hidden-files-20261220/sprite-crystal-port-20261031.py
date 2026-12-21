#!/usr/bin/env python3
"""Port Train #16 24-file gap to Crystal m1 branches (PR-only, Contents API).

Targets: feat/m1-playable-start, feat/m1-dojo1-playthrough, feat/m1-cover.
Crystal main already matches 24/24 (recheck 2026-10-31) -> NO PR for main.
pixiSheet: Crystal PR #141 still open+mergeable -> NO duplicate pixiSheet PR.

Per target: branch from live-verified head, upload fresh-start main blobs
(verified by blob SHA), verify on branch, open PR, check gate, merge only
if mergeable + checks green. Otherwise leave open and report gate state.
"""
import base64
import hashlib
import json
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OUTDIR = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
CRYSTAL = "https://api.github.com/repos/mhvnsnt/Mochiichao-Crystal-Version-2d"
FRESH = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

CREATURES = ["chromejaww", "cragarm", "dorowani", "duskfiend", "finblade", "gabu",
             "gearkid", "mechapion", "quakehound", "razorgater", "reaperdile",
             "shellguard", "sproutle", "stormtalon", "wispkin"]
PATHS = []
for c in CREATURES:
    PATHS.append(f"src/assets/sprite-atlases/{c}/{c}.manifest.locked.json")
PATHS += [
    "src/assets/sprites/gearkid/gearkid-back-cut.png",
    "src/assets/sprites/gearkid/gearkid.manifest.json",
    "src/assets/sprites/mechapion/mechapion-back-cut.png",
    "src/assets/sprites/mechapion/mechapion.manifest.json",
    "src/assets/sprites/dorowani/dorowani.manifest.json",
    "src/assets/sprites/gabu/gabu.manifest.json",
    "src/lib/spriteSheets.ts",
    "src/lib/spriteSheets.test.ts",
    "src/lib/backSpriteGate.test.ts",
]
assert len(PATHS) == 24

TARGETS = [
    ("feat/m1-playable-start", "m1-playable-start"),
    ("feat/m1-dojo1-playthrough", "m1-dojo1-playthrough"),
    ("feat/m1-cover", "m1-cover"),
]


def req(base, method, path, payload=None):
    r = urllib.request.Request(base + path, method=method)
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    data = json.dumps(payload).encode() if payload is not None else None
    if data:
        r.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(r, data=data) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:800]
        return e.code, {"error": body}


def git_blob_sha(raw: bytes) -> str:
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(raw))
    h.update(raw)
    return h.hexdigest()


def main():
    report = {"targets": {}, "fresh_main_head": None, "pixisheet": {}}
    # fresh main head + fresh blobs (fetch once, cache)
    status, data = req(FRESH, "GET", "/git/ref/heads/main")
    assert status == 200, (status, data)
    fresh_head = data["object"]["sha"]
    report["fresh_main_head"] = fresh_head
    print("fresh main:", fresh_head)
    fresh_blobs = {}  # path -> (raw bytes, blob sha)
    for p in PATHS:
        status, data = req(FRESH, "GET", f"/contents/{p}?ref={fresh_head}")
        assert status == 200, (p, status, data)
        raw = base64.b64decode(data["content"])
        sha = git_blob_sha(raw)
        assert sha == data["sha"], (p, sha, data["sha"])
        fresh_blobs[p] = (raw, sha)
        print(f"  fresh blob OK {p} {sha[:7]} {len(raw)}B")
    # pixiSheet read-only note for the report
    for repo_base, name in [(CRYSTAL, "crystal-main"), (FRESH, "fresh-main")]:
        ref = "main"
        status, data = req(repo_base, "GET", f"/contents/src/components/game/pixiSheet.ts?ref={ref}")
        if status == 200:
            report["pixisheet"][name] = {"sha": data["sha"], "size": data["size"]}
            print(f"pixiSheet {name}: {data['sha'][:7]} {data['size']}B")
        else:
            report["pixisheet"][name] = {"status": status, "data": data}
            print(f"pixiSheet {name} ERROR", status, data)
    for m1ref in ["feat/m1-playable-start", "feat/m1-dojo1-playthrough", "feat/m1-cover"]:
        status, data = req(CRYSTAL, "GET", f"/contents/src/components/game/pixiSheet.ts?ref={m1ref}")
        if status == 200:
            report["pixisheet"][m1ref] = {"sha": data["sha"], "size": data["size"]}
            print(f"pixiSheet {m1ref}: {data['sha'][:7]} {data['size']}B")
        else:
            report["pixisheet"][m1ref] = {"status": status, "data": data}
            print(f"pixiSheet {m1ref} ERROR", status, data)

    for target_branch, short in TARGETS:
        t = {"target": target_branch}
        report["targets"][target_branch] = t
        # live head
        status, data = req(CRYSTAL, "GET", f"/git/ref/heads/{target_branch}")
        if status != 200:
            t["error"] = f"ref fetch {status} {data}"
            print(target_branch, "REF ERROR", status, data)
            continue
        base_head = data["object"]["sha"]
        t["base_head_before"] = base_head
        print(f"\n=== {target_branch} base {base_head} ===")
        port_branch = f"feature/sprite-train16-port-{short}-20261031"
        t["port_branch"] = port_branch
        status, data = req(CRYSTAL, "GET", f"/git/ref/heads/{port_branch}")
        if status == 200:
            t["error"] = f"port branch already exists at {data['object']['sha']} — not duplicating; stopped"
            print("  port branch ALREADY EXISTS — stopping this target (no duplicate)")
            continue
        status, data = req(CRYSTAL, "POST", "/git/refs",
                          {"ref": f"refs/heads/{port_branch}", "sha": base_head})
        if status not in (200, 201):
            t["error"] = f"branch create {status} {data}"
            print("  BRANCH CREATE FAILED", status, data)
            continue
        print("  branch created:", port_branch)
        # upload 24 files
        up_ok, up_fail = [], []
        for p in PATHS:
            raw, fsha = fresh_blobs[p]
            # current sha on port branch (for update); 404 -> create
            status, cur = req(CRYSTAL, "GET", f"/contents/{p}?ref={port_branch}")
            payload = {
                "message": f"Port Train PR #16 sprite gap: {p} (fresh-start main {fresh_head[:8]}, additions/updates only, 0 deletions)",
                "content": base64.b64encode(raw).decode(),
                "branch": port_branch,
            }
            if status == 200:
                if cur["sha"] == fsha:
                    up_ok.append({"path": p, "status": "already-identical"})
                    print(f"  SKIP identical {p}")
                    continue
                payload["sha"] = cur["sha"]
            elif status != 404:
                up_fail.append({"path": p, "status": f"pre-read {status} {cur}"})
                print(f"  PRE-READ FAIL {p} {status}")
                continue
            status, res = req(CRYSTAL, "PUT", f"/contents/{p}", payload)
            if status in (200, 201) and res.get("content", {}).get("sha") == fsha:
                up_ok.append({"path": p, "status": "uploaded"})
                print(f"  OK {p} {fsha[:7]}")
            else:
                up_fail.append({"path": p, "status": f"PUT {status} {res}"})
                print(f"  PUT FAIL {p} {status} {res}")
        t["uploads_ok"] = len(up_ok)
        t["uploads_fail"] = up_fail
        if up_fail:
            t["error"] = "upload failures — PR NOT opened for this target"
            print("  uploads failed; NOT opening PR")
            continue
        # verify on branch
        bad = []
        for p in PATHS:
            status, cur = req(CRYSTAL, "GET", f"/contents/{p}?ref={port_branch}")
            if status != 200 or cur["sha"] != fresh_blobs[p][1]:
                bad.append({"path": p, "status": status,
                            "got": cur.get("sha") if isinstance(cur, dict) else cur})
        t["verify_bad"] = bad
        if bad:
            t["error"] = "branch verification failed — PR NOT opened"
            print("  VERIFY FAILED", bad)
            continue
        print("  branch verified 24/24")
        # open PR (skip if one already open for this head branch)
        status, prs = req(CRYSTAL, "GET", f"/pulls?head=mhvnsnt:{port_branch}&state=open")
        if status == 200 and prs:
            t["pr"] = {"number": prs[0]["number"], "url": prs[0]["html_url"], "note": "already open"}
            print("  PR already open:", prs[0]["number"], prs[0]["html_url"])
        else:
            body = (
                "Port the sprite-lane Train PR #16 gap to this Crystal target.\n\n"
                "Authorized: Mars 2026-10-31 ~13:24 CDT — all Crystal targets need "
                "upgrading (m1 chain + Crystal main); no single-route pick.\n\n"
                "Scope (24 files, 0 deletions, no code-logic changes beyond the "
                "Train #16 sprite wiring already on fresh-start main):\n"
                "- 4 missing back-cut files: gearkid + mechapion back-cut PNGs and "
                "their runtime manifests (src/assets/sprites/)\n"
                "- 15 locked atlas manifests (src/assets/sprite-atlases/*/)"
                "- 2 runtime manifests: dorowani + gabu (src/assets/sprites/)\n"
                "- src/lib/spriteSheets.ts (Train #16 backSpriteGate wiring version)\n"
                "- 2 test files: src/lib/spriteSheets.test.ts, src/lib/backSpriteGate.test.ts\n\n"
                f"Source: fresh-start main {fresh_head} (Train PR #16 content, "
                "verified by blob SHA per file on this branch before opening).\n"
                "Target current blobs were verified to equal the pre-#16 versions "
                "from the 2026-10-30 audit, so the fresh blobs apply verbatim — "
                "no m1-specific content in these 24 files was overwritten.\n\n"
                "NOT in this PR (separately gated, do not bundle): Gabu #148->#150 "
                "relabel, batch-1 disc cleanup, pixiSheet white-box fix (vehicle "
                "is open Crystal PR #141, mergeable, targeting main).\n\n"
                "Crystal main already carries all 24 files (verified 24/24 vs "
                "fresh-start main 2026-10-31); this PR covers the m1 branches only.\n"
            )
            status, pr = req(CRYSTAL, "POST", "/pulls", {
                "title": f"Port Train PR #16 sprite gap to {target_branch} (24 files, 0 deletions)",
                "head": port_branch, "base": target_branch, "body": body})
            if status not in (200, 201):
                t["error"] = f"PR open {status} {pr}"
                print("  PR OPEN FAILED", status, pr)
                continue
            t["pr"] = {"number": pr["number"], "url": pr["html_url"]}
            print("  PR opened:", pr["number"], pr["html_url"])
        # gate: mergeable (retry, it computes async) + checks
        prn = t["pr"]["number"]
        mergeable, mstate = None, None
        for _ in range(6):
            status, prd = req(CRYSTAL, "GET", f"/pulls/{prn}")
            if status == 200:
                mergeable, mstate = prd.get("mergeable"), prd.get("mergeable_state")
                if mergeable is not None:
                    break
            time.sleep(10)
        t["gate"] = {"mergeable": mergeable, "mergeable_state": mstate}
        print(f"  gate: mergeable={mergeable} state={mstate}")
        head_sha = prd["head"]["sha"] if status == 200 else None
        t["pr_head_sha"] = head_sha
        checks = {}
        if head_sha:
            status, cr = req(CRYSTAL, "GET", f"/commits/{head_sha}/check-runs?per_page=100")
            if status == 200:
                runs = cr.get("check_runs", [])
                checks["check_runs"] = [{"name": r["name"], "status": r["status"],
                                         "conclusion": r.get("conclusion")} for r in runs]
            else:
                checks["check_runs_error"] = {"status": status, "data": cr}
            status, st = req(CRYSTAL, "GET", f"/commits/{head_sha}/status")
            if status == 200:
                checks["combined_status"] = {"state": st.get("state"),
                                             "statuses": [{"context": s["context"], "state": s["state"]} for s in st.get("statuses", [])]}
            else:
                checks["combined_status_error"] = {"status": status, "data": st}
        t["checks"] = checks
        print("  checks:", json.dumps(checks)[:600])
        # merge decision
        all_green = False
        if checks.get("combined_status", {}).get("state") == "success":
            all_green = True
        elif checks.get("check_runs"):
            runs = checks["check_runs"]
            all_green = len(runs) > 0 and all(r["conclusion"] == "success" for r in runs)
        if mergeable is True and all_green:
            status, mg = req(CRYSTAL, "PUT", f"/pulls/{prn}/merge",
                             {"merge_method": "merge"})
            if status == 200 and mg.get("merged"):
                t["merged"] = {"sha": mg.get("sha"), "message": mg.get("message")}
                print("  MERGED:", mg.get("sha"))
            else:
                t["merged"] = {"error": f"merge {status} {mg}"}
                print("  MERGE FAILED", status, mg)
        else:
            t["merged"] = None
            print(f"  NOT merging: mergeable={mergeable} all_green={all_green} — left open, gate reported")
    with open(f"{OUTDIR}/sprite-crystal-port-20261031.json", "w") as fh:
        json.dump(report, fh, indent=1)
    print("\nwrote sprite-crystal-port-20261031.json")


if __name__ == "__main__":
    main()
