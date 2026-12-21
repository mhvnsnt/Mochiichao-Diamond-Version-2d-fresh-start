#!/usr/bin/env python3
"""Find where PINNED_SUBTITLE_FONT is defined/imported: menuEditor.ts,
TitleStartScreen.tsx, IntroSequence.tsx imports. Read-only."""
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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
        body = resp.read().decode()
        return json.loads(body) if body else {}

def get_text(path, ref="main"):
    obj = call("GET", f"/repos/{OWNER}/{REPO}/contents/{quote(path)}?ref={quote(ref)}")
    return obj["sha"], base64.b64decode(obj["content"]).decode()

def dump(path, needles):
    sha, text = get_text(path)
    lines = text.splitlines()
    print(f"\n== {path} blob {sha[:8]} {len(lines)} lines ==")
    for i, l in enumerate(lines):
        if any(n in l for n in needles):
            print(f"  L{i+1}: {l}")
    print("  -- first 40 lines (imports) --")
    for j in range(min(40, len(lines))):
        print(f"  L{j+1}: {lines[j]}")

def main():
    dump("src/lib/menuEditor.ts", ["PINNED_SUBTITLE_FONT", "SUBTITLE"])
    dump("src/components/game/TitleStartScreen.tsx", ["PINNED_SUBTITLE_FONT"])
    dump("src/components/IntroSequence.tsx", ["PINNED_SUBTITLE_FONT", "subFont"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
