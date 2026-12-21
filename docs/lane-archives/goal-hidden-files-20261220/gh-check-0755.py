#!/usr/bin/env python3
"""Autonomous-continue 07:55 run check: main head, open PRs, Pages status."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return resp.status, (json.loads(body.decode("utf-8")) if body else {})
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode("utf-8", "replace")[:300]}
    except Exception as e:
        return 0, {"error": str(e)}

s, main = get(f"/repos/{REPO}/commits/main")
print(f"MAIN status={s} sha={main.get('sha')} msg={str(main.get('commit', {}).get('message', ''))[:100]}")
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    print(f"OPEN PRs status={s} count={len(prs)} nums={[p['number'] for p in prs]}")
    for p in prs:
        print(f"  PR #{p['number']}: {p['title'][:90]} | head={p['head']['sha'][:8]} mergeable={p.get('mergeable')} state={p['state']}")
else:
    print(f"OPEN PRs status={s} {prs}")
s, pages = get(f"/repos/{REPO}/pages")
print(f"PAGES status={s} {str(pages)[:300]}")
s, br = get(f"/repos/{REPO}/branches/gh-pages")
print(f"GH-PAGES branch status={s} {str(br)[:200]}")
