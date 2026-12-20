#!/usr/bin/env python3
"""Push Title Backgrounds lane disc archive to public repo in clean batches.
Usage: push_title_lane_archive.py batch1|batch2|batch3|dry [batchN]
Additions only. 0 files deleted. Never merges. PR handed to parent.
Batch1: builders, research, lane scripts, lane docs, repro evidence (text+small PNGs).
Batch2: staging art PNGs/GIFs (backgrounds v1+v2, action shots, action anims, cutouts staging).
Batch3: staging videos v1-v6 + fullres staging (skips any file whose blob SHA
        already ships in src/assets/title/videos/ or videos-fullres/)."""
import base64, hashlib, json, os, sys, urllib.request, urllib.error
from urllib.parse import quote
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
W = "/home/hatch/workspace"
TB = W + "/mochiichao-work/ui-art/title-backgrounds"
UI = W + "/mochiichao-work/ui-art"
MW = W + "/mochiichao-work"
A = "docs/title-lane-archive"

def manifest(batch):
    m = []  # (src, dest)
    def add(src, dest):
        if os.path.isfile(src):
            m.append((src, dest))
    def adddir(srcdir, destdir, top_only=False):
        if not os.path.isdir(srcdir):
            return
        if top_only:
            for f in sorted(os.listdir(srcdir)):
                p = os.path.join(srcdir, f)
                if os.path.isfile(p):
                    m.append((p, destdir + "/" + f))
        else:
            for root, dirs, files in os.walk(srcdir):
                dirs[:] = [d for d in dirs if d not in ("__pycache__",)]
                for f in sorted(files):
                    p = os.path.join(root, f)
                    rel = os.path.relpath(p, srcdir)
                    m.append((p, destdir + "/" + rel))
    if batch == "batch1":
        for f in ["build_action_anims.py", "build_title_videos.py",
                  "paint_title_backgrounds.py", "paint_title_new_cards.py",
                  "mochi-leaf-32.png"]:
            add(f"{TB}/{f}", f"{A}/builders/{f}")
        add(f"{TB}/preset-research/cross-generation-title-research.md",
            f"{A}/research/cross-generation-title-research.md")
        for f in ["manifest-v2.json", "pull-in-inventory.md", "push_pullin_pr.py"]:
            add(f"{TB}/pullin-staging/{f}", f"{A}/research/pullin-staging/{f}")
        for f in sorted(os.listdir(MW)):
            if (f.startswith("push_title_") or f.startswith("publish_")) and f.endswith(".py"):
                add(f"{MW}/{f}", f"{A}/scripts/{f}")
        adddir(f"{MW}/title-press-settings-wiring", f"{A}/scripts/title-press-settings-wiring", top_only=True)
        adddir(f"{MW}/yogiferno-title-scene", f"{A}/scripts/yogiferno-title-scene", top_only=True)
        adddir(f"{MW}/batch1-title-anim", f"{A}/scripts/batch1-title-anim", top_only=True)
        adddir(f"{MW}/title-biref-20261026", f"{A}/scripts/title-biref-20261026", top_only=True)
        adddir(f"{MW}/title-creatures-9", f"{A}/scripts/title-creatures-9", top_only=True)
        for f in ["title-screen-spec.md", "title-screen-pull-100pct.md",
                  "title-intro-tracing-master.md",
                  "intro-title-scene-art-research-100pct.md",
                  "boot-title-pressstart-pull-local.md",
                  "hookup-title-pressstart-settings-v1.md",
                  "intro-stale-closure-fix-20261027-report.md",
                  "title-screen-animated-demo.gif",
                  "yogiferno-title-walking-fire-20261025.png"]:
            add(f"{UI}/{f}", f"{A}/docs-lane/{f}")
        for d in ["phone-repro", "snow-repro", "presskey-repro"]:
            adddir(f"{W}/{d}", f"{A}/repro/{d}", top_only=True)
    elif batch == "batch2":
        for f in sorted(os.listdir(TB)):
            if f.startswith("title-bg-") and f.endswith(".png"):
                add(f"{TB}/{f}", f"{A}/staging/backgrounds/{f}")
        add(f"{TB}/title-layout-preview-v2.png", f"{A}/staging/backgrounds/title-layout-preview-v2.png")
        adddir(f"{TB}/action-shots", f"{A}/staging/action-shots")
        adddir(f"{TB}/action-anims", f"{A}/staging/action-anims")
        adddir(f"{MW}/title-creatures-9/cutouts", f"{A}/staging/cutouts")
        adddir(f"{MW}/title-creatures-9/staging", f"{A}/staging/title-creatures-9-staging")
        adddir(f"{MW}/title-creatures-9/work", f"{A}/scripts/title-creatures-9-work", top_only=True)
    elif batch == "batch3":
        for d in ["action-videos", "action-videos-v2", "action-videos-v3",
                  "action-videos-v4", "action-videos-v5", "action-videos-v6",
                  "action-videos-fullres"]:
            adddir(f"{TB}/{d}", f"{A}/staging/videos/{d}")
    return m

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code} {method} {path}: {body[:300]}", flush=True)
        raise

def blob_sha(raw):
    return hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()

def main():
    batch = sys.argv[1]
    m = manifest(batch)
    total = sum(os.path.getsize(s) for s, _ in m)
    print(f"{batch}: {len(m)} files, {total} bytes", flush=True)
    if batch == "dry" or sys.argv[1] == "dry":
        for s, d in m:
            print(f"  {os.path.getsize(s)} {s} -> {d}")
        return
    shipped = set()
    if batch == "batch3":
        for d in ["src/assets/title/videos", "src/assets/title/videos-fullres"]:
            enc = "/".join(quote(p) for p in d.split("/"))
            try:
                s, lst = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc}?ref=main")
                for item in lst:
                    if isinstance(item, dict) and item.get("sha"):
                        shipped.add(item["sha"])
                print(f"shipped {d}: {len(lst)} entries", flush=True)
            except Exception as e:
                print(f"warn: could not list {d}: {e}", flush=True)
    s, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
    main_sha = main["commit"]["sha"]
    print("main sha:", main_sha, flush=True)
    branch = f"feature/title-lane-archive-{batch}-20261027"
    try:
        s, ref = call("POST", f"/repos/{OWNER}/{REPO}/git/refs",
                      {"ref": f"refs/heads/{branch}", "sha": main_sha})
        print("branch created:", ref.get("ref"), flush=True)
    except Exception:
        print("branch may already exist, continuing", flush=True)
    uploaded, skipped, dup = 0, 0, 0
    for i, (src, dest) in enumerate(m, 1):
        with open(src, "rb") as f:
            raw = f.read()
        bsha = blob_sha(raw)
        if batch == "batch3" and bsha in shipped:
            print(f"{i}/{len(m)} DUPLICATE of shipped video, skipping: {src}", flush=True)
            dup += 1
            continue
        enc = "/".join(quote(p) for p in dest.split("/"))
        sha = None
        get_ok = False
        for attempt in range(3):
            try:
                s, existing = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc}?ref={branch}")
                if isinstance(existing, dict):
                    sha = existing.get("sha")
                else:
                    print(f"{i}/{len(m)} SKIP-WARNING (path is a directory on branch): {dest}", flush=True)
                    sha = "DIR"
                get_ok = True
                break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    sha = None
                    get_ok = True
                    break
                print(f"{i}/{len(m)} GET retry {attempt+1} for {dest}: HTTP {e.code}", flush=True)
            except Exception as e:
                print(f"{i}/{len(m)} GET retry {attempt+1} for {dest}: {e}", flush=True)
        if not get_ok:
            print(f"{i}/{len(m)} SKIP-WARNING (GET failed 3x, refusing blind PUT): {dest}", flush=True)
            continue
        if sha == "DIR":
            continue
        if sha == bsha:
            print(f"{i}/{len(m)} skipped (already uploaded): {dest}", flush=True)
            skipped += 1
            continue
        payload = {"message": f"Title lane archive {batch}: {dest} (additions only)\n\nDeletions: NONE",
                   "content": base64.b64encode(raw).decode(), "branch": branch}
        if sha:
            payload["sha"] = sha
        elif sha is None:
            # New file on branch: PUT without sha is correct. But if the file
            # actually exists and our GET wrongly 404'd, GitHub 422s; the
            # rerun then sees it and skips. Never fabricate a sha.
            pass
        try:
            s, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc}", payload)
        except urllib.error.HTTPError as e:
            if e.code == 422 and sha is None:
                # File appeared on branch between our GET and PUT: re-read sha, retry once.
                s2, existing2 = call("GET", f"/repos/{OWNER}/{REPO}/contents/{enc}?ref={branch}")
                if isinstance(existing2, dict) and existing2.get("sha") == bsha:
                    print(f"{i}/{len(m)} skipped (appeared on branch, identical): {dest}", flush=True)
                    skipped += 1
                    continue
                payload["sha"] = existing2.get("sha")
                s, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{enc}", payload)
            else:
                raise
        print(f"{i}/{len(m)} uploaded: {dest} -> {out.get('commit', {}).get('sha')}", flush=True)
        uploaded += 1
    print(f"done: uploaded={uploaded} skipped={skipped} duplicates={dup}", flush=True)
    try:
        s, pr = call("POST", f"/repos/{OWNER}/{REPO}/pulls", {
            "title": f"Title lane archive {batch}: disc originals preserved (additions only)",
            "head": branch, "base": "main",
            "body": ("Additions only: lane-original builders, research, scripts, docs, "
                     "repro evidence and/or staging art from the Title Backgrounds lane disc "
                     "work, preserved under docs/title-lane-archive/ so the disc copies can "
                     "later be cleaned once this PR is merged and verified.\n\n"
                     "No game code, no title wiring, no logo/font/menu changes, no shipped "
                     "asset paths touched. No Pokemon art, no Sonic art, no ROMs, no dumps.\n\n"
                     "Deletions: NONE (0 files deleted). Merge is left to the parent agent "
                     "after the guard check passes.")})
        print("PR created:", pr.get("number"), pr.get("html_url"), flush=True)
    except Exception:
        s, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&head={OWNER}:{branch}")
        print("existing open PRs:", [(p.get("number"), p.get("html_url")) for p in prs], flush=True)

if __name__ == "__main__":
    main()
