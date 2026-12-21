#!/usr/bin/env python3
"""PR #40 investigation via approved surrogate flow (same pattern as github_api.py)."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if payload is not None:
        r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=60) as resp:
            body = resp.read()
            return resp.status, (json.loads(body.decode()) if body else {})
    except urllib.error.HTTPError as e:
        return e.code, {"error_body": e.read().decode("utf-8", errors="replace")}

def get(path):
    s, b = req("GET", path)
    if s >= 400:
        print(f"GET {path} -> {s}: {json.dumps(b)[:500]}", file=sys.stderr)
    return s, b

if __name__ == "__main__":
    out = {}
    s, pr = get(f"/repos/{REPO}/pulls/40")
    out["pr_status"] = s
    out["pr"] = {k: pr.get(k) for k in ["number", "title", "state", "merged", "mergeable", "mergeable_state",
        "merged_at", "closed_at", "created_at", "updated_at", "head", "base", "additions", "deletions",
        "changed_files", "commits", "comments", "review_comments", "user", "closed_by", "draft", "html_url", "body"]}
    s, files = get(f"/repos/{REPO}/pulls/40/files?per_page=100")
    out["files_status"] = s
    out["files"] = [{"filename": f.get("filename"), "status": f.get("status"),
                     "additions": f.get("additions"), "deletions": f.get("deletions"),
                     "sha": f.get("sha")} for f in (files if isinstance(files, list) else [])]
    s, comments = get(f"/repos/{REPO}/issues/40/comments?per_page=100")
    out["issue_comments_status"] = s
    out["issue_comments"] = [{"user": c.get("user", {}).get("login"), "created_at": c.get("created_at"),
                              "body": (c.get("body") or "")[:1000]} for c in (comments if isinstance(comments, list) else [])]
    s, reviews = get(f"/repos/{REPO}/pulls/40/reviews?per_page=100")
    out["reviews_status"] = s
    out["reviews"] = [{"user": r.get("user", {}).get("login"), "state": r.get("state"),
                       "submitted_at": r.get("submitted_at"), "body": (r.get("body") or "")[:1000]}
                      for r in (reviews if isinstance(reviews, list) else [])]
    s, events = get(f"/repos/{REPO}/issues/40/timeline?per_page=100")
    out["timeline_status"] = s
    out["timeline"] = [{"event": e.get("event"), "actor": (e.get("actor") or {}).get("login"),
                        "created_at": e.get("created_at"), "commit_id": e.get("commit_id"),
                        "label": (e.get("label") or {}).get("name") if e.get("label") else None}
                       for e in (events if isinstance(events, list) else [])]
    s, mainref = get(f"/repos/{REPO}/git/ref/heads/main")
    out["main_ref"] = mainref if s == 200 else {"status": s, "body": mainref}
    s, branch = get(f"/repos/{REPO}/branches/{pr.get('head', {}).get('ref', '')}") if pr.get("head", {}).get("ref") else (0, {})
    out["branch_status"] = s
    out["branch"] = {"name": branch.get("name"), "commit": branch.get("commit")} if s == 200 else branch
    s, cmp_ = get(f"/repos/{REPO}/compare/main...{pr.get('head', {}).get('sha', '')}") if pr.get("head", {}).get("sha") else (0, {})
    out["compare_status"] = s
    out["compare"] = {k: cmp_.get(k) for k in ["status", "ahead_by", "behind_by", "total_commits", "merge_base_commit"]} if s == 200 else cmp_
    if s == 200:
        out["compare_files"] = [{"filename": f.get("filename"), "status": f.get("status")} for f in cmp_.get("files", [])]
    s, openprs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
    out["open_prs"] = [{"number": p.get("number"), "title": p.get("title"), "head_ref": p.get("head", {}).get("ref"),
                        "head_sha": p.get("head", {}).get("sha"), "base_ref": p.get("base", {}).get("ref")}
                       for p in (openprs if isinstance(openprs, list) else [])]
    print(json.dumps(out, indent=2))
    with open("pr40-investigation.json", "w") as f:
        json.dump(out, f, indent=2)
