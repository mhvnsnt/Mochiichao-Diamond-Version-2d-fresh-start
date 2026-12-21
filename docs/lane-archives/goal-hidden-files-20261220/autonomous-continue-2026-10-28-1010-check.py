#!/usr/bin/env python3
"""Autonomous continue 10:10 check: main head, gh-pages, open PRs, PR #499,
and PINNED_SUBTITLE_FONT trace (read-only, no writes to any repo)."""
import base64, json, sys, urllib.error, urllib.request
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1010-check.json"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path, accept="application/vnd.github+json"):
    req = urllib.request.Request("https://api.github.com" + path, method=method)
    req.add_header("Accept", accept)
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:500]}", flush=True)
        raise

def get_text(path, ref="main"):
    _, obj = call("GET", f"/repos/{OWNER}/{REPO}/contents/{quote(path)}?ref={quote(ref)}")
    return obj["sha"], base64.b64decode(obj["content"]).decode()

def main():
    _, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
    main_sha = main["commit"]["sha"]
    print("MAIN:", main_sha, main["commit"]["commit"]["message"][:120])
    _, gp = call("GET", f"/repos/{OWNER}/{REPO}/branches/gh-pages")
    gp_sha = gp["commit"]["sha"]
    print("GH-PAGES:", gp_sha)
    _, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
    print("OPEN PRs:", [p["number"] for p in prs])
    _, p499 = call("GET", f"/repos/{OWNER}/{REPO}/pulls/499")
    print("PR499:", p499["state"], p499.get("mergeable"), p499.get("mergeable_state"),
          "head:", p499["head"]["sha"][:8], "base:", p499["base"]["sha"][:8])
    _, files499 = call("GET", f"/repos/{OWNER}/{REPO}/pulls/499/files")
    print("PR499 FILES:", [(f["filename"], f["additions"], f["deletions"]) for f in files499])
    # IntroSequence trace
    sha, text = get_text("src/components/IntroSequence.tsx")
    lines = text.splitlines()
    print("INTROSEQ blob:", sha, "lines:", len(lines))
    hits = [(i + 1, l) for i, l in enumerate(lines) if "PINNED_SUBTITLE_FONT" in l]
    print("PINNED_SUBTITLE_FONT hits:", hits)
    for n, _ in hits:
        for j in range(max(0, n - 11), min(len(lines), n + 5)):
            print(f"  L{j+1}: {lines[j]}")
    print("IMPORT lines mentioning subtitle/font:")
    for i, l in enumerate(lines):
        if ("import" in l and ("ont" in l or "itle" in l or "onst" in l)) or "SUBTITLE" in l:
            print(f"  L{i+1}: {l}")
    # tsconfig
    try:
        tsha, ttext = get_text("tsconfig.json")
        print("TSCONFIG blob:", tsha); print(ttext[:2000])
    except Exception as e:
        print("TSCONFIG fetch failed:", e)
    # code search for the constant name across repo
    try:
        _, search = call("GET", f"/repos/{OWNER}/{REPO}/search/code?q={quote('PINNED_SUBTITLE_FONT')}")
        print("CODE SEARCH PINNED_SUBTITLE_FONT total:", search.get("total_count"))
        for item in search.get("items", []):
            print("  ", item["path"])
    except Exception as e:
        print("CODE SEARCH failed:", e)
    try:
        _, search2 = call("GET", f"/repos/{OWNER}/{REPO}/search/code?q={quote('PINNED_SUBTITLE')}")
        print("CODE SEARCH PINNED_SUBTITLE total:", search2.get("total_count"))
        for item in search2.get("items", []):
            print("  ", item["path"])
    except Exception as e:
        print("CODE SEARCH2 failed:", e)
    result = {"main_sha": main_sha, "gh_pages_sha": gp_sha,
              "open_prs": [p["number"] for p in prs],
              "pr499": {"state": p499["state"], "mergeable": p499.get("mergeable"),
                        "mergeable_state": p499.get("mergeable_state"),
                        "head": p499["head"]["sha"], "base": p499["base"]["sha"],
                        "files": [(f["filename"], f["additions"], f["deletions"]) for f in files499]},
              "introseq_blob": sha, "introseq_lines": len(lines),
              "pinned_hits": hits}
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2)
    print("WROTE", OUT)
    return 0

if __name__ == "__main__":
    sys.exit(main())
