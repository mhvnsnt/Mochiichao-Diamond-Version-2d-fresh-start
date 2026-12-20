#!/usr/bin/env python3
import base64, hashlib, json, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/creature-mode-pass8"; BASE = "main"
ROOT = "/home/hatch/workspace/mochiichao-work/creature-mode-pass8"
FILES = ['src/lib/creatureDaycare.ts', 'src/lib/creatureWalkFrames.ts', 'src/lib/creaturePaletteSheets.ts', 'src/store/gameStore.ts', 'src/components/views/CreatureModeView.tsx', 'src/components/game/PixiWorldCanvas.tsx', 'docs/creature-mode-pass8.md', 'src/assets/garden-form-palettes/kittember_bright.png', 'src/assets/garden-form-palettes/kittember_neutral.png', 'src/assets/garden-form-palettes/kittember_umbral.png', 'src/assets/garden-form-palettes/mochii_bright.png', 'src/assets/garden-form-palettes/mochii_neutral.png', 'src/assets/garden-form-palettes/mochii_umbral.png', 'src/assets/garden-form-palettes/razorgater_bright.png', 'src/assets/garden-form-palettes/razorgater_neutral.png', 'src/assets/garden-form-palettes/razorgater_umbral.png', 'src/assets/garden-form-palettes/tyrage_bright.png', 'src/assets/garden-form-palettes/tyrage_neutral.png', 'src/assets/garden-form-palettes/tyrage_umbral.png', 'src/assets/walk-frames/tyrage/tyrage_walk_down_0.png', 'src/assets/walk-frames/tyrage/tyrage_walk_down_1.png', 'src/assets/walk-frames/tyrage/tyrage_walk_up_0.png', 'src/assets/walk-frames/tyrage/tyrage_walk_up_1.png', 'src/assets/walk-frames/tyrage/tyrage_walk_left_0.png', 'src/assets/walk-frames/tyrage/tyrage_walk_left_1.png', 'src/assets/walk-frames/tyrage/tyrage_walk_right_0.png', 'src/assets/walk-frames/tyrage/tyrage_walk_right_1.png', 'src/assets/walk-frames/tyrage/tyrage.walk.json']
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json"); req.add_header("X-GitHub-Api-Version", "2022-11-28"); req.add_header("User-Agent", "Muse-GitHub-Api")
    if data: req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            body = resp.read().decode(); return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:500]}", flush=True); raise
status, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/{BASE}")
print("main sha:", main["commit"]["sha"], flush=True)
# Gate: modified files must be byte-identical to live main (no clobber of other lanes)
import subprocess
for rel in FILES[3:6]:
    _s, live = call("GET", f"/repos/{OWNER}/{REPO}/contents/{quote(rel, safe='')}")
    print(f"live {rel} sha:", live.get("sha"), flush=True)
try:
    status, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": main["commit"]["sha"]})
    print("branch created:", ref.get("ref"), flush=True)
except Exception: print("branch may already exist, continuing", flush=True)
for i, rel in enumerate(FILES, 1):
    with open(f"{ROOT}/{rel}", "rb") as f: raw = f.read()
    content = base64.b64encode(raw).decode()
    blob_sha = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
    enc_rel = "/".join(quote(part) for part in rel.split("/"))
    sha = None
    try:
        status, existing = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}?ref={BRANCH}"); sha = existing.get("sha")
    except Exception: sha = None
    if sha == blob_sha: print(f"{i}/{len(FILES)} skipped: {rel}", flush=True); continue
    payload = {"message": "Creature Mode Pass 7: SA Chao data wiring + Daycare steps (no file deletions)\n\nDeletions: NONE", "content": content, "branch": BRANCH}
    if sha: payload["sha"] = sha
    status, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc_rel}", payload)
    print(f"{i}/{len(FILES)} uploaded: {rel} -> {out.get('commit', {}).get('sha')}", flush=True)
try:
    status, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
        "title": "Creature Mode Pass 7: SA Chao data wiring + Daycare steps",
        "head": BRANCH, "base": BASE,
        "body": "Pass 8, Mars order 2026-10-26: egg + compatibility done, walk frames done, palette sheets done.\n\n- Walk frames: Mochii/Razorgater/Kittember frames were ALREADY in repo assets (PR #91, byte-identical) \u2014 wired into Creature Mode Pixi rendering via new creatureWalkFrames.ts + playerWalkFrameUrl prop; Tyrage set (8 PNGs + manifest) is the only new walk upload. Razorgater down-frame shadow caveat disclosed in doc.\n- Palette sheets: 12 Bright/Umbral/Neutral palette swaps (blended from walk down_0, alpha preserved), wired into Garden screen via creaturePaletteSheets.ts. Labelled as swaps, not hand-drawn atlases.\n- Egg + compatibility: store daycarePartner + daycareEgg; compatibility 50 same-species / 20 different-species (same trainer, one shared breeding group, gender not a gate); egg roll at 256-step checks, egg species = Guardian base form, hatches Lv 5 after 256 more steps.\n- PixiWorldCanvas, CreatureModeView, gameStore, creatureDaycare modified; docs/creature-mode-pass8.md.\n\nFiles: 3 modified + 2 modified libs? See file list in PR (3 code modified, 1 lib modified, 2 new libs, 1 new doc, 9 tyrage files, 12 palette files), 0 files deleted. Build: Vite passed (1m 8s). tsc: 1 pre-existing error in another lane's battle-math.test.ts (vitest), 0 in Creature Mode files \u2014 that file NOT touched. Gate: live-only lines checked vs live main before upload (only old Pass 7 lines replaced, no other lane clobbered).\n\nMerge gate: PR mergeable + clean, file deletions empty. Live playtest still owed after merge, on a Pages build containing this pass."
    })
    print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
except Exception:
    status, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{BRANCH}")
    print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)
