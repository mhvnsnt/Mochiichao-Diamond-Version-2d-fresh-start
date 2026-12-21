import calendar, json, os, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO
WORK = "/home/hatch/workspace/mochiichao-work"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
out = {}
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request(BASE + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}
s, commit = get("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_sha"] = commit.get("sha")
out["main_short"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:160]
s, prs = get("/pulls?state=open&per_page=100")
out["open_prs"] = sorted([p["number"] for p in prs]) if isinstance(prs, list) else {"error": prs}
for n in (408, 409):
    s, pr = get("/pulls/%d" % n)
    if isinstance(pr, dict) and "number" in pr:
        out["pr_%d" % n] = {"state": pr.get("state"), "merged": pr.get("merged"),
                            "merge_commit_sha": pr.get("merge_commit_sha"),
                            "merged_at": pr.get("merged_at"), "title": (pr.get("title") or "")[:100]}
    else:
        out["pr_%d" % n] = {"error": pr}
def count_ext(root, ext):
    n = 0
    for dp, _, files in os.walk(root):
        n += sum(1 for f in files if f.lower().endswith(ext))
    return n
out["bake_png"] = count_ext(os.path.join(WORK, "sprites-bake"), ".png")
out["bake_json"] = count_ext(os.path.join(WORK, "sprites-bake"), ".json")
out["rigged_png"] = count_ext(os.path.join(WORK, "sprites-bake", "rigged"), ".png")
out["sprite_art_webp"] = count_ext(os.path.join(WORK, "sprite-art"), ".webp")
proof = 0
for dp, dns, files in os.walk(os.path.join(WORK, "sprites-bake")):
    if "proof" in os.path.basename(dp).lower():
        proof += len(files)
out["v2_proof_files"] = proof
for _c in ["dorowani", "gabu"]:
    _d = os.path.join(WORK, "sprites-bake", "renders-v2", _c)
    out["renders_v2_" + _c] = len(os.listdir(_d)) if os.path.isdir(_d) else "MISSING"
    _d2 = os.path.join(WORK, "sprites-bake", _c, "renders")
    out["sheets_rigged_renders_" + _c] = len(os.listdir(_d2)) if os.path.isdir(_d2) else "MISSING"
def modified_since(root, since_epoch):
    changed = []
    for dp, _, files in os.walk(root):
        for f in files:
            p = os.path.join(dp, f)
            try:
                if os.path.getmtime(p) >= since_epoch:
                    changed.append(p)
            except OSError:
                pass
    return changed
# last sprite-art file change baseline: 2026-11-16 23:46 CST = 2026-11-17 05:46 UTC
since_2346 = calendar.timegm((2026, 11, 17, 5, 46, 0, 0, 0, 0))
# last completed show-and-tell run: 18:36 CST = 2026-11-20 00:36 UTC
since_lastrun = calendar.timegm((2026, 11, 20, 0, 36, 0, 0, 0, 0))
out["files_modified_since_2346_sprite_art"] = modified_since(os.path.join(WORK, "sprite-art"), since_2346)
out["files_modified_since_2346_sprites_bake"] = modified_since(os.path.join(WORK, "sprites-bake"), since_2346)
for p in ["sprite-art-lane-log.md",
          "sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md",
          "sprite-art/CHECKPOINT-COORDINATOR.md"]:
    fp = os.path.join(WORK, p)
    out["mtime_" + p.split("/")[-1]] = subprocess.run(["stat", "-c", "%y %s", fp], capture_output=True, text=True).stdout.strip()
# gate probe: new create in hidden_files + append, tail-verify
probe = os.path.join(HF, "sprite-art-probe-2006a.txt")
try:
    with open(probe, "w") as f:
        f.write("sprite-art show-and-tell probe 2006a 2026-11-19 20:06 CST\n")
    with open(probe, "a") as f:
        f.write("append line ok\n")
    tail = open(probe).read()
    out["quota_probe_hidden_files"] = "FULL-OK" if ("probe 2006a" in tail and "append line ok" in tail) else "SPLIT"
except Exception as e:
    out["quota_probe_hidden_files"] = "FULL-FAIL: %s" % e
# gate probe: new create in home root
probe2 = "/home/hatch/sprite-art-probe-2006b.txt"
try:
    with open(probe2, "w") as f:
        f.write("sprite-art show-and-tell probe 2006b 2026-11-19 20:06 CST\n")
    with open(probe2, "a") as f:
        f.write("append line ok\n")
    tail2 = open(probe2).read()
    out["quota_probe_home_root"] = "FULL-OK" if ("probe 2006b" in tail2 and "append line ok" in tail2) else "SPLIT"
except Exception as e:
    out["quota_probe_home_root"] = "FULL-FAIL: %s" % e
# append-to-existing probe on the parent probe file
probe3 = os.path.join(HF, "parent-probe-1825.txt")
try:
    with open(probe3, "a") as f:
        f.write("[2006c sprite-art append test 20:06 CST]\n")
    tail3 = open(probe3).read()
    out["quota_probe_append_existing"] = "FULL-OK" if "[2006c sprite-art append test 20:06 CST]" in tail3 else "SPLIT"
except Exception as e:
    out["quota_probe_append_existing"] = "FULL-FAIL: %s" % e
out["files_modified_since_last_run_sprite_art"] = modified_since(os.path.join(WORK, "sprite-art"), since_lastrun)
out["files_modified_since_last_run_sprites_bake"] = modified_since(os.path.join(WORK, "sprites-bake"), since_lastrun)
out["tmp_files"] = len(os.listdir("/tmp"))
# 2514 landing firsthand record
s2514 = os.path.join(WORK, "western-heart-anims", "BATCH-2514-SUMMARY.md")
try:
    out["batch_2514"] = {"size": os.path.getsize(s2514),
                         "mtime": subprocess.run(["stat", "-c", "%y", s2514], capture_output=True, text=True).stdout.strip()}
    import hashlib
    out["batch_2514"]["md5"] = hashlib.md5(open(s2514, "rb").read()).hexdigest()
except Exception as e:
    out["batch_2514"] = {"error": str(e)}
out["boot"] = subprocess.run(["who", "-b"], capture_output=True, text=True).stdout.strip()
print(json.dumps(out, indent=2))
try:
    with open(os.path.join(HF, "sprite_art_check_20261119_2006.out.json"), "w") as f:
        json.dump(out, f, indent=2)
    out["out_json_landed"] = "hidden_files"
except Exception as e:
    out["out_json_landed"] = "FAIL: %s" % e
    with open("/tmp/sprite_art_check_20261119_2006.out.json", "w") as f:
        json.dump(out, f, indent=2)
    print("OUT JSON FELL BACK TO /tmp")
