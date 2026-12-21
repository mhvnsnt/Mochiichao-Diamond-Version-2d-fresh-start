import json
tree=json.load(open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pushmain-20261027/main_tree.json"))
for e in tree["tree"]:
    p=e["path"]
    if p.startswith("src/assets/sprites/dorowani") or p.startswith("src/assets/sprites/gabu") or "title-art" in p:
        print(p, e["sha"][:8])
