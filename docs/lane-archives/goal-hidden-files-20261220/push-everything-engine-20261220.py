#!/usr/bin/env python3
"""Push-everything engine: archive lane files to repo via PR-only additions.
Usage: engine.py <scope> <batch_index> <batch_size_files> [--dry]
Scopes defined below. State (done shas) tracked in manifest + state json."""
import base64, importlib.util, json, os, sys, time

HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
spec = importlib.util.spec_from_file_location("gh", f"{HF}/push-everything-gh-20261220.py")
gh = importlib.util.module_from_spec(spec); spec.loader.exec_module(gh)

SCOPES = {
    "human-characters": ("/home/hatch/workspace/mochiichao-work/human-characters",
                         "docs/lane-archives/human-characters-20261220", gh.REPO),
    "animation-wiring": ("/home/hatch/workspace/mochiichao-work/western-heart-anims",
                         "docs/lane-archives/animation-wiring-20261220", gh.REPO),
    "goal-files": ("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/files",
                   "docs/lane-archives/goal-files-20261220", gh.REPO),
    "goal-hidden-files": ("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files",
                          "docs/lane-archives/goal-hidden-files-20261220", gh.REPO),
    "home-files": ("/home/hatch",
                   "docs/lane-archives/human-characters-20261220/home-files", gh.REPO),
    "luigi-mirror": ("/home/hatch/workspace/mochiichao-work/human-characters",
                     "docs/lane-archives/human-characters-20261220", gh.MIRROR),
}
MANIFEST = f"{HF}/push-everything-human-lane-20261220-manifest.md"
STATE = f"{HF}/push-everything-state-20261220.json"

def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {"done": {}, "batches": []}  # done: scope -> list of rel pushed+verified

def save_state(st):
    json.dump(st, open(STATE, "w"))

def manifest(line):
    with open(MANIFEST, "a") as f:
        f.write(line + "\n")
    print(line, flush=True)

def missing_files(scope):
    inv = json.load(open(f"{HF}/push-everything-inventory-20261220.json"))
    main = json.load(open(f"{HF}/push-everything-main-tree-20261220.json"))
    main_shas = {e["sha"] for e in main["entries"]}
    st = load_state()
    done = set(st["done"].get(scope, []))
    if scope == "home-files":
        import hashlib
        out = []
        for fn in ["AGENTS.md", "SOUL.md", "MEMORY.md"]:
            p = f"/home/hatch/{fn}"; size = os.path.getsize(p)
            h = hashlib.sha1(); h.update(b"blob %d\0" % size); h.update(open(p, "rb").read())
            if fn not in done:
                out.append({"rel": fn, "size": size, "sha": h.hexdigest()})
        return out
    if scope == "luigi-mirror":
        files = [f for f in inv["human-characters"]["files"] if "luigi" in f["rel"].lower()]
        return [f for f in files if f["rel"] not in done]
    files = inv[scope]["files"]
    if scope == "human-characters":
        files = [f for f in files if "luigi" not in f["rel"].lower()]
    files = [f for f in files if f["sha"] not in main_shas and f["rel"] not in done]
    if scope == "goal-hidden-files":
        # logs/manifests first, probes last; skip our own push-everything working files
        files = [f for f in files if not f["rel"].startswith("push-everything-")]
        def key(f):
            r = f["rel"].lower()
            probe = 1 if "probe" in r else 0
            return (probe, f["rel"])
        files.sort(key=key)
    return files

def is_text_inline(path, size):
    if size > 2_000_000:
        return None
    data = open(path, "rb").read()
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None

def push_batch(scope, batch_no, files):
    root, archive, repo = SCOPES[scope]
    remaining, reset = gh.rate_remaining()
    print(f"rate remaining {remaining} reset {reset}", flush=True)
    if remaining < 400:
        manifest(f"- STOP rate-limit guard: remaining {remaining} before {scope} batch {batch_no}")
        return False
    head, main_tree = gh.main_head(repo=repo)
    print(f"main head {head}", flush=True)
    # Build entries; blobs for binary/large
    entries = []
    for f in files:
        abspath = os.path.join(root, f["rel"])
        target = f"{archive}/{f['rel']}"
        text = is_text_inline(abspath, f["size"])
        if text is not None:
            entries.append({"path": target, "mode": "100644", "type": "blob", "content": text,
                            "_rel": f["rel"], "_sha": f["sha"], "_size": f["size"]})
        else:
            b64 = base64.b64encode(open(abspath, "rb").read()).decode()
            _, blob, _ = gh.api("POST", "/git/blobs",
                                {"content": b64, "encoding": "base64"}, repo=repo, timeout=300)
            assert blob["sha"] == f["sha"], f"blob sha mismatch {f['rel']}"
            entries.append({"path": target, "mode": "100644", "type": "blob", "sha": blob["sha"],
                            "_rel": f["rel"], "_sha": f["sha"], "_size": f["size"]})
    # Chain trees, payload-capped
    base = main_tree
    chunk, chunk_bytes = [], 0
    def flush(chunk, base):
        payload = [{k: v for k, v in e.items() if not k.startswith("_")} for e in chunk]
        for attempt in range(4):
            try:
                _, t, _ = gh.api("POST", "/git/trees", {"base_tree": base, "tree": payload},
                                 repo=repo, timeout=300)
                return t["sha"]
            except gh.ApiError as e:
                if e.code in (422, 502, 503) and attempt < 3:
                    print(f"tree flush retry {attempt+1} after {e.code}", flush=True)
                    time.sleep(10 * (attempt + 1))
                    continue
                raise
    for e in entries:
        sz = len(e.get("content", "")) + 200
        if chunk and (chunk_bytes + sz > 4_000_000 or len(chunk) >= 200):
            base = flush(chunk, base); chunk, chunk_bytes = [], 0
        chunk.append(e); chunk_bytes += sz
    if chunk:
        base = flush(chunk, base)
    total_bytes = sum(f["size"] for f in files)
    msg = (f"Lane archive 2026-12-20: {scope} batch {batch_no} "
           f"({len(files)} files, {total_bytes} bytes, additions only)\n\n"
           f"Mars order 2026-12-20 17:37 CST: push existing lane work, nothing held on disc. "
           f"Push-existing-only, project remains paused. Source: {root} -> {archive}/")
    _, commit, _ = gh.api("POST", "/git/commits",
                          {"message": msg, "tree": base, "parents": [head]}, repo=repo)
    branch = f"lane-archive/{scope}-20261220-{batch_no:02d}"
    try:
        gh.api("POST", "/git/refs", {"ref": f"refs/heads/{branch}", "sha": commit["sha"]}, repo=repo)
    except gh.ApiError as e:
        if e.code == 422:  # branch exists from a prior attempt; check if same commit
            _, ref, _ = gh.api("GET", f"/git/ref/heads/{branch}", repo=repo)
            if ref["object"]["sha"] != commit["sha"]:
                branch = branch + f"-{int(time.time()) % 100000}"
                gh.api("POST", "/git/refs", {"ref": f"refs/heads/{branch}", "sha": commit["sha"]}, repo=repo)
        else:
            raise
    _, pr, _ = gh.api("POST", "/pulls",
                      {"title": f"Lane archive 2026-12-20: {scope} batch {batch_no} ({len(files)} files)",
                       "head": branch, "base": "main", "body": msg}, repo=repo)
    prn = pr["number"]
    print(f"PR #{prn} branch {branch}", flush=True)
    # Poll mergeable
    for _ in range(30):
        _, pr, _ = gh.api("GET", f"/pulls/{prn}", repo=repo)
        if pr.get("mergeable") is not None:
            break
        time.sleep(5)
    print(f"mergeable={pr.get('mergeable')} state={pr.get('mergeable_state')} "
          f"additions={pr.get('additions')} deletions={pr.get('deletions')} changed={pr.get('changed_files')}", flush=True)
    if pr.get("deletions") not in (0, None):
        manifest(f"- HALT {scope} batch {batch_no}: PR #{prn} shows deletions={pr.get('deletions')}, NOT merged")
        return False
    if not pr.get("mergeable"):
        manifest(f"- HALT {scope} batch {batch_no}: PR #{prn} not mergeable ({pr.get('mergeable_state')}), NOT merged")
        return False
    merged = None
    for attempt in range(6):
        try:
            _, merged, _ = gh.api("PUT", f"/pulls/{prn}/merge",
                                  {"merge_method": "merge",
                                   "commit_title": f"Merge lane archive {scope} batch {batch_no} (PR #{prn})"},
                                  repo=repo, timeout=300)
            break
        except gh.ApiError as e:
            if e.code == 405 and attempt < 5:
                print(f"merge retry {attempt+1} after 405 base-modified", flush=True)
                time.sleep(15)
                _, pr, _ = gh.api("GET", f"/pulls/{prn}", repo=repo)
                if pr.get("merged"):
                    merged = {"sha": pr["merge_commit_sha"]}
                    break
                continue
            raise
    merge_sha = merged["sha"]
    print(f"merged {merge_sha}", flush=True)
    # Verify: walk archive subtree on new main, compare batch target shas
    verified = verify_on_main(repo, archive, {e["path"]: e["_sha"] for e in entries})
    st = load_state()
    st["done"].setdefault(scope, []).extend(f["rel"] for f in files)
    st["batches"].append({"scope": scope, "batch": batch_no, "files": len(files),
                          "bytes": total_bytes, "pr": prn, "merge_sha": merge_sha,
                          "verified": verified, "repo": repo, "ts": int(time.time())})
    save_state(st)
    manifest(f"- {scope} batch {batch_no}: {len(files)} files, {total_bytes} bytes, "
             f"PR #{prn} merged {merge_sha[:12]}, verified on main {verified}/{len(files)}")
    return True

def verify_on_main(repo, archive, expected):
    """Walk archive dir tree on main; return count of expected path->sha matches."""
    head, tree = gh.main_head(repo=repo)
    # resolve archive subtree sha by walking path components
    cur = tree
    for part in archive.split("/"):
        _, t, _ = gh.api("GET", f"/git/trees/{cur}", repo=repo)
        nxt = [e for e in t["tree"] if e["path"] == part and e["type"] == "tree"]
        if not nxt:
            return 0
        cur = nxt[0]["sha"]
    _, t, _ = gh.api("GET", f"/git/trees/{cur}?recursive=1", repo=repo, timeout=300)
    found = {f"{archive}/{e['path']}": e["sha"] for e in t["tree"] if e["type"] == "blob"}
    return sum(1 for p, s in expected.items() if found.get(p) == s)

def main():
    scope = sys.argv[1]; batch_no = int(sys.argv[2]); batch_size = int(sys.argv[3])
    max_bytes = int(sys.argv[4]) if len(sys.argv) > 4 else 60_000_000
    files = missing_files(scope)
    print(f"{scope}: {len(files)} files still missing", flush=True)
    batch, total = [], 0
    for f in files:
        if batch and (len(batch) >= batch_size or total + f["size"] > max_bytes):
            break
        batch.append(f); total += f["size"]
    if not batch:
        print("nothing to push"); return
    print(f"batch {batch_no}: {len(batch)} files, {total} bytes", flush=True)
    ok = push_batch(scope, batch_no, batch)
    print("OK" if ok else "FAILED/HALTED", flush=True)

if __name__ == "__main__":
    main()
