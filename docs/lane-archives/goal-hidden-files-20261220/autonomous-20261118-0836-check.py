"""Fresh main-head + open-PRs + Pages + Netlify check for the 08:30 run.

Same credential pattern as autonomous-20261118-0435-check.py: surrogate via
dynamic_credentials, api.github.com only, no redirects. Write probes for
this run were already done firsthand in the shell (gate-probe-0836a.txt in
hidden_files, ~/gate-probe-0836c.txt home root, create + append, both
FULL-OK, tail-verified); this script re-reads them instead of creating new
probe files, so it cannot clobber the parallel parent's parent-probe-0836a.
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
STAMP = "20261118-0836"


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

# Re-read this run's shell gate probes (already verified FULL-OK firsthand).
probes = {}
for label, path, expect in [
    ("hidden_files", os.path.join(HOME, "gate-probe-0836a.txt"), "[0836b] gate probe append ~08:31 CST"),
    ("home_root", os.path.expanduser("~/gate-probe-0836c.txt"), "[0836d] gate probe append home root ~08:31 CST"),
]:
    try:
        with open(path) as f:
            tail = f.read()
        probes[label] = "FULL-OK" if tail.rstrip("\n").endswith(expect) else "TAIL-MISMATCH: " + tail[-120:]
    except Exception as e:
        probes[label] = "FAIL: " + str(e)[:200]
out["write_probes"] = probes

st = os.statvfs(os.path.expanduser("~"))
out["disk_home_free_gb"] = round(st.f_bavail * st.f_frsize / 1e9, 1)
st2 = os.statvfs("/tmp")
out["disk_tmp_free_mb"] = round(st2.f_bavail * st2.f_frsize / 1e6, 1)
out["uptime"] = open("/proc/uptime").read().split()[0]
out["boot"] = open("/proc/stat").read().split("btime ")[1].split()[0]

path = os.path.join(HOME, "autonomous-20261118-0836-check.json")
with open(path, "w") as f:
    json.dump(out, f, indent=1)
back = json.load(open(path))
print("main:", back["main_sha"], back["main_date"], "|", back["main_message"])
print("open PRs:", back["open_pr_count"], [p["number"] for p in back["open_prs"]] if isinstance(back["open_prs"], list) else back["open_prs"])
print("pages API:", back["pages_api_status"], "| gh-pages branch:", back["gh_pages_branch_status"], "| has_pages:", back["repo_has_pages"], "| private:", back["repo_private"], "| fork:", back["repo_fork"])
print("Pages site:", back["pages"], "| Netlify:", back["netlify"])
print("write probes:", back["write_probes"])
print("disk home free GB:", back["disk_home_free_gb"], "| /tmp free MB:", back["disk_tmp_free_mb"], "| uptime s:", back["uptime"], "| boot epoch:", back["boot"])
print("written+read-back", path)
