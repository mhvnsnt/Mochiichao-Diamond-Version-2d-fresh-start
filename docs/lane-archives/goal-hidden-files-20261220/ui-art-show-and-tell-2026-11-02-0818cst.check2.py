import json, sys, urllib.request, urllib.error, base64, re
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
main = get(f"/repos/{R}/commits?sha=main&per_page=10")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
closed = get(f"/repos/{R}/pulls?state=closed&per_page=15&sort=updated&direction=desc")
print("CLOSED_RECENT", [(p["number"], p.get("title","")[:100], p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed)
for path in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","docs/research/yellow-intro-structure-mochiichao-translation.md","docs/research/diamond-deep-title-logic.md","docs/research/color-neurochemistry-design.md"]:
    d = get(f"/repos/{R}/contents/{path}?ref=main")
    print("KEYFILE", path, d.get("size"), d.get("sha"), d.get("_error") if isinstance(d, dict) else "")
repo = get(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("visibility"), repo.get("default_branch"))
tree = get(f"/repos/{R}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    paths = [t["path"] for t in tree["tree"]]
    print("TREE total", len(paths), "blobs", sum(1 for t in tree["tree"] if t["type"]=="blob"))
    for p in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","src/lib/menuSkins.ts","src/lib/dayNight.ts","docs/ui/day-night-menu-spec.md","docs/ui-art/day-night-menu-spec.md","src/lib/titleScreenPresets.json","src/lib/startScreenPreset.ts","src/lib/soundCreator.ts"]:
        print("TREE_HAS", p, p in paths)
    for pat in ["preset", "creator", "skin"]:
        hits = [p for p in paths if pat in p.lower()]
        print("TREE_PAT", pat, len(hits), hits[:20])
else:
    print("TREE_ERR", tree)
br = get(f"/repos/{R}/branches/gh-pages")
print("GH_PAGES_BRANCH", br.get("name") if isinstance(br, dict) else br, br.get("_error") if isinstance(br, dict) else "")
C = "mhvnsnt/Mochiichao-Crystal-Version-2d"
crepo = get(f"/repos/{C}")
print("CRYSTAL_REPO", crepo.get("private"), crepo.get("fork"), crepo.get("default_branch"))
for brn in ["main","feat/m1-playable-start"]:
    b = get(f"/repos/{C}/branches/{brn}")
    print("CRYSTAL_BRANCH", brn, (b.get("commit",{}).get("sha","")[:8] if isinstance(b,dict) else b))
for ref in ["main","feat/m1-playable-start"]:
    for path in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts"]:
        d = get(f"/repos/{C}/contents/{path}?ref={ref}")
        print("CRYSTAL_KEYFILE", ref, path, d.get("size"), d.get("sha"), d.get("_error") if isinstance(d,dict) else "")
cprs = get(f"/repos/{C}/pulls?state=open&per_page=100")
print("CRYSTAL_OPEN", len(cprs) if isinstance(cprs, list) else cprs, [(p["number"], p.get("title","")[:110]) for p in cprs] if isinstance(cprs, list) else "")
print("done2")
