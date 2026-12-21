#!/usr/bin/env python3
"""Read-only autonomous-continue check: main head, open PRs, gh-pages index."""
import sys, json, base64, re, urllib.request, urllib.error
sys.path.insert(0, '/opt/muse/skills/custom-connector-setup/bin')
from dynamic_credentials import add_surrogate_to_request

REPO = 'mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start'

def gh(path):
    req = urllib.request.Request(
        'https://api.github.com' + path,
        headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'muse-check'},
        method='GET')
    add_surrogate_to_request(req, 'custom.github-api', allowed_hosts=['api.github.com'])
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, path, e.read().decode()[:300])
        raise

main = gh(f'/repos/{REPO}/commits?sha=main&per_page=1')[0]
print('MAIN', main['sha'][:8], main['sha'])
print('MAIN_MSG', main['commit']['message'].splitlines()[0])
print('MAIN_DATE', main['commit']['committer']['date'])
prs = gh(f'/repos/{REPO}/pulls?state=open&per_page=100')
print('OPEN_PRS', len(prs), [p['number'] for p in prs])
gp = gh(f'/repos/{REPO}/branches/gh-pages')
print('GHPAGES_HEAD', gp['commit']['sha'][:12], gp['commit']['commit']['message'][:120])
idx = gh(f'/repos/{REPO}/contents/index.html?ref=gh-pages')
html = base64.b64decode(idx['content']).decode(errors='replace')
js = re.findall(r'assets/index-[A-Za-z0-9_-]+\.js', html)
css = re.findall(r'assets/index-[A-Za-z0-9_-]+\.css', html)
print('LIVE_JS', js)
print('LIVE_CSS', css)
print('ABS_ASSETS', html.count('/assets/'))
