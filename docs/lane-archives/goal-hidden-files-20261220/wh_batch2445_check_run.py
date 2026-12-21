"""Batch 2445 upstream check + local re-verification (pre-authored on home by the 2026 run from the 2444 script).

Gate: EVENT-29 cleared ~20:11-20:13 CST 2026-11-18 via VM reboot #25 (probe 2440b FULL-OK both paths; adopted onset (19:44:05, ~19:46:45], block ~26-29 min per parent adjudication 20:24 — the loose (19:43, 20:08] / "~3-28 min" framing in earlier scripts is superseded); 2444 home write succeeded firsthand (gate probe 2444a FULL-OK both paths), clearance held. PREV = home-landed wh_batch2444_fresh_upstream.json.
Batches 2414-2444 were check-only no-ops (2440 /tmp-only under event-29) (upstream md5 81dbbd3c unchanged; 2422 RUN PASS, 2423 ATTACK-PUNCH PASS, 2424 DANCE PASS, 2430 WALK PASS, 2431 IDLE PASS, 2432 RUN PASS, 2433 ATTACK-PUNCH PASS, 2434 DANCE PASS, 2435 GUARD PASS, 2436 SIT PASS, 2437 WALK PASS, 2438 IDLE PASS, 2439 RUN PASS, 2440 ATTACK-PUNCH PASS, 2441 DANCE PASS, 2442 GUARD PASS, 2443 SIT PASS, 2444 WALK PASS firsthand).
All records since 2238 share md5 81dbbd3c, so diffing vs any landed record is equivalent when all 6 dirs are identical.
Eye-check for 2445: IDLE (previews/idle.png) — rotation SIT→WALK→IDLE→RUN→ATTACK-PUNCH→DANCE→GUARD→SIT; WALK was 2444. NOTE: live Pages fresh-start still 404 in 2444 (9,115 B, md5 1eb970ce); western-heart back HTTP 200 since 2441; restorer not established.
"""
import hashlib
import json
import os
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())


DIRS = [
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
]

HOME = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
OUT_HOME = os.path.join(HOME, "wh_batch2445_fresh_upstream.json")
OUT_TMP = "/tmp/wh_batch2445_fresh_upstream.json"
PREV = None
for cand in ("wh_batch2444_fresh_upstream.json", "wh_batch2443_fresh_upstream.json", "wh_batch2442_fresh_upstream.json", "wh_batch2438_fresh_upstream.json", "wh_batch2436_fresh_upstream.json", "wh_batch2434_fresh_upstream.json", "wh_batch2432_fresh_upstream.json", "wh_batch2430_fresh_upstream.json", "wh_batch2429_fresh_upstream.json", "wh_batch2428_fresh_upstream.json", "wh_batch2420_fresh_upstream.json", "wh_batch2418_fresh_upstream.json", "wh_batch2413_fresh_upstream.json", "wh_batch2411_fresh_upstream.json", "wh_batch2410_fresh_upstream.json", "wh_batch2408_fresh_upstream.json", "wh_batch2407_fresh_upstream.json", "wh_batch2406_fresh_upstream.json", "wh_batch2404_fresh_upstream.json", "wh_batch2402_fresh_upstream.json", "wh_batch2399_fresh_upstream.json", "wh_batch2396_fresh_upstream.json", "wh_batch2392_fresh_upstream.json", "wh_batch2391_fresh_upstream.json", "wh_batch2390_fresh_upstream.json", "wh_batch2388_fresh_upstream.json", "wh_batch2384_fresh_upstream.json", "wh_batch2383_fresh_upstream.json", "wh_batch2377_fresh_upstream.json", "wh_batch2376_fresh_upstream.json", "wh_batch2375_fresh_upstream.json", "wh_batch2374_fresh_upstream.json", "wh_batch2373_fresh_upstream.json", "wh_batch2372_fresh_upstream.json", "wh_batch2371_fresh_upstream.json", "wh_batch2367_fresh_upstream.json", "wh_batch2363_fresh_upstream.json", "wh_batch2362_fresh_upstream.json", "wh_batch2361_fresh_upstream.json", "wh_batch2359_fresh_upstream.json", "wh_batch2358_fresh_upstream.json", "wh_batch2351_fresh_upstream.json", "wh_batch2350_fresh_upstream.json", "wh_batch2345_fresh_upstream.json", "wh_batch2341_fresh_upstream.json", "wh_batch2340_fresh_upstream.json", "wh_batch2338_fresh_upstream.json", "wh_batch2337_fresh_upstream.json", "wh_batch2336_fresh_upstream.json", "wh_batch2335_fresh_upstream.json", "wh_batch2334_fresh_upstream.json", "wh_batch2332_fresh_upstream.json", "wh_batch2319_fresh_upstream.json", "wh_batch2318_fresh_upstream.json", "wh_batch2317_fresh_upstream.json", "wh_batch2316_fresh_upstream.json", "wh_batch2315_fresh_upstream.json", "wh_batch2314_fresh_upstream.json", "wh_batch2313_fresh_upstream.json", "wh_batch2312_fresh_upstream.json", "wh_batch2303_fresh_upstream.json", "wh_batch2302_fresh_upstream.json", "wh_batch2301_fresh_upstream.json", "wh_batch2293_fresh_upstream.json", "wh_batch2290_fresh_upstream.json", "wh_batch2289_fresh_upstream.json", "wh_batch2288_fresh_upstream.json", "wh_batch2287_fresh_upstream.json", "wh_batch2286_fresh_upstream.json", "wh_batch2284_fresh_upstream.json", "wh_batch2283_fresh_upstream.json", "wh_batch2282_fresh_upstream.json", "wh_batch2281_fresh_upstream.json", "wh_batch2280_fresh_upstream.json", "wh_batch2279_fresh_upstream.json", "wh_batch2278_fresh_upstream.json", "wh_batch2277_fresh_upstream.json", "wh_batch2276_fresh_upstream.json", "wh_batch2275_fresh_upstream.json", "wh_batch2274_fresh_upstream.json", "wh_batch2273_fresh_upstream.json", "wh_batch2272_fresh_upstream.json", "wh_batch2271_fresh_upstream.json", "wh_batch2269_fresh_upstream.json", "wh_batch2268_fresh_upstream.json", "wh_batch2267_fresh_upstream.json", "wh_batch2266_fresh_upstream.json", "wh_batch2265_fresh_upstream.json", "wh_batch2264_fresh_upstream.json", "wh_batch2263_fresh_upstream.json", "wh_batch2262_fresh_upstream.json", "wh_batch2261_fresh_upstream.json", "wh_batch2260_fresh_upstream.json", "wh_batch2259_fresh_upstream.json", "wh_batch2258_fresh_upstream.json", "wh_batch2257_fresh_upstream.json", "wh_batch2256_fresh_upstream.json", "wh_batch2255_fresh_upstream.json", "wh_batch2254_fresh_upstream.json", "wh_batch2253_fresh_upstream.json", "wh_batch2252_fresh_upstream.json", "wh_batch2251_fresh_upstream.json", "wh_batch2250_fresh_upstream.json", "wh_batch2249_fresh_upstream.json", "wh_batch2248_fresh_upstream.json", "wh_batch2247_fresh_upstream.json", "wh_batch2246_fresh_upstream.json", "wh_batch2245_fresh_upstream.json", "wh_batch2244_fresh_upstream.json", "wh_batch2243_fresh_upstream.json", "wh_batch2242_fresh_upstream.json"):
    p = os.path.join(HOME, cand)
    if os.path.exists(p):
        PREV = p
        break

out = {}
for repo, path in DIRS:
    data = get(f"/repos/{repo}/contents/{path}")
    assert isinstance(data, list), (repo, path, data)
    out[f"{repo}/{path}"] = sorted(
        [{"name": e["name"], "type": e["type"], "size": e["size"], "sha": e["sha"]} for e in data],
        key=lambda x: x["name"],
    )
    print(f"{repo}/{path}: {len(data)} entries")

try:
    json.dump(out, open(OUT_HOME, "w"), indent=1, sort_keys=True)
    OUT = OUT_HOME
    print("written", OUT_HOME)
except OSError as e:
    json.dump(out, open(OUT_TMP, "w"), indent=1, sort_keys=True)
    OUT = OUT_TMP
    print("home write failed (%s); wrote fallback %s" % (e, OUT_TMP))

print("md5", hashlib.md5(open(OUT, "rb").read()).hexdigest())
print("diffing vs", PREV)

prev = json.load(open(PREV))
diffs = []
for key in sorted(set(out) | set(prev)):
    if out.get(key) != prev.get(key):
        diffs.append(key)
        sa = {e["name"]: e for e in (out.get(key) or [])}
        sb = {e["name"]: e for e in (prev.get(key) or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: prev={sb.get(n)}  2413={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)

# --- read-only local re-verification ---
BASE = "/home/hatch/workspace/mochiichao-work/western-heart-anims"
m = json.load(open(os.path.join(BASE, "wiring-manifest.json")))
print("manifest md5", hashlib.md5(open(os.path.join(BASE, "wiring-manifest.json"), "rb").read()).hexdigest())
print("manifest clips_wired", m["counts"]["clips_wired"])
print("manifest counts", m["counts"])
total_files = 0
total_bytes = 0
for d in ("staging", "staging-ual2", "staging-cape-jones"):
    for root, _dirs, files in os.walk(os.path.join(BASE, d)):
        for f in files:
            total_files += 1
            total_bytes += os.path.getsize(os.path.join(root, f))
print("staging totals", total_files, total_bytes)
clips = m.get("clips", [])
missing_path = 0
missing_preview = 0
for c in clips:
    sp = c.get("staged_path")
    if sp and not os.path.exists(os.path.join(BASE, sp)):
        missing_path += 1
    pv = c.get("preview") or c.get("preview_path")
    if pv and not os.path.exists(os.path.join(BASE, pv)):
        missing_preview += 1
print("clips checked", len(clips), "missing staged_path", missing_path, "missing preview", missing_preview)
prev_dir = os.path.join(BASE, "previews")
nprev = sum(len(fs) for _r, _d, fs in os.walk(prev_dir))
print("previews files", nprev)
print("pending_not_wired", len(m.get("pending_not_wired", [])))
print("batch4_not_wired", len(m.get("batch4_not_wired", [])))
