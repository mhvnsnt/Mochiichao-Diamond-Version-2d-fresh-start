"""Apply eye-check review to retarget-manifest.json.
Usage: python3 apply_review.py <review.json>
review.json: { "<rig>-<action>-<clip_id>": {"verdict": "PASS"|"FAIL", "note": "..."} }
Keys match render_list png_base suffixes. Sets row rigs[rig].eye_check and
adds review_note. Prints counts; FAILs stay retargeted=False in the summary.
"""
import json, sys, os
BASE = '/home/hatch/workspace/mochiichao-work/western-heart-anims/'
man_path = os.path.join(BASE, 'retarget-manifest.json')
man = json.load(open(man_path))
review = json.load(open(sys.argv[1]))
rl = json.load(open(os.path.join(BASE, 'retargeted/render_list.json')))
# map png_base -> (clip_id, rig)
by_key = {}
for e in rl:
    key = f"{e['rig']}-{e['action']}-{e['clip_id']}"
    by_key[key] = e
n_pass = n_fail = n_missing = 0
for row in man['retarget']['rows']:
    for rig, entry in row['rigs'].items():
        key = f"{rig}-{row['action']}-{row['id']}"
        # RM variants share the base render except their own -rm entries
        if key in review:
            v = review[key]
            entry['eye_check'] = v['verdict']
            entry['review_note'] = v.get('note', '')
            if v['verdict'] == 'PASS': n_pass += 1
            else: n_fail += 1
        else:
            n_missing += 1
man['retarget']['review_counts'] = {'pass': n_pass, 'fail': n_fail, 'unreviewed': n_missing}
json.dump(man, open(man_path, 'w'), indent=1)
print(f"review applied: PASS={n_pass} FAIL={n_fail} unreviewed={n_missing}")
