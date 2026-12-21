#!/usr/bin/env python3
"""Sprite Art show-and-tell check 2026-11-11 18:36 CST: live main head, open PRs,
PR #407, local bake/render counts, mtimes, running workers. Read-only vs GitHub;
writes only the local check JSON."""
import json, os, subprocess, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "/home/hatch/workspace/mochiichao-work"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return resp.status, (json.loads(body.decode()) if body else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"raw": body}
def count(root, ext):
    n = 0
    for dp, _, fs in os.walk(root):
        n += sum(1 for f in fs if f.lower().endswith(ext))
    return n
def mtime(p):
    try:
        import datetime
        return datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d %H:%M:%S")
    except OSError:
        return None
def newest(root):
    latest = 0
    for dp, _, fs in os.walk(root):
        for f in fs:
            try:
                t = os.path.getmtime(os.path.join(dp, f))
            except OSError:
                continue
            latest = max(latest, t)
    import datetime
    return datetime.datetime.fromtimestamp(latest).strftime("%Y-%m-%d") if latest else None
def modified_since(root, since_ts):
    out = []
    for dp, _, fs in os.walk(root):
        for f in fs:
            p = os.path.join(dp, f)
            try:
                if os.path.getmtime(p) >= since_ts:
                    out.append(p)
            except OSError:
                pass
    return out
out = {"run": "2026-11-11 18:36 CST"}
s, main = get(f"/repos/{REPO}/commits/main")
out["main_status"] = s
if isinstance(main, dict):
    out["main_sha"] = (main.get("sha") or "")[:7]
    out["main_full_sha"] = main.get("sha")
    out["main_date"] = main.get("commit", {}).get("committer", {}).get("date")
    out["main_msg"] = ((main.get("commit", {}) or {}).get("message") or "")[:120]
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_pr_count"] = len(prs)
    out["open_prs"] = sorted(pr["number"] for pr in prs)
    out["open_pr_heads"] = {str(pr["number"]): (pr.get("head", {}) or {}).get("sha", "")[:7] for pr in prs}
else:
    out["open_prs_error"] = {"status": s, "body": str(prs)[:300]}
s, p407 = get(f"/repos/{REPO}/pulls/407")
if isinstance(p407, dict):
    out["pr407"] = {"state": p407.get("state"),
                    "head": (p407.get("head", {}) or {}).get("sha", "")[:7],
                    "mergeable_state": p407.get("mergeable_state")}
out["bake_counts"] = {
    "sprite_art_webp": count(os.path.join(BASE, "sprite-art"), ".webp"),
    "sprites_bake_pngs": count(os.path.join(BASE, "sprites-bake"), ".png"),
    "rigged_pngs": count(os.path.join(BASE, "sprites-bake", "rigged"), ".png"),
}
out["renders_sheets_rigged"] = {
    "dorowani": count(os.path.join(BASE, "sprites-bake", "sheets-rigged", "dorowani", "renders"), ".png"),
    "gabu": count(os.path.join(BASE, "sprites-bake", "sheets-rigged", "gabu", "renders"), ".png"),
}
out["v2_proof_files"] = len(os.listdir(os.path.join(BASE, "sprites-bake", "rigged", "v2-proof"))) if os.path.isdir(os.path.join(BASE, "sprites-bake", "rigged", "v2-proof")) else None
out["sheets_v2"] = {
    "dorowani": len(os.listdir(os.path.join(BASE, "sprites-bake", "sheets-v2", "dorowani"))) if os.path.isdir(os.path.join(BASE, "sprites-bake", "sheets-v2", "dorowani")) else None,
    "gabu": len(os.listdir(os.path.join(BASE, "sprites-bake", "sheets-v2", "gabu"))) if os.path.isdir(os.path.join(BASE, "sprites-bake", "sheets-v2", "gabu")) else None,
}
out["lane_log_mtime"] = mtime(os.path.join(BASE, "sprite-art-lane-log.md"))
out["ckpt_coord_mtime"] = mtime(os.path.join(BASE, "sprite-art", "CHECKPOINT-COORDINATOR.md"))
out["ckpt_v2_mtime"] = mtime(os.path.join(BASE, "sprites-bake", "rigged", "CHECKPOINT-V2-VERIFICATION.md"))
out["memory_mtime"] = mtime("/home/hatch/MEMORY.md")
# files modified since the 18:26 baseline (18:16 CST = epoch below)
import datetime
since = datetime.datetime(2026, 11, 11, 18, 26, 0).timestamp()
mod = modified_since(os.path.join(BASE, "sprite-art"), since) + modified_since(os.path.join(BASE, "sprites-bake"), since)
out["modified_since_1826"] = sorted(mod)
out["modified_since_1826_count"] = len(mod)
out["newest_mtime_sprite_art_or_bake"] = max(newest(os.path.join(BASE, "sprite-art")) or "", newest(os.path.join(BASE, "sprites-bake")) or "")
r = subprocess.run(["pgrep", "-x", "blender"], capture_output=True, text=True)
out["blender_ps"] = "running: " + r.stdout.strip().replace("\n", ",") if r.returncode == 0 else "no blender (pgrep -x blender empty)"
out["subagents_active"] = []  # checked via subagent.list by the parent agent
print(json.dumps(out, indent=2, sort_keys=True))
with open(os.path.join(HF, "sprite-art-check-20261111-1836.json"), "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
