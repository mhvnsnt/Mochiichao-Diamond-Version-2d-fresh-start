#!/usr/bin/env python3
"""Verify PR #424 landing: all 13 files blob-SHA-matched on main 60bccfa4.
Also fetch check-runs on PR head 39895f1a (gate state at merge)."""
import json, sys, urllib.request, urllib.error, urllib.parse
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
EXPECTED = {
    "docs/regions3-5-maps-audit-20261113.md": "788e85a9ba06aa38f93dbd287db156bc592b8eed",
    "package.json": "ff74c7bb721283d006b810fa6c29bc8747d9fb68",
    "src/data/core/encounters.json": "74ed84f49125ccbaa9f2dc36a7bc769e5e602227",
    "src/data/core/map-battle-bg.json": "ff4899ba2a81704781db02fd5c218874e66dbbd2",
    "src/lib/battleBackground.test.ts": "9c3f0bc3ab819246bd2b6927761154a6199a3dee",
    "src/lib/dexAreas.test.ts": "5bbac212d219d2595c87d39758665e39b8c39c7a",
    "src/lib/musicPlacement.ts": "66fddcbed46551be028aeb876f6b2f5ced4030b1",
    "src/lib/trainer-teams.test.ts": "3a5fee9b3a1c3b7f48b8cdb59407f7aeb3820cbf",
    "src/world/FullWorldMaps.ts": "cb0f0da0189db359bf85ed9a7b3aac2c40e3e75c",
    "staging/regions3-5-maps/gen.py": "44aa85052bc2be4fa983b369c3f12b3c0c3ef702",
    "staging/regions3-5-maps/regions3-5-maps-checkpoint-20261113.md": "2756f6e874fea09b9f7a721ff2289d93dd41c57d",
    "tests/region1-rescue.test.ts": "f024ca6ab3ea0703b3fc837f34305e5f01da7877",
    "tests/regions3-5-maps.test.ts": "c08ce8c10e3dde0a3975518c2825cf1bfbbeed90",
}
HEAD = "39895f1aca88b83fe44d35340a87b3b1e8057b23"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        body = resp.read()
        return json.loads(body.decode("utf-8")) if body else {}

ok = 0
for path, want in EXPECTED.items():
    enc = urllib.parse.quote(path)
    try:
        d = get(f"/repos/{REPO}/contents/{enc}?ref=main")
        got = d.get("sha")
        size = d.get("size")
    except Exception as e:
        got, size = f"ERROR {e}", None
    match = (got == want)
    ok += 1 if match else 0
    print(("MATCH " if match else "MISMATCH ") + f"{path} {got} {size}B (want {want})")
print(f"BLOB: {ok}/{len(EXPECTED)} MATCH on main")

try:
    cr = get(f"/repos/{REPO}/commits/{HEAD}/check-runs?per_page=100")
    for c in cr.get("check_runs", []):
        print(f"CHECK {c['name']}: {c['status']}/{c['conclusion']} @ {c.get('completed_at')}")
except Exception as e:
    print("CHECK-RUNS ERROR", e)
