#!/usr/bin/env python3
"""Push Kaggle lane existing work only (paused project, no new building).
Additions-only, PR-only, 0 deletions. Targets fresh-start + Crystal main.
Files:
  docs/sa-tools-chao-pull-2026-10-26.md
  tools/audit/crystal-m1-check.py
Verify mergeable, deletions=0, then merge if clean, verify on main blob SHA.
"""
import base64, hashlib, json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
BRANCH = "feature/kaggle-sa-tools-pull-20261220"
HOME = os.path.expanduser("~")
FILES = [
    ("docs/sa-tools-chao-pull-2026-10-26.md",
     os.path.join(HOME, "workspace/goals/mochiichao-fresh-start-repo/files/sa-tools-chao-pull-2026-10-26.md")),
    ("tools/audit/crystal-m1-check.py",
     os.path.join(HOME, "workspace/mochiichao-work/crystal-m1-check.py")),
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def call(method, path, payload=None, ok_codes=(200,201)):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=90) as r:
            b = r.read().decode()
            return r.status, json.loads(b) if b else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:1000]
        if e.code in ok_codes:
            return e.code, {}
        print(f"HTTP {e.code} {method} {path}: {body}", flush=True)
        return e.code, {"error": body}

def git_blob_sha(data: bytes) -> str:
    h = hashlib.sha1()
    h.update(f"blob {len(data)}\0".encode())
    h.update(data)
    return h.hexdigest()

def process(repo):
    print(f"\n=== {repo} ===", flush=True)
    s, main = call("GET", f"/repos/{OWNER}/{repo}/branches/main")
    if s != 200:
        print("main fetch failed", s); return
    main_sha = main["commit"]["sha"]
    print("main", main_sha)
    # check targets missing on main
    for target, local in FILES:
        data = open(local, "rb").read()
        print(f" local {target} bytes={len(data)} blob={git_blob_sha(data)} sha256={hashlib.sha256(data).hexdigest()}")
        s, c = call("GET", f"/repos/{OWNER}/{repo}/contents/{target}?ref=main", ok_codes=(200,404))
        if s == 200:
            print(f"  ALREADY ON MAIN {target} size={c.get('size')} blob={c.get('sha')}")
        else:
            print(f"  missing on main ({s}) {target}")
    # create branch if not exists
    s, ref = call("GET", f"/repos/{OWNER}/{repo}/git/ref/heads/{BRANCH}", ok_codes=(200,404))
    if s == 200:
        print("branch exists", ref.get("object", {}).get("sha"))
    else:
        s, ref = call("POST", f"/repos/{OWNER}/{repo}/git/refs",
                      {"ref": f"refs/heads/{BRANCH}", "sha": main_sha})
        print("create branch", s, ref.get("object", {}).get("sha", ref))
        if s not in (200, 201):
            return
    # upload files (additions only; if file exists on branch, check sha)
    for target, local in FILES:
        data = open(local, "rb").read()
        s, existing = call("GET", f"/repos/{OWNER}/{repo}/contents/{target}?ref={BRANCH}", ok_codes=(200,404))
        if s == 200:
            print(f"  branch already has {target} size={existing.get('size')} blob={existing.get('sha')} expected_blob={git_blob_sha(data)}")
            continue
        payload = {
            "message": f"Add {target} (Kaggle lane existing work, additions only)",
            "content": base64.b64encode(data).decode(),
            "branch": BRANCH,
        }
        s, res = call("PUT", f"/repos/{OWNER}/{repo}/contents/{target}", payload)
        print(f"  PUT {target} -> {s} commit={res.get('commit',{}).get('sha','')[:12] if isinstance(res,dict) else res}")
        if s not in (200, 201):
            return
    # open PR if not exists
    s, prs = call("GET", f"/repos/{OWNER}/{repo}/pulls?state=open&head={OWNER}:{BRANCH}")
    if prs:
        pr = prs[0]
        print(f"PR exists #{pr['number']} {pr['html_url']}")
    else:
        body = (
            "Kaggle training lane existing work only (Mochiichao paused; no new building).\n\n"
            "Additions only, 0 deletions:\n"
            "- docs/sa-tools-chao-pull-2026-10-26.md — SA Tools / Chao modding docs pull mapping (tool source only, no Sega game file/art/dialogue)\n"
            "- tools/audit/crystal-m1-check.py — Crystal/m1 audit script used 2026-10-30 (no secrets; uses registered GitHub connector surrogate)\n\n"
            "Pushing so work is not held only on local disc, per Mars order 2026-12-20. "
            "Merge only if gate clean / mergeable, deletions = 0."
        )
        s, pr = call("POST", f"/repos/{OWNER}/{repo}/pulls",
                     {"title": "docs(kaggle): SA Tools Chao pull + Crystal m1 audit script (existing work, additions only)",
                      "head": BRANCH, "base": "main", "body": body})
        print(f"create PR -> {s} #{pr.get('number')} {pr.get('html_url')}")
        if s not in (200, 201):
            return
    num = pr["number"]
    # poll mergeable / checks
    for attempt in range(12):
        s, prd = call("GET", f"/repos/{OWNER}/{repo}/pulls/{num}")
        print(f" PR #{num} mergeable={prd.get('mergeable')} state={prd.get('mergeable_state')} files={prd.get('changed_files')} +{prd.get('additions')}/-{prd.get('deletions')} head={prd.get('head',{}).get('sha','')[:12]}")
        if prd.get("mergeable") is not None:
            break
        time.sleep(5)
    if prd.get("deletions") not in (0, None):
        print(" ABORT merge: deletions != 0"); return
    if prd.get("changed_files") != 2:
        print(f" ABORT merge: changed_files={prd.get('changed_files')} expected 2"); return
    # check runs
    head_sha = prd["head"]["sha"]
    s, checks = call("GET", f"/repos/{OWNER}/{repo}/commits/{head_sha}/check-runs?per_page=100")
    runs = checks.get("check_runs", []) if isinstance(checks, dict) else []
    print(f" check-runs {len(runs)}: " + ", ".join(f"{r['name']}={r['status']}/{r.get('conclusion')}" for r in runs[:20]))
    # combined status
    s, status = call("GET", f"/repos/{OWNER}/{repo}/commits/{head_sha}/status")
    print(f" combined status {status.get('state')} total={status.get('total_count')}")
    failing = [r for r in runs if r.get("conclusion") in ("failure", "cancelled", "timed_out")]
    pending = [r for r in runs if r.get("status") != "completed"]
    if failing:
        print(" ABORT merge: failing checks", [r["name"] for r in failing]); return
    if pending:
        print(" pending checks, waiting up to ~2min")
        for _ in range(12):
            time.sleep(10)
            s, checks = call("GET", f"/repos/{OWNER}/{repo}/commits/{head_sha}/check-runs?per_page=100")
            runs = checks.get("check_runs", [])
            pending = [r for r in runs if r.get("status") != "completed"]
            failing = [r for r in runs if r.get("conclusion") in ("failure", "cancelled", "timed_out")]
            print(f"  pending={len(pending)} failing={len(failing)}")
            if not pending:
                break
        if failing or pending:
            print(" ABORT merge: checks not green/clean"); return
    if prd.get("mergeable") is False:
        print(" ABORT merge: not mergeable"); return
    # merge
    s, merged = call("PUT", f"/repos/{OWNER}/{repo}/pulls/{num}/merge",
                     {"commit_title": f"Merge PR #{num}: Kaggle lane SA Tools pull + Crystal audit (additions only)",
                      "merge_method": "merge"})
    print(f" merge -> {s} {merged}")
    if s != 200:
        print(" merge not completed; PR left open, do not claim done"); return
    merge_sha = merged.get("sha")
    # verify on main
    time.sleep(3)
    for target, local in FILES:
        data = open(local, "rb").read()
        s, c = call("GET", f"/repos/{OWNER}/{repo}/contents/{target}?ref=main")
        ok = (s == 200 and c.get("size") == len(data) and c.get("sha") == git_blob_sha(data))
        print(f" VERIFY main {target} status={s} size={c.get('size')} expected={len(data)} blob={c.get('sha')} expected_blob={git_blob_sha(data)} OK={ok}")
    print(f" RESULT {repo} PR #{num} merge_sha={merge_sha}")

for repo in ["Mochiichao-Diamond-Version-2d-fresh-start", "Mochiichao-Crystal-Version-2d"]:
    process(repo)
