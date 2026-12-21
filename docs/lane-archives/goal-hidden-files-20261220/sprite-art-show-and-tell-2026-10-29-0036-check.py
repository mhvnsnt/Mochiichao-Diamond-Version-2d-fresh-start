import json, urllib.request, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
print("MAIN:", main["commit"]["sha"], main["commit"]["commit"]["message"].splitlines()[0], main["commit"]["commit"]["committer"]["date"])
try:
    tree = get(f"/repos/{R}/git/trees/{main['commit']['sha']}?recursive=1")
    print("MAIN_TREE:", tree.get("truncated"), len(tree.get("tree",[])), "entries")
    print("MAIN_SPRITES:", sum(1 for t in tree.get("tree",[]) if t["path"].startswith("src/assets/sprites-2d/")))
except Exception as e:
    print("MAIN_TREE_ERR:", e)
for sha in ["b803f13db828a1a7633f21199f65e345a9722c17"]:
    try:
        c = get(f"/repos/{R}/commits/{sha}")
        print("OLD_HEAD_REACHABLE:", sha[:12], c["commit"]["message"].splitlines()[0])
    except Exception as e:
        print("OLD_HEAD_ERR:", sha[:12], e)
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_PRS:", len(pulls))
for p in pulls: print(" PR:", p["number"], p["title"])
try:
    pr99 = get(f"/repos/{R}/pulls/99")
    print("PR99:", pr99["number"], pr99["title"], "state=", pr99["state"], "merged=", pr99.get("merged"), "mergeable=", pr99.get("mergeable"), "mergeable_state=", pr99.get("mergeable_state"), "head=", pr99["head"]["sha"], "additions=", pr99.get("additions"), "deletions=", pr99.get("deletions"), "changed_files=", pr99.get("changed_files"), "created=", pr99["created_at"])
    print("PR99_BODY_HEAD:", (pr99.get("body") or "")[:600])
except Exception as e:
    print("PR99_ERR:", e)
try:
    files99 = get(f"/repos/{R}/pulls/99/files?per_page=100")
    print("PR99_FILES_PAGE1:", len(files99), [f["filename"] for f in files99[:10]])
    spr = [f["filename"] for f in files99 if f["filename"].startswith("src/assets/sprites-2d/")]
    print("PR99_FILES_PAGE1_SPRITES:", len(spr), spr[:10])
except Exception as e:
    print("PR99_FILES_ERR:", e)

try:
    pr100 = get(f"/repos/{R}/pulls/100")
    print("PR100:", pr100["number"], pr100["title"], "state=", pr100["state"], "merged=", pr100.get("merged"), "mergeable=", pr100.get("mergeable"), "mergeable_state=", pr100.get("mergeable_state"), "head=", pr100["head"]["sha"], "base=", pr100["base"]["ref"], "additions=", pr100.get("additions"), "deletions=", pr100.get("deletions"), "changed_files=", pr100.get("changed_files"), "created=", pr100["created_at"])
except Exception as e:
    print("PR100_ERR:", e)
