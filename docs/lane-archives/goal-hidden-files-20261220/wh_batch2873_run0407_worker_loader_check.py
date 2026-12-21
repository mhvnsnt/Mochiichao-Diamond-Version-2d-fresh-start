#!/usr/bin/env python3
"""Loader check for batch 2873 WALK, replicating wiring-loader.ts logic
(playClip rank sort + listActions + pendingReason) in Python."""
import json

LANE = "/home/hatch/workspace/mochiichao-work/western-heart-anims"
m = json.load(open(f"{LANE}/wiring-manifest.json"))
clips = m["clips"]
print(f"total_clips={len(clips)}")
print(f"action_vocabulary_len={len(m.get('action_vocabulary', []))}")

RANK = {"verified-direct-preview": 0, "verified-joint-render": 1,
        "partial-direct-preview": 2, "family-verified": 3,
        "not-visually-verified": 4, "verified-fk-stick-render": 5}

def play_clip(character, action):
    matches = [c for c in clips if character in c["characters"] and c["action"] == action]
    if not matches:
        return None
    matches.sort(key=lambda c: RANK.get(c["verification"], 6))
    return matches[0]

def list_actions(character):
    return sorted({c["action"] for c in clips if character in c["characters"]})

for slot in ("human-player", "human-npc"):
    acts = list_actions(slot)
    resolved = sum(1 for a in acts if play_clip(slot, a) is not None)
    print(f"{slot}: actions={len(acts)} resolved={resolved}/{len(acts)}")
    w = play_clip(slot, "walk")
    print(f"{slot} walk_first_resolved: id={w['id']} clip_name={w['clip_name']} frames={w.get('frames')} verification={w['verification']} preview={w.get('preview')}")

strict = [(i, c) for i, c in enumerate(clips) if c["action"] == "walk"]
print(f"strict_walk_count={len(strict)}")
for i, c in strict:
    print(f"  strict index={i} id={c['id']} clip_name={c['clip_name']} frames={c.get('frames')} verification={c['verification']} preview={c.get('preview')} staged={c['staged_path']}")

family = [(i, c) for i, c in enumerate(clips)
          if "walk" in c["action"].lower() or "walk" in c["id"].lower() or "walk" in c["clip_name"].lower()]
print(f"walk_family_count={len(family)}")
for i, c in family:
    print(f"  family index={i} id={c['id']} action={c['action']} clip_name={c['clip_name']} frames={c.get('frames')}")

pending = m["pending_not_wired"]
print(f"pending_not_wired_count={len(pending)}")
for p in pending:
    print(f"  pending action={p['action']!r} reason_first120={p['reason'][:120]!r}")

retarget_pending = sum(1 for c in clips if c["retarget_status"] == "pending")
print(f"retarget_pending_count={retarget_pending}/{len(clips)}")

# loader source sanity: confirm rank order string present
src = open(f"{LANE}/wiring-loader.ts").read()
for token in ("verified-direct-preview", "verified-joint-render", "partial-direct-preview",
              "family-verified", "not-visually-verified", "verified-fk-stick-render"):
    print(f"loader_contains_{token}={token in src}")
