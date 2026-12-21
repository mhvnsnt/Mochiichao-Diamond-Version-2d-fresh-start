import base64, hashlib, json, subprocess, sys, urllib.request, urllib.error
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
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=60) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:500]}
s, main = req("GET", f"/repos/{REPO}/git/ref/heads/main")
print("main ref:", s, main.get("object", {}).get("sha"))
s, repo = req("GET", f"/repos/{REPO}")
print("repo private:", repo.get("private"), "fork:", repo.get("fork"))
s, prs = req("GET", f"/repos/{REPO}/pulls?state=open&per_page=100")
print("open PRs:", s, [p["number"] for p in prs] if isinstance(prs, list) else prs)
for p in prs if isinstance(prs, list) else []:
    print("  PR", p["number"], p["title"][:80], "head", (p.get("head") or {}).get("sha", "")[:7])
s, br = req("GET", f"/repos/{REPO}/git/ref/heads/feature/audit-plan-fixes-20261112")
print("audit branch:", s, br.get("object", {}).get("sha") if s == 200 else br)
def fetch(url, name):
    try:
        out = subprocess.run(["curl", "-sS", "-o", f"/tmp/{name}", "-w", "%{http_code} %{size_download}", url],
                             capture_output=True, text=True, timeout=60)
        md5 = hashlib.md5(open(f"/tmp/{name}", "rb").read()).hexdigest()
        print(name, out.stdout.strip(), "md5", md5)
    except Exception as e:
        print(name, "FETCH FAIL", e)
fetch("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", "pages-2116.html")
fetch("https://endearing-scone-b3d816.netlify.app/", "netlify-2116.html")
# quota probe: create + append in hidden_files
import os
hf = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
try:
    with open(os.path.join(hf, "quota-probe-2116.txt"), "w") as f: f.write("probe\n")
    print("quota probe CREATE_OK")
except OSError as e:
    print("quota probe CREATE_FAIL", e)
try:
    with open(os.path.join(hf, "autonomous-continue-run-log.md"), "a") as f: f.write("")
    print("quota probe APPEND_OK")
except OSError as e:
    print("quota probe APPEND_FAIL", e)
