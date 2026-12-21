"""Batch 2526 RUN check + local re-verification (adapted from the 2525 IDLE land script).

Gate: parent probes 0605a/b FULL-OK ~06:05 + this run probes rc=0; boot Nov 20 11:42:24 UTC (reboot #40) cleared collapse event 45; /tmp wiped by reboot #40, 2526 RUN re-run FRESH from sources (not copy-back). Re-land queue 2526-2532, 2534-2544, 2547-2567 (39 batches); 2525 IDLE (470th/499th) landed just before; this run, if it lands, is 471st home / 500th consecutive on the parent file-count basis.
Expected upstream md5 81dbbd3c or 624099ff (known record-serialization difference), per-entry identical to the 2533 baseline wh_batch2533_guard_fresh_upstream.json (62 entries). If upstream entries changed, do NOT land.
Eye-check: previews/run.png judged visually firsthand; must unambiguously show RUN (orange mannequin mid-sprint, torso leaning forward, one leg extended forward foot off floor, trailing leg bent foot raised, arms pumping).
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
OUT_HOME = os.path.join(HOME, "wh_batch2526_run_land_fresh_upstream.json")
OUT_TMP = "/tmp/wh_batch2526_run_land_fresh_upstream.json"
PREV = None
for cand in ("wh_batch2533_guard_fresh_upstream.json", "wh_batch2526_walk_fresh_upstream.json", "wh_batch2522_fresh_upstream.json", "wh_batch2516_fresh_upstream.json", "wh_batch2515_fresh_upstream.json", "wh_batch2513_fresh_upstream.json", "wh_batch2510_fresh_upstream.json", "wh_batch2509_fresh_upstream.json", "wh_batch2508_fresh_upstream.json", "wh_batch2507_fresh_upstream.json", "wh_batch2504_fresh_upstream.json", "wh_batch2502_fresh_upstream.json", "wh_batch2494_fresh_upstream.json", "wh_batch2494_fresh_upstream_parent.json", "wh_batch2493_fresh_upstream.json", "wh_batch2492_fresh_upstream.json", "wh_batch2491_fresh_upstream.json", "wh_batch2490_fresh_upstream.json", "wh_batch2489_fresh_upstream.json", "wh_batch2488_fresh_upstream.json", "wh_batch2486_fresh_upstream.json", "wh_batch2483_fresh_upstream.json", "wh_batch2482_fresh_upstream.json", "wh_batch2481_fresh_upstream.json", "wh_batch2480_fresh_upstream.json", "wh_batch2478_fresh_upstream.json", "wh_batch2477_fresh_upstream.json", "wh_batch2476_fresh_upstream.json", "wh_batch2473_fresh_upstream.json", "wh_batch2472_fresh_upstream.json", "wh_batch2470_fresh_upstream.json", "wh_batch2469_fresh_upstream.json", "wh_batch2467_fresh_upstream.json", "wh_batch2466_fresh_upstream.json", "wh_batch2465_fresh_upstream.json", "wh_batch2462_fresh_upstream.json", "wh_batch2461_fresh_upstream.json", "wh_batch2460_fresh_upstream.json", "wh_batch2452_fresh_upstream.json", "wh_batch2444_fresh_upstream.json", "wh_batch2443_fresh_upstream.json", "wh_batch2442_fresh_upstream.json", "wh_batch2438_fresh_upstream.json", "wh_batch2436_fresh_upstream.json", "wh_batch2434_fresh_upstream.json", "wh_batch2432_fresh_upstream.json", "wh_batch2430_fresh_upstream.json", "wh_batch2429_fresh_upstream.json", "wh_batch2428_fresh_upstream.json", "wh_batch2420_fresh_upstream.json", "wh_batch2418_fresh_upstream.json", "wh_batch2413_fresh_upstream.json", "wh_batch2411_fresh_upstream.json", "wh_batch2410_fresh_upstream.json", "wh_batch2408_fresh_upstream.json", "wh_batch2407_fresh_upstream.json", "wh_batch2406_fresh_upstream.json", "wh_batch2404_fresh_upstream.json", "wh_batch2402_fresh_upstream.json", "wh_batch2399_fresh_upstream.json", "wh_batch2396_fresh_upstream.json", "wh_batch2392_fresh_upstream.json", "wh_batch2391_fresh_upstream.json", "wh_batch2390_fresh_upstream.json", "wh_batch2388_fresh_upstream.json", "wh_batch2384_fresh_upstream.json", "wh_batch2383_fresh_upstream.json", "wh_batch2377_fresh_upstream.json", "wh_batch2376_fresh_upstream.json", "wh_batch2375_fresh_upstream.json", "wh_batch2374_fresh_upstream.json", "wh_batch2373_fresh_upstream.json", "wh_batch2372_fresh_upstream.json", "wh_batch2371_fresh_upstream.json", "wh_batch2367_fresh_upstream.json", "wh_batch2363_fresh_upstream.json", "wh_batch2362_fresh_upstream.json", "wh_batch2361_fresh_upstream.json", "wh_batch2359_fresh_upstream.json", "wh_batch2358_fresh_upstream.json", "wh_batch2351_fresh_upstream.json", "wh_batch2350_fresh_upstream.json", "wh_batch2345_fresh_upstream.json", "wh_batch2341_fresh_upstream.json", "wh_batch2340_fresh_upstream.json", "wh_batch2338_fresh_upstream.json", "wh_batch2337_fresh_upstream.json", "wh_batch2336_fresh_upstream.json", "wh_batch2335_fresh_upstream.json", "wh_batch2334_fresh_upstream.json", "wh_batch2332_fresh_upstream.json", "wh_batch2319_fresh_upstream.json", "wh_batch2318_fresh_upstream.json", "wh_batch2317_fresh_upstream.json", "wh_batch2316_fresh_upstream.json", "wh_batch2315_fresh_upstream.json", "wh_batch2314_fresh_upstream.json", "wh_batch2313_fresh_upstream.json", "wh_batch2312_fresh_upstream.json", "wh_batch2303_fresh_upstream.json", "wh_batch2302_fresh_upstream.json", "wh_batch2301_fresh_upstream.json", "wh_batch2293_fresh_upstream.json", "wh_batch2290_fresh_upstream.json", "wh_batch2289_fresh_upstream.json", "wh_batch2288_fresh_upstream.json", "wh_batch2287_fresh_upstream.json", "wh_batch2286_fresh_upstream.json", "wh_batch2284_fresh_upstream.json", "wh_batch2283_fresh_upstream.json", "wh_batch2282_fresh_upstream.json", "wh_batch2281_fresh_upstream.json", "wh_batch2280_fresh_upstream.json", "wh_batch2279_fresh_upstream.json", "wh_batch2278_fresh_upstream.json", "wh_batch2277_fresh_upstream.json", "wh_batch2276_fresh_upstream.json", "wh_batch2275_fresh_upstream.json", "wh_batch2274_fresh_upstream.json", "wh_batch2273_fresh_upstream.json", "wh_batch2272_fresh_upstream.json", "wh_batch2271_fresh_upstream.json", "wh_batch2269_fresh_upstream.json", "wh_batch2268_fresh_upstream.json", "wh_batch2267_fresh_upstream.json", "wh_batch2266_fresh_upstream.json", "wh_batch2265_fresh_upstream.json", "wh_batch2264_fresh_upstream.json", "wh_batch2263_fresh_upstream.json", "wh_batch2262_fresh_upstream.json", "wh_batch2261_fresh_upstream.json", "wh_batch2260_fresh_upstream.json", "wh_batch2259_fresh_upstream.json", "wh_batch2258_fresh_upstream.json", "wh_batch2257_fresh_upstream.json", "wh_batch2256_fresh_upstream.json", "wh_batch2255_fresh_upstream.json", "wh_batch2254_fresh_upstream.json", "wh_batch2253_fresh_upstream.json", "wh_batch2252_fresh_upstream.json", "wh_batch2251_fresh_upstream.json", "wh_batch2250_fresh_upstream.json", "wh_batch2249_fresh_upstream.json", "wh_batch2248_fresh_upstream.json", "wh_batch2247_fresh_upstream.json", "wh_batch2246_fresh_upstream.json", "wh_batch2245_fresh_upstream.json", "wh_batch2244_fresh_upstream.json", "wh_batch2243_fresh_upstream.json", "wh_batch2242_fresh_upstream.json"):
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
                print(f"DIFF {key}/{n}: prev={sb.get(n)}  2526-run={sa.get(n)}")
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
