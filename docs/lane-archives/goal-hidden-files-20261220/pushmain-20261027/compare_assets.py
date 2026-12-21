import json, hashlib, os
tree=json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pushmain-20261027/main_tree.json"))
mp={e["path"]: e["sha"] for e in tree["tree"] if e["type"]=="blob"}
def blobsha(p):
    d=open(p,"rb").read(); return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\0"+d).hexdigest()
root="/home/hatch/workspace/mochiichao-work/fresh-start/src/assets"
match=diff=absent=0; diffs=[]; absents=[]
for dp,dn,fn in os.walk(root):
    for f in fn:
        p=os.path.join(dp,f); rel=os.path.relpath(p,"/home/hatch/workspace/mochiichao-work/fresh-start")
        mh=mp.get(rel)
        if mh is None: absent+=1; absents.append(rel)
        elif mh==blobsha(p): match+=1
        else: diff+=1; diffs.append(rel)
print(f"src/assets files: match={match} differs={diff} not-on-main={absent} total={match+diff+absent}")
print("DIFFERS:"); [print(" ",x) for x in diffs[:50]]
print("NOT-ON-MAIN:"); [print(" ",x) for x in absents[:100]]
