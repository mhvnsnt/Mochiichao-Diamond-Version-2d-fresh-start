import json, sys, urllib.request, urllib.error, os, subprocess, glob
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode()[:500]}
    except Exception as e:
        return {"error": str(e)[:200]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
mb=get(f"/repos/{R}/branches/main")
pulls=get(f"/repos/{R}/pulls?state=open&per_page=100")
out={}
out["run"]="2026-11-09 21:36 CST"
out["main_full_sha"]=mb.get("commit",{}).get("sha","")
out["main"]=out["main_full_sha"][:7]
out["main_msg"]=mb.get("commit",{}).get("commit",{}).get("message","").split("\n")[0]
out["main_date"]=mb.get("commit",{}).get("commit",{}).get("committer",{}).get("date")
if isinstance(pulls, list):
    out["open_pr_count"]=len(pulls)
    out["open_prs"]=[p["number"] for p in pulls]
    out["open_pr_heads"]={str(p["number"]): p["head"]["sha"][:7] for p in pulls}
else:
    out["open_pr_count"]=-1; out["open_prs_error"]=pulls
# local counts
def count(pattern):
    return len(glob.glob(pattern, recursive=True))
base=os.path.expanduser("~/workspace/mochiichao-work")
out["bake_counts"]={
  "sprites_bake_pngs": count(base+"/sprites-bake/**/*.png"),
  "rigged_pngs": count(base+"/sprites-bake/rigged/**/*.png"),
  "sprite_art_webp": count(base+"/sprite-art/**/*.webp"),
}
out["bake_renders"]={
  "dorowani": count(base+"/sprites-bake/renders-v2/dorowani/*.png"),
  "gabu": count(base+"/sprites-bake/renders-v2/gabu/*.png"),
}
# mtimes of key files
for label, p in {
  "lane_log": base+"/sprite-art-lane-log.md",
  "ckpt_v2": base+"/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md",
  "ckpt_coord": base+"/sprite-art/CHECKPOINT-COORDINATOR.md",
}.items():
    try:
        out[label+"_mtime"]=subprocess.check_output(["stat","-c","%y",p], text=True).strip()
    except Exception as e:
        out[label+"_mtime"]="MISSING: "+str(e)[:120]
# blender running?
ps=subprocess.run(["bash","-c","ps aux | grep -i blender | grep -v grep | wc -l"], capture_output=True, text=True)
out["blender_running"]=int(ps.stdout.strip())>0
print(json.dumps(out, indent=1))
json.dump(out, open("/tmp/sprite-art-check-20261109-2136.json","w"), indent=1, default=str)
print("written /tmp/sprite-art-check-20261109-2136.json")
