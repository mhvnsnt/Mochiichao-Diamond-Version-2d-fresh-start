#!/usr/bin/env python3
"""Download main tarball at a pinned SHA and extract it for a clean test run.

No git clone (no git credential for the private repo); the tarball comes
through the same custom.github-api credential the Contents-API scripts use.
"""
import io, os, sys, tarfile, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
SHA = "cdce0625b77e4e0c1c472f0a26b1a19ccc174f60"
DEST = "/home/hatch/workspace/mochiichao-work/battle-math-pwr-clone"

url = f"https://api.github.com/repos/{REPO}/tarball/{SHA}"
req = urllib.request.Request(url)
req.add_header("Accept", "application/vnd.github+json")
req.add_header("X-GitHub-Api-Version", "2022-11-28")
req.add_header("User-Agent", "Muse-GitHub-Api")
add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
try:
    with urllib.request.build_opener().open(req, timeout=300) as resp:
        data = resp.read()
except urllib.error.HTTPError as e:
    print("tarball fetch failed:", e.code, e.read().decode(errors="replace")[:500])
    sys.exit(1)
print("tarball bytes:", len(data))
os.makedirs(DEST, exist_ok=True)
tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
top = tf.getnames()[0].split("/")[0]
print("top dir:", top)
for m in tf.getmembers():
    parts = m.name.split("/", 1)
    if len(parts) < 2:
        continue
    m.name = parts[1]
    tf.extract(m, DEST)
print("extracted to", DEST)
print("head marker:", open(os.path.join(DEST, "package.json")).read()[:60].replace("\n", " "))
