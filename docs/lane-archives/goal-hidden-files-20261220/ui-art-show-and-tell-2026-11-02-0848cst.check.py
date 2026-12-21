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
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
details = {}
for p in lst:
    d = get(f"/repos/{R}/pulls/{p['number']}")
    details[p["number"]] = {"number": p["number"], "title": d.get("title"), "head": d.get("head",{}).get("sha","")[:8],
        "mergeable": d.get("mergeable"), "mergeable_state": d.get("mergeable_state"),
        "additions": d.get("additions"), "deletions": d.get("deletions"), "changed_files": d.get("changed_files"),
        "created_at": d.get("created_at"), "updated_at": d.get("updated_at"), "state": d.get("state")}
    print(" ", d["number"], details[p["number"]]["head"], d.get("mergeable"), d.get("mergeable_state"), d.get("title","")[:120])
print("OPEN_COUNT", len(lst))
merged = {}
for n in (134, 135, 136, 137, 138, 139, 140, 141, 142, 151):
    d = get(f"/repos/{R}/pulls/{n}")
    f = get(f"/repos/{R}/pulls/{n}/files?per_page=100")
    files = [x["filename"] for x in f] if isinstance(f, list) else f
    merged[n] = {"title": d.get("title"), "state": d.get("state"), "merged": d.get("merged"), "merge_commit_sha": (d.get("merge_commit_sha") or "")[:8], "files": files}
    print("MERGED_PR", n, d.get("title"), d.get("merged"), files)
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^"]+\.js', txt))
json.dump({"open_details": details, "merged_prs": merged}, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ui-art-show-and-tell-2026-11-02-0848cst.json","w"), indent=1)
print("done")

# extra: main head + recent commits + latest closed PRs
main = get(f"/repos/{R}/commits?sha=main&per_page=10")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
closed = get(f"/repos/{R}/pulls?state=closed&per_page=15&sort=updated&direction=desc")
print("CLOSED_RECENT", [(p["number"], p.get("title","")[:100], p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed)

# extra key-file checks for this run
for path in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","docs/research/yellow-intro-structure-mochiichao-translation.md","docs/research/diamond-deep-title-logic.md","docs/research/color-neurochemistry-design.md"]:
    d = get(f"/repos/{R}/contents/{path}?ref=main")
    print("KEYFILE", path, d.get("size"), d.get("sha"), d.get("name") if isinstance(d, dict) else d)
pr137 = get(f"/repos/{R}/pulls/137")
print("PR137", pr137.get("number"), pr137.get("title"), pr137.get("state"), pr137.get("merged_at") if isinstance(pr137, dict) else pr137)
pr151 = get(f"/repos/{R}/pulls/151")
print("PR151", pr151.get("number"), pr151.get("title"), pr151.get("state") if isinstance(pr151, dict) else pr151)
repo = get(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("visibility"), repo.get("default_branch"))

# extra 0948: repo tree counts + UI-art candidate paths + gh-pages branch
tree = get(f"/repos/{R}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    paths = [t["path"] for t in tree["tree"]]
    print("TREE total", len(paths), "blobs", sum(1 for t in tree["tree"] if t["type"]=="blob"))
    for prefix in ["src/assets/sprites-2d/", "src/lib/", "docs/research/"]:
        print("TREE_PREFIX", prefix, sum(1 for p in paths if p.startswith(prefix)))
    for pat in ["day-night", "day_night", "preset", "title-screen", "title_screen", "creator", "skin", "painted", "menu-background"]:
        hits = [p for p in paths if pat in p.lower()]
        print("TREE_PAT", pat, len(hits), hits[:20])
    for p in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","src/lib/menuSkins.ts","src/lib/dayNight.ts","docs/ui/day-night-menu-spec.md","docs/research/yellow-intro-structure-mochiichao-translation.md","docs/research/diamond-deep-title-logic.md","docs/research/color-neurochemistry-design.md"]:
        print("TREE_HAS", p, p in paths)
else:
    print("TREE_ERR", tree)
br = get(f"/repos/{R}/branches/gh-pages")
print("GH_PAGES_BRANCH", br.get("name") if isinstance(br, dict) else br, br.get("_error") if isinstance(br, dict) else "")

# extra 2026: Crystal destinations (Mars 20:24 order) — UI key files only, API reads
C = "mhvnsnt/Mochiichao-Crystal-Version-2d"
crepo = get(f"/repos/{C}")
print("CRYSTAL_REPO", crepo.get("private"), crepo.get("fork"), crepo.get("default_branch"), crepo.get("size"))
for br in ["main","feat/m1-playable-start","feat/m1-dojo1-playthrough","feat/m1-cover"]:
    b = get(f"/repos/{C}/branches/{br}")
    print("CRYSTAL_BRANCH", br, (b.get("commit",{}).get("sha","")[:8] if isinstance(b,dict) else b))
for ref in ["main","feat/m1-playable-start","feat/m1-dojo1-playthrough","feat/m1-cover"]:
    for path in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","src/lib/menuSkins.ts","src/lib/dayNight.ts","docs/ui-art/day-night-menu-spec.md","docs/ui/day-night-menu-spec.md"]:
        d = get(f"/repos/{C}/contents/{path}?ref={ref}")
        print("CRYSTAL_KEYFILE", ref, path, d.get("size"), d.get("sha"), d.get("_error") if isinstance(d,dict) else "")
cprs = get(f"/repos/{C}/pulls?state=open&per_page=100")
print("CRYSTAL_OPEN", [(p["number"], p.get("title","")[:110]) for p in cprs] if isinstance(cprs, list) else cprs)
