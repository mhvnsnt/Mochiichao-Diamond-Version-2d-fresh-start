#!/usr/bin/env python3
"""Read-only font trace for IntroSequence PINNED_SUBTITLE_FONT (line 471).
Fetch menuEditor, fonts, package.json scripts, and all subtitleFontStack /
fontById usages inside IntroSequence + nearby title files from live main."""
import base64, json, sys, urllib.error, urllib.request
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path):
    req = urllib.request.Request("https://api.github.com" + path, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:400]}", flush=True)
        raise

def get_text(path, ref="main"):
    _, obj = call("GET", f"/repos/{OWNER}/{REPO}/contents/{quote(path)}?ref={quote(ref)}")
    return obj["sha"], base64.b64decode(obj["content"]).decode()

def show(path, needle, context=3):
    try:
        sha, text = get_text(path)
    except Exception as e:
        print(f"{path}: FETCH FAILED {e}"); return
    lines = text.splitlines()
    print(f"\n== {path} (blob {sha[:8]}, {len(lines)} lines) ==")
    for i, l in enumerate(lines):
        if needle in l:
            for j in range(max(0, i - context), min(len(lines), i + context + 1)):
                print(f"  L{j+1}: {lines[j]}")
            print("  ---")

def main():
    _, pkg = get_text("package.json")
    for line in pkg.splitlines():
        if "lint" in line or "tsc" in line or "validate" in line:
            print("PKG:", line.strip())
    show("src/components/IntroSequence.tsx", "subtitleFontStack", context=2)
    show("src/components/IntroSequence.tsx", "fontById", context=2)
    show("src/lib/menuEditor.ts", "subtitleFontStack", context=6)
    show("src/lib/fonts.ts", "fontById", context=8)
    # search other files that render DIAMOND VERSION subtitle for the font they use
    for p in ["src/components/game/TitleStartScreen.tsx", "src/lib/lockedV32Menu.ts"]:
        show(p, "DIAMOND VERSION", context=4)
    return 0

if __name__ == "__main__":
    sys.exit(main())
