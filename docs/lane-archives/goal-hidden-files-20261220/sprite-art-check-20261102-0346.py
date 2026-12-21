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
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"_http_error": e.code}
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
commits = get(f"/repos/{repo}/commits?sha=main&per_page=5")
pr171 = get(f"/repos/{repo}/pulls/171")
files170 = get(f"/repos/{repo}/pulls/171/files?per_page=100")
sprite_files = []
if isinstance(files170, list):
    sprite_files = [f["filename"] for f in files170 if "sprite" in f["filename"].lower() or "sprites" in f["filename"].lower()]
out = {
  "main": commits[0]["sha"] if isinstance(commits, list) and commits else None,
  "main_commit_date": commits[0]["commit"]["committer"]["date"] if isinstance(commits, list) and commits else None,
  "main_message": commits[0]["commit"]["message"][:200] if isinstance(commits, list) and commits else None,
  "pr171_merged": pr171.get("merged") if isinstance(pr171, dict) else pr171,
  "pr171_merge_commit_sha": pr171.get("merge_commit_sha") if isinstance(pr171, dict) else None,
  "pr171_title": pr171.get("title") if isinstance(pr171, dict) else None,
  "pr171_files_count": len(files170) if isinstance(files170, list) else files170,
  "pr171_sprite_files": sprite_files,
  "run": "2026-11-02 03:46 CST",
}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-20261102-0346.json", "w"), indent=2)
print(json.dumps(out, indent=2))
