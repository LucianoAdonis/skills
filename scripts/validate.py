#!/usr/bin/env python3
"""Check every skills/<name>/SKILL.md against the Agent Skills spec basics."""
import os, re, sys
root = os.path.join(os.path.dirname(__file__), '..', 'skills')
errors = []
for name in sorted(os.listdir(root)):
    p = os.path.join(root, name, 'SKILL.md')
    if not os.path.isfile(p):
        errors.append(f'{name}: missing SKILL.md'); continue
    text = open(p, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        errors.append(f'{name}: no frontmatter'); continue
    fm = dict(re.findall(r'^(\w[\w-]*):\s*(.*)$', m.group(1), re.M))
    if fm.get('name') != name: errors.append(f'{name}: name "{fm.get("name")}" != folder')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64: errors.append(f'{name}: bad name')
    d = fm.get('description', '')
    if not d or len(d) > 1024 or '<' in d or '>' in d: errors.append(f'{name}: bad description')
    if text.count('\n') > 500: errors.append(f'{name}: SKILL.md over 500 lines')
    for link in re.findall(r'`((?:references|scripts|templates|assets)/[^`\s]+)`', text):
        if not os.path.exists(os.path.join(root, name, link)): errors.append(f'{name}: missing {link}')
print('\n'.join(errors) or 'ok')
sys.exit(1 if errors else 0)
