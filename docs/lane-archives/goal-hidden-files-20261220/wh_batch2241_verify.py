import json, os, hashlib
W = "/home/hatch/workspace/mochiichao-work/western-heart-anims"
m = json.load(open(os.path.join(W, "wiring-manifest.json")))
print("manifest md5", hashlib.md5(open(os.path.join(W,"wiring-manifest.json"),"rb").read()).hexdigest())
print("counts", json.dumps(m.get("counts"), sort_keys=True))
clips = m.get("clips", [])
print("clips", len(clips))
missing_stage, missing_prev = [], []
for c in clips:
    sp = c.get("staged_path") or c.get("path") or ""
    p = sp if os.path.isabs(sp) else os.path.join(W, sp)
    if sp and not os.path.exists(p): missing_stage.append((c.get("id"), sp))
    for k in ("preview","preview_path","preview_png"):
        if c.get(k):
            pp = c[k] if os.path.isabs(c[k]) else os.path.join(W, c[k])
            if not os.path.exists(pp): missing_prev.append((c.get("id"), k, c[k]))
print("missing staged_path:", len(missing_stage), missing_stage[:5])
print("missing preview refs:", len(missing_prev), missing_prev[:5])
print("pending_not_wired:", json.dumps(m.get("pending_not_wired"), indent=1)[:800])
print("batch4_not_wired:", json.dumps(m.get("batch4_not_wired"), indent=1)[:800])
ids = [c.get("id") for c in clips]
print("has ual2-reaction-no:", "ual2-reaction-no" in ids)
print("has Idle_No_Loop id:", [i for i in ids if i and "Idle_No_Loop" in i])
print("has idle_no_loop:", [i for i in ids if i and "idle_no_loop" in i.lower()])
print("retarget non-pending:", sum(1 for c in clips if c.get("retarget_status") != "pending"))
tot_f = tot_b = 0
for d in ("staging","staging-ual2","staging-cape-jones"):
    for root,_,fs in os.walk(os.path.join(W,d)):
        for f in fs:
            tot_f += 1; tot_b += os.path.getsize(os.path.join(root,f))
print("staging files/bytes:", tot_f, tot_b)
pv = [f for f in os.listdir(os.path.join(W,"previews")) if f.lower().endswith(".png")]
print("previews png:", len(pv))
