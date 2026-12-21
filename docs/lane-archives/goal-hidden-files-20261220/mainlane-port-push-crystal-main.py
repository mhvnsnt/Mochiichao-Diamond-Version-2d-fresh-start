import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def req(method, path, data=None):
    r = urllib.request.Request("https://api.github.com"+path, method=method, data=json.dumps(data).encode() if data is not None else None)
    r.add_header("Accept","application/vnd.github+json"); r.add_header("X-GitHub-Api-Version","2022-11-28"); r.add_header("User-Agent","Muse-GitHub-Api")
    if data is not None: r.add_header("Content-Type","application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=60) as resp:
            body=resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:500]}
F="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
C="mhvnsnt/Mochiichao-Crystal-Version-2d"
BASE="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/"
cand=json.load(open(BASE+"mainlane-port-missing-crystal_main.json"))
cand=[p for p in cand if p!="src/lib/gapfillS0.test.ts"]
print(f"port set: {len(cand)} files (gapfillS0 excluded, split-out)")
fm=json.load(open(BASE+"mainlane-port-tree-fresh_main.json"))
# verify crystal main head unchanged
s,br=req("GET", f"/repos/{C}/branches/main")
head=br['commit']['sha']; print(f"crystal main head: {head}")
assert head.startswith("a7c0f977"), f"HEAD MOVED: {head} - abort, re-audit needed"
s,existing=req("GET", f"/repos/{C}/branches/port/mainlane-fresh-52ce76b6")
print(f"port branch pre-check: {s} {existing if s!=200 else existing['commit']['sha']}")
assert s!=200, "port branch already exists - abort, do not overwrite"
s,commit=req("GET", f"/repos/{C}/commits/{head}")
base_tree=commit['commit']['tree']['sha']; print(f"base tree: {base_tree}")
# fetch fresh blobs + create crystal blobs
tree_entries=[]
for i,p in enumerate(cand):
    sha=fm[p][0]
    s,b=req("GET", f"/repos/{F}/git/blobs/{sha}")
    assert s==200 and 'content' in b, f"fresh blob fetch failed {p} {s} {b}"
    content=b['content']  # base64, already the exact bytes
    s2,cb=req("POST", f"/repos/{C}/git/blobs", {"content": content, "encoding": "base64"})
    assert s2 in (200,201), f"crystal blob create failed {p} {s2} {cb}"
    tree_entries.append({"path": p, "mode": "100644", "type": "blob", "sha": cb['sha']})
    if (i+1)%20==0: print(f"  blobs {i+1}/{len(cand)}")
print(f"blobs created: {len(tree_entries)}")
s,tr=req("POST", f"/repos/{C}/git/trees", {"base_tree": base_tree, "tree": tree_entries})
assert s in (200,201), f"tree create failed {s} {tr}"
print(f"new tree: {tr['sha']}")
s,cm=req("POST", f"/repos/{C}/git/commits", {"message": "port(main-lane): fresh-start main 52ce76b6 missing Gap-fill/battle/world libs + data (76 files, additions only)\n\nSource: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main 52ce76b6 (PR #65).\nScope: main-lane missing files only, verified by blob SHA+size diff vs Crystal main a7c0f977.\nExcluded: gapfillS0.test.ts (split out - it asserts WorldEngine/main differ content, see PR body),\nall other-lane files (sprites, garden, creature, cries, audio, tiles, human model sheets),\nand all differ files (no overwrites, no deletions, no force-push).", "tree": tr['sha'], "parents": [head]})
assert s in (200,201), f"commit create failed {s} {cm}"
print(f"new commit: {cm['sha']}")
s,ref=req("POST", f"/repos/{C}/git/refs", {"ref": "refs/heads/port/mainlane-fresh-52ce76b6", "sha": cm['sha']})
assert s in (200,201), f"ref create failed {s} {ref}"
print(f"branch created: {ref}")
body="""## Main-lane port: fresh-start main 52ce76b6 -> Crystal main

**Source:** mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main `52ce76b6` (PR #65 merged 2026-10-30 18:50 CDT)
**Target base:** Crystal main `a7c0f977`
**Scope (main lane only, additions only, 0 deletions):** 76 files that exist on fresh-start main and are absent from Crystal main, verified by blob SHA + size diff:
- `src/lib/` Gap-fill / battle / world libs + their tests (battleBackground, battlePayoff, cheatCodes, drops, encounters, fieldTechniques, greetings, habitatS2, honor, itemMeaning, livingWorld, moveAnimation, moveFullPool, musicPlacement, place, rangerDefense, shopPricing, soundCues/soundEcology/soundCoverage, spawnSelector, styleProfiles, tileAnime, worldBattleCore, worldClock, worldMoveBridge, backSpriteGate, dayNightMenuVariants.world)
- `src/lib/generated/` fullMovePool.json, fullpool_moves_catalogue.ts, moveAnimationRegistry.json
- `src/data/core/` battle-scenes, ecology/biomes, encounter-modes, greetings, honor/*, living-world/*, map-battle-bg + schemas
- `src/components/game/` BattlePayoffSequence.tsx, BattleSceneBackdrop.tsx, CheatCodesPanel.tsx

**Deliberately NOT in this PR:**
- `src/lib/gapfillS0.test.ts` — split out: it asserts fresh-start WorldEngine.tsx/main.tsx content (PR #27 dex-key fix + IndexedDB restore call) that Crystal's differ WorldEngine (111,342 B vs fresh 203,486 B) / main.tsx do not carry. Porting the test alone would go red; the differ-file decision is a separate Mars/other-lane item, not a silent overwrite.
- All differ files (121 on Crystal main) — no overwrites. Crystal cries (229k vs fresh 24-50k), species.json, WorldEngine, gameStore, music.ts (7648 B PR #104-era player, per Title Music lane) and audio-system (per World Builder lane) are parallel-lineage versions, not stale copies.
- Other lanes: sprites, human model sheets/hands, garden, creature-mode, cries/audio tracks, bw2/hgss tiles, show docs — left to their lanes.
- `.orig` backup files — junk, not ported.

**Gate:** merge only if mergeable CLEAN and CI checks pass. These files are verbatim from fresh-start main; their tests import differ files on Crystal (e.g. gameStore, moves, FullWorldMaps) — CI is the arbiter for any differ-API mismatch.
"""
s,pr=req("POST", f"/repos/{C}/pulls", {"title": "port(main-lane): fresh-start main 52ce76b6 missing Gap-fill/battle/world libs (76 files, additions only)", "head": "port/mainlane-fresh-52ce76b6", "base": "main", "body": body})
assert s in (200,201), f"PR create failed {s} {pr}"
print(f"PR: {pr.get('number')} {pr.get('html_url')} mergeable={pr.get('mergeable')} state={pr.get('state')}")
json.dump({"pr": pr.get('number'), "url": pr.get('html_url'), "head": cm['sha'], "files": cand}, open(BASE+"mainlane-port-crystal-main-pr.json","w"), indent=1)
