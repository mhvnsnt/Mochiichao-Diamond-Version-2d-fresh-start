#!/usr/bin/env python3
"""Push PRESS ANY KEY removal (IntroSequence, TitleStartScreen, notice doc)
to branch feature/title-press-any-key-remove from live main, open PR."""
import sys, os, json, base64, urllib.request, urllib.error
sys.path.insert(0, '/opt/muse/skills/custom-connector-setup/bin')
from dynamic_credentials import add_surrogate_to_request

REPO = 'mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start'
WORK = os.path.expanduser('~/workspace/presskey-work')
BRANCH = 'feature/title-press-any-key-remove'
FILES = [
    'src/components/IntroSequence.tsx',
    'src/components/game/TitleStartScreen.tsx',
    'docs/title-press-prompt-removed.md',
]

def gh(path, data=None, method='GET'):
    req = urllib.request.Request(
        'https://api.github.com' + path,
        data=json.dumps(data).encode() if data is not None else None,
        headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'muse-pr-push',
                 'Content-Type': 'application/json'}, method=method)
    add_surrogate_to_request(req, 'custom.github-api', allowed_hosts=['api.github.com'])
    with urllib.request.urlopen(req) as r:
        return json.load(r)

def main():
    main_sha = gh(f'/repos/{REPO}/commits/main')['sha']
    print('live main:', main_sha, flush=True)
    try:
        gh(f'/repos/{REPO}/git/refs', data={'ref': f'refs/heads/{BRANCH}', 'sha': main_sha}, method='POST')
        print('branch created from live main', flush=True)
    except urllib.error.HTTPError as e:
        print('branch create:', e.code, e.read().decode()[:200], flush=True)
        raise
    for rel in FILES:
        with open(os.path.join(WORK, rel), 'rb') as f:
            content = base64.b64encode(f.read()).decode()
        payload = {'message': f'Remove PRESS ANY KEY text from main title screens (Mars 2026-10-27) — {rel}',
                   'content': content, 'branch': BRANCH}
        try:
            cur = gh(f'/repos/{REPO}/contents/{rel}?ref={BRANCH}')
            payload['sha'] = cur['sha']
            print(rel, 'exists on branch, updating', flush=True)
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            print(rel, 'new file', flush=True)
        res = gh(f'/repos/{REPO}/contents/{rel}', data=payload, method='PUT')
        print('  ok', res['commit']['sha'][:12], flush=True)
    pr = gh(f'/repos/{REPO}/pulls', data={
        'title': 'Remove PRESS ANY KEY text from main title screens (Mars 2026-10-27)',
        'head': BRANCH, 'base': 'main',
        'body': ('Mars 2026-10-27: title screens already say PRESS START, so the blinking middle '
                 'PRESS ANY KEY prompt is a duplicate and is removed from ALL main title screens.\n\n'
                 'Removed (text only): locked default title main prompt + tiny bottom hint, '
                 'preset overlay prompt, preset fallback overlay prompt (IntroSequence + TitleStartScreen). '
                 'Each spot carries an in-code comment with date + reason.\n\n'
                 'Kept: key/click advance behavior (with chirp + fade), PRESS START on preset videos, '
                 'TitleScene startPrompt block (off on presets; only creature-card wrappers opt in), '
                 'creator tools, boot skip text, logo/subtitle/studio/menu/geometry.\n\n'
                 'Notice for all lanes/agents: docs/title-press-prompt-removed.md — do not re-add '
                 'PRESS ANY KEY text to a main title screen unless Mars himself says to restore it.\n\n'
                 'Consequence: locked default has no video, so it shows no visible press cue after '
                 'this removal (press still advances). Build gate passed locally (vite build, '
                 '1m48s); note: the local build first failed on a stale node_modules missing idb '
                 '(declared in package.json) — installing idb restored it, unrelated to this change.\n\n'
                 'Files: 2 modified, 1 added, 0 files deleted.')}, method='POST')
    print('PR:', pr['html_url'], 'number:', pr['number'], flush=True)
    pr2 = gh(f"/repos/{REPO}/pulls/{pr['number']}")
    print('mergeable:', pr2.get('mergeable'), 'state:', pr2['state'], flush=True)

if __name__ == '__main__':
    main()
