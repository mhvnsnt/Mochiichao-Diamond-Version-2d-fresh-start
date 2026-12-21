import json, sys, re
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r: return json.loads(r.read().decode())
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
commits=get(f"/repos/{R}/commits?sha=main&per_page=100")
cut="2026-10-27T14:59:13Z"
new=[c for c in commits if c["commit"]["committer"]["date"]>cut]
print("new commits:", len(new))
for c in new: print(c["commit"]["committer"]["date"], c["sha"][:7], c["commit"]["message"].splitlines()[0])
nums=[]
for c in new:
    m=re.search(r"#(\d+)", c["commit"]["message"])
    if m and int(m.group(1)) not in nums: nums.append(int(m.group(1)))
print("PR numbers in messages:", nums)
for n in nums:
    try:
        d=get(f"/repos/{R}/pulls/{n}")
        print(f"PR #{n}: merged={d.get('merged')} at={d.get('merged_at')} sha={d.get('merge_commit_sha')} files={d.get('changed_files')} +{d.get('additions')}/-{d.get('deletions')} title={d['title']}")
    except Exception as e: print(f"PR #{n} error {e}")
