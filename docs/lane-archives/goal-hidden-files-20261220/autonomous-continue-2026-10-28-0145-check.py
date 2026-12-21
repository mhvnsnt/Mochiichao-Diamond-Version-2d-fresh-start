#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        body = resp.read()
        return json.loads(body.decode("utf-8")) if body else {}

R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
ghp = get(f"/repos/{R}/branches/gh-pages")
prs = get(f"/repos/{R}/pulls?state=open&per_page=100")
out = {"main_sha": main["commit"]["sha"], "main_commit_date": main["commit"]["commit"]["committer"]["date"],
       "gh_pages_sha": ghp["commit"]["sha"], "gh_pages_commit_date": ghp["commit"]["commit"]["committer"]["date"],
       "open_pr_count": len(prs),
       "open_prs": [{"number": p["number"], "title": p["title"], "head": p["head"]["sha"][:8],
                     "base": p["base"]["sha"][:8], "updated_at": p["updated_at"], "draft": p["draft"],
                     "mergeable": p.get("mergeable"), "mergeable_state": p.get("mergeable_state"),
                     "additions": p.get("additions"), "deletions": p.get("deletions"),
                     "changed_files": p.get("changed_files"), "created_at": p["created_at"]} for p in prs]}
# gh-pages index + boot-sounds via contents API
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
import base64, re
idx_text = base64.b64decode(idx["content"]).decode("utf-8", errors="replace") if idx.get("content") else ""
out["gh_pages_index_js_refs"] = re.findall(r'<script[^>]+src="[^"]*index-[^"]*\.js"[^>]*>', idx_text)
bs = get(f"/repos/{R}/contents/boot-sounds?ref=gh-pages")
out["boot_sounds_entries"] = [e["name"] for e in bs] if isinstance(bs, list) else bs
print(json.dumps(out, indent=1))
