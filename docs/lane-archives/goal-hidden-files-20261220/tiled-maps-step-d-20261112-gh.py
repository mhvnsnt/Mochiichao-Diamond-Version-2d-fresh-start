#!/usr/bin/env python3
"""GitHub API helper for Tiled maps step (d) PR — reuses surrogate pattern."""
import json, sys, base64, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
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
        return e.code, {"body": e.read().decode(errors="replace")[:2000]}
def get_file(path, ref="main"):
    s, b = req("GET", f"/repos/{REPO}/contents/{path}?ref={ref}")
    if s != 200: return s, None, b
    return s, base64.b64decode(b["content"]).decode(), b
def put_file(path, content, message, branch, sha=None):
    payload = {"message": message, "content": base64.b64encode(content.encode()).decode(), "branch": branch}
    if sha: payload["sha"] = sha
    return req("PUT", f"/repos/{REPO}/contents/{path}", payload)
if __name__ == "__main__":
    s, prs = req("GET", f"/repos/{REPO}/pulls?state=open&per_page=100")
    print("OPEN PRs:", len(prs))
    for p in prs:
        print(f"#{p['number']} {p['title']} | branch={p['head']['ref']} | files? (fetch separately)")
