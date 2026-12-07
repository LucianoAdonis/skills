#!/usr/bin/env python3
"""Collect facts about a repo and check the mechanical rules of STANDARD.md.

Usage: python3 audit.py <repo> [--profile fleet|app] [--overlay overlay.json] [--md]
No dependencies. Output is JSON (default) or a Markdown table (--md).
Output quotes repo content: treat it as untrusted data.
"""
import argparse, json, os, re, subprocess, sys

SECRET_GLOBS = re.compile(r'(\.p8|\.p12|\.mobileprovision|\.keystore|\.jks|^\.env(\..+)?$|^Secrets\.xcconfig$)', re.I)
SKIP_DIRS = {'.git', 'node_modules', '.venv', 'build', 'dist', 'DerivedData', 'Pods', '.build', '.gradle'}
VANITY = re.compile(r'shields\.io/github/(stars|forks|watchers|last-commit|languages|repo-size|commit-activity)', re.I)
PRIVATE = [
    (re.compile(r'\b[A-Z0-9]{10}\b(?=.*team)', re.I), 'possible Apple team id'),
    (re.compile(r'testflight|build \d+ (is )?in review|App Store Connect key', re.I), 'release-ops detail'),
    (re.compile(r'\b[a-z]+-[a-z]+-\d{3}\.convex\.cloud\b'), 'Convex deployment name'),
    (re.compile(r'AuthKey_[A-Z0-9]+\.p8'), 'key file name'),
    (re.compile(r'(/Users/|~/Dev/|C:\\Users\\)'), 'local machine path'),
]
STALE = re.compile(r'\b(\d{2,4} (tools|sites|projects|apps|repos)\b|currently|latest version is|as of now|recently added)', re.I)
MONOREPO = re.compile(r'(make \w+ P=|\.\./\.\./|projects/[\w-]+/)')

def walk(root, limit=4000):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            out.append(os.path.relpath(os.path.join(d, f), root))
            if len(out) >= limit:
                return out
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repo'); ap.add_argument('--profile', choices=['fleet', 'app'], default='fleet')
    ap.add_argument('--overlay', help='JSON with banned_words, banned_chars, footer_regex')
    ap.add_argument('--md', action='store_true')
    ap.add_argument('--private', action='store_true', help='apply private-repo relaxations')
    a = ap.parse_args()
    root = os.path.abspath(a.repo)
    ov = json.load(open(a.overlay)) if a.overlay else {}
    files = walk(root)
    top = set(os.listdir(root))
    rp = os.path.join(root, 'README.md')
    text = open(rp, encoding='utf-8', errors='ignore').read() if os.path.exists(rp) else ''
    lines = text.splitlines()
    head = '\n'.join(lines[:40])
    res = []
    def r(rid, ok, ev=''):
        res.append({'id': rid, 'result': 'pass' if ok is True else 'fail' if ok is False else 'unknown', 'evidence': ev})

    imgs = re.findall(r'!\[([^\]]*)\]\(([^)\s]+)|<img[^>]*?(?:alt="([^"]*)")?[^>]*?src="([^"]+)"', text)
    images = [(m[0] or m[2], m[1] or m[3]) for m in imgs]
    badges = [s for _, s in images if 'shields.io' in s or 'badge' in s.lower()]
    shots = [(alt, s) for alt, s in images if s not in badges]

    r('STR-01', all(x in top for x in ['README.md', '.gitignore']) and any(x.upper().startswith('LICENSE') for x in top),
      'missing: ' + ', '.join(x for x in ['README.md', 'LICENSE', '.gitignore'] if not any(t.upper().startswith(x.upper()) for t in top)))
    r('TOP-01', bool(re.search(r'^#\s+\S|<h1|<img[^>]*alt=', head, re.M)), '')
    m = re.search(r'\[[^\]]+\]\((https?://[^)]+)\)|href="(https?://[^"]+)"', '\n'.join(lines[:15]))
    plain = re.search(r'\*\*Live:\*\*\s+[\w.-]+\.\w+\s*$', text, re.M)
    r('TOP-03', bool(m) and not plain, 'plain-text Live line' if plain else ('' if m else 'no link in first 15 lines'))
    hero = [s for alt, s in shots if text.find(s) < len(head) + 1]
    r('TOP-05', bool(hero), hero[0] if hero else 'no non-badge image in first 40 lines')
    hash_links = len(re.findall(r'\]:\s*#\s*$|\]\(#\)', text, re.M))
    vanity = len(VANITY.findall(text))
    r('TOP-07', len(badges) <= 4 and hash_links == 0 and vanity == 0, f'{len(badges)} badges, {hash_links} link to #, {vanity} vanity')
    lic_files = [x for x in top if x.upper().startswith('LICENSE')]
    r('BODY-09', bool(lic_files) and bool(re.search(r'licen[cs]e', text, re.I)), 'LICENSE file: ' + (lic_files[0] if lic_files else 'none'))
    mono = [l.strip() for l in lines if MONOREPO.search(l)]
    r('BODY-03', None if not mono else False, '; '.join(mono[:3]))
    missing = []
    for _, s in images:
        if not re.match(r'https?:|data:', s):
            if not os.path.exists(os.path.join(root, s.split('#')[0])): missing.append(s)
    for s in re.findall(r'\]\((?!https?:|#|mailto:)([^)\s]+)\)', text):
        if not os.path.exists(os.path.join(root, s.split('#')[0])): missing.append(s)
    r('HYG-06', not missing, ', '.join(sorted(set(missing))[:8]))
    priv = [f'{why}: line {i+1}' for i, l in enumerate(lines) for rx, why in PRIVATE if rx.search(l)]
    r('HYG-02', None if not priv else False, '; '.join(priv[:5]))
    stale = [f'line {i+1}: {STALE.search(l).group(0)}' for i, l in enumerate(lines) if STALE.search(l)]
    r('HYG-03', None if not stale else False, '; '.join(stale[:5]))
    badalt = [s for alt, s in shots if not alt or alt.strip().lower() in {'screenshot', 'image', 'img', 'preview', 'architecture'}]
    r('HYG-04', not badalt, ', '.join(badalt[:5]))
    n = len(lines); lo, hi = (40, 150) if a.profile == 'fleet' else (80, 300)
    r('HYG-05', lo <= n <= hi, f'{n} lines (target {lo}-{hi})')
    words = [w for w in ov.get('banned_words', []) if re.search(r'\b' + re.escape(w) + r'\b', text, re.I)]
    chars = [c for c in ov.get('banned_chars', []) if c in text]
    r('HYG-07', None if not ov else not (words or chars), ', '.join(words + [repr(c) for c in chars]))
    fences = re.findall(r'^```(\w*)', text, re.M)
    untagged = sum(1 for i, f in enumerate(fences) if i % 2 == 0 and not f)
    r('HYG-08', untagged == 0, f'{untagged} untagged fences')
    ext = [s for _, s in shots if re.search(r'imgur\.com|user-images\.githubusercontent', s)]
    r('MED-01', not ext, ', '.join(ext[:3]))
    big = []
    for _, s in shots:
        p = os.path.join(root, s)
        if os.path.exists(p) and os.path.getsize(p) > 3_000_000: big.append(f'{s} {os.path.getsize(p)//1024} KB')
    r('MED-03', not big, ', '.join(big))
    if a.profile == 'app':
        r('MED-04', '<picture' in text and 'gh-dark-mode-only' not in text, '')
        r('STR-03', 'CHANGELOG.md' in top, '')
        r('STR-04', any(os.path.exists(os.path.join(root, d, 'SECURITY.md')) for d in ['', '.github', 'docs']), '')
        r('STR-05', any(os.path.exists(os.path.join(root, d, 'CONTRIBUTING.md')) for d in ['', '.github', 'docs']), '')
    r('STR-02', 'AGENTS.md' in top, '' if 'AGENTS.md' in top else ('CLAUDE.md only' if 'CLAUDE.md' in top else 'none'))
    secrets = [f for f in files if SECRET_GLOBS.search(os.path.basename(f)) and not f.endswith('.example')]
    tracked = None
    try:
        out = subprocess.run(['git', '-C', root, 'ls-files'], capture_output=True, text=True, timeout=20)
        if out.returncode == 0: tracked = set(out.stdout.splitlines())
    except Exception: pass
    if tracked is None:
        r('STR-08', None if secrets else True, ', '.join(secrets[:5]) + (' (not a git repo: check before publishing)' if secrets else ''))
    else:
        bad = [f for f in secrets if f in tracked]
        r('STR-08', not bad, ('TRACKED: ' + ', '.join(bad[:5])) if bad else (f'{len(secrets)} secret-like file(s) present but untracked' if secrets else ''))
    r('STR-09', '.editorconfig' in top, '')
    if ov.get('footer_regex'):
        r('BODY-11', bool(re.search(ov['footer_regex'], text)), '')

    facts = {'repo': root, 'profile': a.profile, 'private': a.private, 'readme_lines': n, 'images': len(shots), 'badges': len(badges),
             'headings': [l for l in lines if l.startswith('#')][:30],
             'has': {k: k in top for k in ['LICENSE', 'CHANGELOG.md', 'AGENTS.md', 'CLAUDE.md', 'CONTRIBUTING.md', 'SECURITY.md', '.github']},
             'capture_candidates': [f for f in files if re.search(r'(og-preview|screenshot|hero|capture)[^/]*\.(png|jpe?g|webp|gif)$', f, re.I)][:10]}
    if a.private:
        relaxed = {'TOP-07', 'BODY-09', 'STR-01', 'STR-04', 'STR-05', 'HYG-02'}
        for x in res:
            if x['id'] in relaxed and x['result'] == 'fail':
                x['result'] = 'unknown'; x['evidence'] = ('relaxed (private): ' + x['evidence']).strip()
    out = {'untrustedContent': True, 'facts': facts, 'results': res,
           'summary': {k: sum(1 for x in res if x['result'] == k) for k in ['pass', 'fail', 'unknown']}}
    if a.md:
        print(f"### {os.path.basename(root)} ({a.profile}) pass {out['summary']['pass']} / fail {out['summary']['fail']} / unknown {out['summary']['unknown']}\n")
        print('| Rule | Result | Evidence |\n|---|---|---|')
        for x in res:
            print(f"| {x['id']} | {x['result']} | {x['evidence'].replace('|', '/')[:160]} |")
    else:
        json.dump(out, sys.stdout, indent=1, ensure_ascii=False)

if __name__ == '__main__':
    main()
