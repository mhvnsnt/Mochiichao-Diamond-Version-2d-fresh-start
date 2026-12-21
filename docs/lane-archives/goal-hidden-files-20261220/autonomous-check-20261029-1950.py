import json, sys, urllib.request, urllib.error, base64, re
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path, raw=False):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json" if not raw else "application/vnd.github.raw")
    req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
            body = r.read()
            if raw: return r.status, body.decode(errors="replace")
            return r.status, json.loads(body.decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:500]}
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
s, main = get(f"/repos/{REPO}/branches/main")
out["main"] = {"status": s, "sha": main.get("commit",{}).get("sha")}
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_prs"] = [{"number": p["number"], "title": p["title"], "head": p["head"]["ref"], "base": p["base"]["ref"], "mergeable_state": p.get("mergeable_state")} for p in prs]
    out["open_pr_count"] = len(prs)
else: out["open_prs_error"] = prs
for n in (102, 101, 133, 132, 134, 135, 136, 137, 138, 139, 140):
    s, p = get(f"/repos/{REPO}/pulls/{n}")
    out[f"pr_{n}"] = {"status": s, "state": p.get("state"), "merged": p.get("merged"), "mergeable_state": p.get("mergeable_state"), "title": p.get("title"), "head_sha": (p.get("head") or {}).get("sha")}
# gh-pages branch head + index
s, gh = get(f"/repos/{REPO}/branches/gh-pages")
out["gh_pages"] = {"status": s, "sha": (gh.get("commit") or {}).get("sha")}
# species.json Gabu record: fetch raw
s, txt = get(f"/repos/{REPO}/contents/src/data/core/species.json?ref=main", raw=True)
out["species_fetch_status"] = s
if s == 200 and isinstance(txt, str):
    # find Gabu object: search case-insensitive for "Gabu" contexts
    idx = txt.lower().find("gabu")
    out["species_size"] = len(txt)
    # count dex-like patterns near Gabu: extract 800-char windows around each 'gabu'
    wins = []
    for m in re.finditer(r"[Gg]abu", txt):
        wins.append(txt[max(0,m.start()-200):m.start()+400].replace("\n"," "))
    out["species_gabu_windows"] = wins[:12]
    out["species_gabu_window_count"] = len(wins)
    out["species_has_150_near_gabu"] = any("150" in w for w in wins)
    out["species_has_148_near_gabu"] = any(re.search(r"\b148\b", w) for w in wins)
else:
    out["species_error"] = str(txt)[:300]
# spriteSheets.ts
s, txt2 = get(f"/repos/{REPO}/contents/src/lib/spriteSheets.ts?ref=main", raw=True)
out["spritesheets_fetch_status"] = s
if s == 200 and isinstance(txt2, str):
    out["spritesheets_size"] = len(txt2)
    out["spritesheets_148_count"] = len(re.findall(r"\b148\b", txt2))
    out["spritesheets_150_count"] = len(re.findall(r"\b150\b", txt2))
    wins2 = []
    for m in re.finditer(r"[Gg]abu", txt2):
        wins2.append(txt2[max(0,m.start()-120):m.start()+200].replace("\n"," "))
    out["spritesheets_gabu_windows"] = wins2[:12]
else:
    out["spritesheets_error"] = str(txt2)[:300]
s, commits = get(f"/repos/{REPO}/commits?sha=main&per_page=5")
if isinstance(commits, list):
    out["recent_commits"] = [{"sha": c["sha"][:12], "message": (c["commit"]["message"][:120])} for c in commits]
else: out["recent_commits_error"] = commits
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261029-1950.json","w"), indent=1)
print(json.dumps(out, indent=1)[:6000])
