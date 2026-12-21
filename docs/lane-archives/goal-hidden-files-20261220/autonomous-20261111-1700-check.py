import json, subprocess, urllib.request, hashlib

def get(url):
    req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"muse-autonomous-check"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return None, str(e).encode()

out = []
# main head
s, b = get("https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
d = json.loads(b)
out.append(f"main head: {d.get('sha')} | {d['commit']['message'].splitlines()[0]} | {d['commit']['committer']['date']}")
# open PRs
s, b = get("https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
prs = json.loads(b)
out.append(f"open PRs: {len(prs)} -> " + ", ".join(f"#{p['number']}" for p in prs))
p407 = [p for p in prs if p['number']==407]
if p407:
    out.append(f"PR407 head: {p407[0]['head']['sha']} | mergeable_state: {p407[0].get('mergeable_state')}")
# gh-pages branch
s, b = get("https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
out.append(f"gh-pages branch API: HTTP {s}")
# pages site
try:
    with urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", timeout=30) as r:
        body = r.read(); out.append(f"Pages: HTTP {r.status} {len(body)}B md5 {hashlib.md5(body).hexdigest()}")
except urllib.error.HTTPError as e:
    body = e.read(); out.append(f"Pages: HTTP {e.code} {len(body)}B md5 {hashlib.md5(body).hexdigest()}")
except Exception as e:
    out.append(f"Pages: error {e}")
# netlify
try:
    with urllib.request.urlopen("https://mochiichao-fresh-start.netlify.app/", timeout=30) as r:
        body = r.read(); out.append(f"Netlify: HTTP {r.status} {len(body)}B")
except urllib.error.HTTPError as e:
    body = e.read(); out.append(f"Netlify: HTTP {e.code} {len(body)}B")
except Exception as e:
    out.append(f"Netlify: error {e}")

open("autonomous-20261111-1700-check.out","w").write("\n".join(out)+"\n")
print("\n".join(out))
