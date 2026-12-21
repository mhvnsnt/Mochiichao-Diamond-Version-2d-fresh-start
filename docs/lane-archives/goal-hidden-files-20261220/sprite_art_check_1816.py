import calendar, json, os, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO
WORK = "/home/hatch/workspace/mochiichao-work"
out = {}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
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
s, commit = get("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_sha"] = commit.get("sha")
out["main_short"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:120]
s, prs = get("/pulls?state=open&per_page=100")
out["open_prs"] = sorted([p["number"] for p in prs]) if isinstance(prs, list) else {"error": prs}
s, pages = get("/pages")
out["pages_api"] = s
s, ghp = get("/branches/gh-pages")
out["gh_pages_branch"] = s
r = subprocess.run(["curl","-s","-o","/tmp/sprite-art-pages-1816.html","-w","%{http_code} %{size_download}","https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"], capture_output=True, text=True, timeout=60)
md5 = subprocess.run(["md5sum","/tmp/sprite-art-pages-1816.html"], capture_output=True, text=True).stdout.split()[0]
out["pages_live_curl"] = "%s / md5 %s" % (r.stdout.strip(), md5)
def count_pngs(root):
    n = 0
    for dp, _, files in os.walk(root):
        n += sum(1 for f in files if f.lower().endswith(".png"))
    return n
def count_files(root):
    n = 0
    for dp, _, files in os.walk(root):
        n += len(files)
    return n
out["bake_pngs"] = count_pngs(os.path.join(WORK, "sprites-bake"))
out["sheets_rigged_pngs"] = count_pngs(os.path.join(WORK, "sprites-bake", "sheets-rigged"))
out["dorowani_files"] = count_files(os.path.join(WORK, "sprites-bake", "sheets-rigged", "dorowani", "renders"))
out["gabu_files"] = count_files(os.path.join(WORK, "sprites-bake", "sheets-rigged", "gabu", "renders"))
for creature in ("dorowani", "gabu"):
    mp = os.path.join(WORK, "sprites-bake", "sheets-rigged", creature + ".manifest-v2.json")
    try:
        d = json.load(open(mp))
        out[creature + "_manifest_frames"] = len(d.get("frames", d)) if isinstance(d, dict) else len(d)
    except Exception as e:
        out[creature + "_manifest_frames"] = "ERR:%s" % e
def modified_since(root, since_epoch):
    changed = []
    for dp, _, files in os.walk(root):
        for f in files:
            p = os.path.join(dp, f)
            try:
                if os.path.getmtime(p) >= since_epoch:
                    changed.append(p)
            except OSError:
                pass
    return changed
since = calendar.timegm((2026, 11, 16, 21, 26, 0, 0, 0, 0))
out["files_modified_since_1526"] = (modified_since(os.path.join(WORK, "sprite-art"), since) + modified_since(os.path.join(WORK, "sprites-bake"), since))
for creature in ("dorowani", "gabu"):
    mp2 = os.path.join(WORK, "sprites-bake", "sheets-rigged", creature, creature + "_rigged_sheets_manifest.json")
    try:
        d2 = json.load(open(mp2))
        out[creature + "_rigged_manifest_frames"] = len(d2.get("frames", d2)) if isinstance(d2, dict) else len(d2)
    except Exception as e:
        out[creature + "_rigged_manifest_frames"] = "ERR:%s" % e
r = subprocess.run(["df", "-h", "/home/hatch"], capture_output=True, text=True)
out["disk"] = r.stdout.strip().splitlines()[-1] if r.stdout else "?"
print(json.dumps(out, indent=1))
json.dump(out, open("/tmp/sprite-art-check-20261116-1816.json", "w"), indent=1)
print("written /tmp/sprite-art-check-20261116-1816.json")
