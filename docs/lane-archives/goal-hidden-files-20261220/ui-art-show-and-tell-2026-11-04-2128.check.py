import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
if isinstance(lst, list):
    for p in lst:
        print("OPEN", p["number"], (p.get("head",{}).get("sha") or "")[:8], p.get("title","")[:120], p.get("updated_at"))
closed = get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
print("CLOSED_RECENT", [(p["number"], p.get("title","")[:100], p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed)
for path in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","docs/research/yellow-intro-structure-mochiichao-translation.md","docs/research/diamond-deep-title-logic.md","docs/research/color-neurochemistry-design.md"]:
    d = get(f"/repos/{R}/contents/{path}?ref=main")
    print("KEYFILE", path, d.get("size"), d.get("sha"), d.get("_error") if isinstance(d, dict) else d)
repo = get(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("visibility"), repo.get("default_branch"))
tree = get(f"/repos/{R}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    paths = [t["path"] for t in tree["tree"]]
    print("TREE total", len(paths), "blobs", sum(1 for t in tree["tree"] if t["type"]=="blob"))
    for pat in ["day-night", "day_night", "preset", "title-screen", "creator", "skin", "painted", "menu-background"]:
        hits = [p for p in paths if pat in p.lower()]
        print("TREE_PAT", pat, len(hits), hits[:20])
    for p in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","src/lib/menuSkins.ts","src/lib/dayNight.ts","docs/ui/day-night-menu-spec.md","docs/ui-art/day-night-menu-spec.md"]:
        print("TREE_HAS", p, p in paths)
    json.dump({"tree_total": len(paths), "paths": paths}, open("/tmp/ui2128_tree.json","w"))
else:
    print("TREE_ERR", tree)
br = get(f"/repos/{R}/branches/gh-pages")
print("GH_PAGES_BRANCH", br.get("name") if isinstance(br, dict) else br, br.get("_error") if isinstance(br, dict) else "")
for n in (137, 151):
    d = get(f"/repos/{R}/pulls/{n}")
    print("PR", n, d.get("title"), d.get("state"), d.get("merged"), d.get("merged_at"))
# Crystal: main + open count only (lightweight)
C = "mhvnsnt/Mochiichao-Crystal-Version-2d"
b = get(f"/repos/{C}/branches/main")
print("CRYSTAL_MAIN", (b.get("commit",{}).get("sha","")[:8] if isinstance(b,dict) else b))
cprs = get(f"/repos/{C}/pulls?state=open&per_page=100")
print("CRYSTAL_OPEN_COUNT", len(cprs) if isinstance(cprs, list) else cprs)
print("done")
# PR223 detail
p223 = get(f"/repos/{R}/pulls/223")
print("PR223", p223.get("state"), p223.get("mergeable"), p223.get("draft"), (p223.get("head",{}).get("sha") or "")[:8], p223.get("base",{}).get("sha","")[:8] if p223.get("base") else "", p223.get("title"))
f223 = get(f"/repos/{R}/pulls/223/files?per_page=100")
print("PR223_FILES", [(f.get("filename"), f.get("status"), f.get("additions"), f.get("deletions")) for f in f223] if isinstance(f223,list) else f223)
chk = get(f"/repos/{R}/commits/{(p223.get('head',{}).get('sha') or '')}/check-runs?per_page=20")
print("PR223_CHECKS", [(c.get("name"), c.get("conclusion")) for c in chk.get("check_runs",[])] if isinstance(chk,dict) else chk)
