import json, hashlib, os, sys
base="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pushmain-20261027/main_tree.json"
tree=json.load(open(base))
mp={e["path"]: e["sha"] for e in tree["tree"] if e["type"]=="blob"}
def blobsha(path):
    data=open(path,"rb").read()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def check(label, root, relpaths):
    print(f"== {label} root={root}")
    n_match=n_diff=n_absent=0
    for rel in relpaths:
        p=os.path.join(root,rel)
        if not os.path.exists(p): print(f"  MISSING-LOCAL {rel}"); continue
        lh=blobsha(p)
        mh=mp.get(rel)
        if mh is None: print(f"  NOT-ON-MAIN {rel} local={lh[:8]}"); n_absent+=1
        elif mh==lh: print(f"  MATCH {rel}"); n_match+=1
        else: print(f"  DIFFERS {rel} local={lh[:8]} main={mh[:8]}"); n_diff+=1
    print(f"  -> match={n_match} differs={n_diff} not-on-main={n_absent}")
# fresh-start untracked docs (from git status list, truncated at 40 - use full list via file)
import subprocess
out=subprocess.run(["git","-C","/home/hatch/workspace/mochiichao-work/fresh-start","status","--porcelain"],capture_output=True,text=True).stdout
docs=[]; mods=[]
for line in out.splitlines():
    st=line[:2]; path=line[3:].strip()
    if path.startswith("docs/") and st.strip()=="??": docs.append(path)
    elif st.strip() in ("M","MM","AM"): mods.append(path)
print("fresh-start untracked docs:", len(docs), "modified:", len(mods))
check("fresh-start docs","/home/hatch/workspace/mochiichao-work/fresh-start",docs)
check("fresh-start modified (first 40)","/home/hatch/workspace/mochiichao-work/fresh-start",mods[:40])
