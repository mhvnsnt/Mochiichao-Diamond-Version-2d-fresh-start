import sys, json, os, urllib.request, urllib.parse, time
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def meta(repo, path):
    url = f"https://api.github.com/repos/{repo}/contents/" + urllib.parse.quote(path)
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json"); req.add_header("X-GitHub-Api-Version", "2022-11-28"); req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
        return json.loads(r.read().decode())
# Survey 1: western-heart free-pull-1 + oss/cyborgx
for repo, path in [("mhvnsnt/western-heart","assets/free-pull-1"),
                   ("mhvnsnt/western-heart","game/assets/anim/oss/cyborgx"),
                   ("mhvnsnt/western-heart","assets/free-pull-1/quaternius")]:
    try:
        m = meta(repo, path)
        print(f"SURVEY {repo}/{path}:")
        for e in m if isinstance(m, list) else [m]:
            print(f"  {e.get('type')} {e.get('name')} size={e.get('size')}")
    except Exception as e:
        print(f"SURVEY FAILED {path}: {e}")
# Survey 2 + pull: AshLane UAL2 + LICENSE
BASE = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/staging-ual2")
for path, destrel in [("public/motion/ual/UAL2_Standard.glb","public/motion/ual/UAL2_Standard.glb"),
                      ("public/motion/ual/LICENSE.txt","public/motion/ual/LICENSE.txt")]:
    try: m = meta("mhvnsnt/AshLane-prototype", path)
    except Exception as e: print(f"PULL META FAILED {path}: {e}"); continue
    size = m.get("size",0); print(f"UAL2 META {path} size={size} download_url={'yes' if m.get('download_url') else 'no'}")
    if size > 30*1024*1024: print("SKIPPED_OVERSIZE"); continue
    dest = os.path.join(BASE, destrel)
    if os.path.exists(dest) and os.path.getsize(dest)==size: print(f"OK present {dest} {size}"); continue
    req = urllib.request.Request(m["download_url"], headers={"User-Agent":"Muse-GitHub-Api"})
    with urllib.request.urlopen(req, timeout=300) as r: data=r.read()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest,"wb").write(data); print(f"OK downloaded {dest} {len(data)}")
