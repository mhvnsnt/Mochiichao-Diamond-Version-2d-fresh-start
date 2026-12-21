#!/usr/bin/env python3
"""Driver: run batches per scope in priority order until done or rate guard."""
import importlib.util, sys, time
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
spec = importlib.util.spec_from_file_location("eng", f"{HF}/push-everything-engine-20261220.py")
eng = importlib.util.module_from_spec(spec); spec.loader.exec_module(eng)

PLAN = [  # scope, start_batch, batch_files, batch_max_bytes
    ("human-characters", 2, 300, 80_000_000),
    ("goal-files", 1, 100, 10_000_000),
    ("luigi-mirror", 1, 10, 10_000_000),
    ("home-files", 1, 10, 10_000_000),
    ("animation-wiring", 1, 500, 60_000_000),
    ("goal-hidden-files", 1, 2000, 60_000_000),
]

# home-files -> private mirror (fresh-start is public, MEMORY is private)
eng.SCOPES["home-files"] = ("/home/hatch",
    "docs/lane-archives/human-characters-20261220/home-files", eng.gh.MIRROR)

for scope, start, bsize, bbytes in PLAN:
    batch_no = start
    # resume batch numbering from state
    st = eng.load_state()
    done_batches = [b["batch"] for b in st["batches"] if b["scope"] == scope]
    if done_batches:
        batch_no = max(done_batches) + 1
    while True:
        files = eng.missing_files(scope)
        print(f"[{scope}] {len(files)} missing, next batch {batch_no}", flush=True)
        if not files:
            break
        batch, total = [], 0
        for f in files:
            if batch and (len(batch) >= bsize or total + f["size"] > bbytes):
                break
            batch.append(f); total += f["size"]
        try:
            ok = eng.push_batch(scope, batch_no, batch)
        except Exception as e:
            eng.manifest(f"- ERROR {scope} batch {batch_no}: {type(e).__name__} {str(e)[:300]}")
            print("ERROR, stopping driver", flush=True)
            sys.exit(1)
        if not ok:
            print("HALTED, stopping driver", flush=True)
            sys.exit(2)
        batch_no += 1
        time.sleep(2)
print("DRIVER COMPLETE", flush=True)
