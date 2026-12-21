import sys, numpy as np
sys.path.insert(0, '.')
from analyze_bvh import parse_bvh, fk
for path in ["staging/assets/free-pull-1/cmu-mocap/fighting/144_20.bvh",
              "staging/assets/free-pull-1/cmu-mocap/fighting/144_13.bvh"]:
    nodes, data, ftime = parse_bvh(path)
    keys=["Hips","Head","LeftShoulder","LeftArm","LeftForeArm","LeftHand","RightShoulder","RightArm","RightForeArm","RightHand","LeftFoot","RightFoot"]
    P={k:[] for k in keys}
    for fi in range(len(data)):
        p=fk(nodes,data,fi)
        for k in keys: P[k].append(p[k])
    P={k:np.array(v) for k,v in P.items()}
    print(f"== {path} frames={len(data)} dt={ftime}")
    for side in ("Left","Right"):
        sh,el,ha=P[side+"Shoulder"],P[side+"ForeArm"],P[side+"Hand"]
        # arm chain: Shoulder->Arm? use shoulder->hand vs shoulder->elbow+elbow->hand approx via Arm joint not in keys; use direct dist / max
        d=np.linalg.norm(ha-sh,axis=1)
        reach=np.linalg.norm(ha[:,[0,2]]-P["Hips"][:,[0,2]],axis=1)
        score=d+reach*0.3
        order=np.argsort(score)[::-1]; shown=[]
        print(f" -- {side} arm top peaks (frame, shoulder-hand, reach, handH-headH):")
        for fi in order:
            if all(abs(int(fi)-s)>80 for s in shown):
                shown.append(int(fi))
                print(f"    frame {fi} dist={d[fi]:.1f} reach={reach[fi]:.1f} hand-head={ha[fi][1]-P['Head'][fi][1]:.1f}")
            if len(shown)>=6: break
