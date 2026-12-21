"""Fresh main-head + open-PRs + Pages + write-probe check for the 04:40 run.

Same credential pattern as gh_check_0225.py: surrogate via
dynamic_credentials, api.github.com only, no redirects. Writes a trimmed
summary JSON to hidden_files, plus parent-probe files (home root +
hidden_files, create + append, tail-verified) as the write gate.
"""
import json
import os
import sys
import urllib.request
import urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO
HOME = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
STAMP = "20261118-0445"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def gh(path):
    req = urllib.request.Request(BASE + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}
    except Exception as e:
        return None, {"error": str(e)[:300]}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Muse-Check/1.0"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            body = r.read()
            return r.status, len(body), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, len(e.read()), e.geturl()
    except Exception as e:
        return None, 0, str(e)[:200]


out = {}
s, repo = gh("")
out["repo_pushed_at"] = repo.get("pushed_at")
out["repo_default_branch"] = repo.get("default_branch")
out["repo_has_pages"] = repo.get("has_pages")
out["repo_private"] = repo.get("private")
out["repo_fork"] = repo.get("fork")
out["repo_size_kb"] = repo.get("size")

s, commit = gh("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_sha"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:120]

s, prs = gh("/pulls?state=open&per_page=100")
out["open_prs"] = sorted(
    [{"number": p["number"], "title": p["title"][:80]} for p in prs],
    key=lambda x: x["number"],
) if isinstance(prs, list) else {"error": prs}
out["open_pr_count"] = len(out["open_prs"]) if isinstance(out["open_prs"], list) else None

s, pages = gh("/pages")
out["pages_api_status"] = s
out["pages_api"] = pages if s != 200 else {"status": pages.get("status")}

s, ghp = gh("/branches/gh-pages")
out["gh_pages_branch_status"] = s

ps, pb, pu = fetch("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["pages"] = {"status": ps, "bytes": pb, "final_url": pu}
ns, nb, nu = fetch("https://mochiichao-fresh-start.netlify.app/")
out["netlify"] = {"status": ns, "bytes": nb, "final_url": nu}

# Write probes: home root + hidden_files, create + append, tail-verify.
probes = {}
for label, path in [
    ("home_root", os.path.expanduser("~/parent-probe-0445a.txt")),
    ("hidden_files", os.path.join(HOME, "parent-probe-0445b.txt")),
]:
    try:
        with open(path, "w") as f:
            f.write("[0445a] gate probe create\n")
        with open(path, "a") as f:
            f.write("[0445b] gate probe append\n")
        with open(path) as f:
            tail = f.read()
        probes[label] = "FULL-OK" if tail.endswith("[0445b] gate probe append\n") else "TAIL-MISMATCH"
    except Exception as e:
        probes[label] = "FAIL: " + str(e)[:200]
out["write_probes"] = probes

st = os.statvfs(os.path.expanduser("~"))
out["disk_home_free_gb"] = round(st.f_bavail * st.f_frsize / 1e9, 1)
st2 = os.statvfs("/tmp")
out["disk_tmp_free_mb"] = round(st2.f_bavail * st2.f_frsize / 1e6, 1)
out["uptime"] = open("/proc/uptime").read().split()[0]

path = os.path.join(HOME, "autonomous-20261118-0445-check.json")
with open(path, "w") as f:
    json.dump(out, f, indent=1)
# Read back to verify the write landed.
back = json.load(open(path))
print("main:", back["main_short"] if "main_short" in back else back["main_sha"], back["main_date"], "|", back["main_message"])
print("open PRs:", back["open_pr_count"], [p["number"] for p in back["open_prs"]] if isinstance(back["open_prs"], list) else back["open_prs"])
print("pages API:", back["pages_api_status"], "| gh-pages branch:", back["gh_pages_branch_status"])
print("Pages site:", back["pages"], "| Netlify:", back["netlify"])
print("write probes:", back["write_probes"])
print("disk home free GB:", back["disk_home_free_gb"], "| /tmp free MB:", back["disk_tmp_free_mb"], "| uptime s:", back["uptime"])
print("written+read-back", path)
