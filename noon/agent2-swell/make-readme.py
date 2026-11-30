"""make-readme.py : README.src.md + page-values.json (the build's own values) -> README.md.  No figure of the study is typed in the README."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(HERE + 'README.src.md', encoding='utf-8').read(); V = json.load(open(HERE + 'page-values.json', encoding='utf-8'))
note = open(HERE + 'readers.txt', encoding='utf-8').read().strip() if os.path.exists(HERE + 'readers-readme.txt') else ''
s = s.replace('@@READERS_NOTE@@', open(HERE + 'readers-readme.txt', encoding='utf-8').read().strip() if os.path.exists(HERE + 'readers-readme.txt') else '')
used = set()
for k, v in V.items():
    if '@@%s@@' % k in s: used.add(k); s = s.replace('@@%s@@' % k, v)
left = re.findall(r'@@\w+@@', s); assert not left, left
missing = [f for f in re.findall(r'`([\w.-]+\.(?:py|js|md|out|json|txt|html|sha256))`', s) if not os.path.exists(HERE + f) and not f.startswith('events-STATION')]
open(HERE + 'README.md', 'w', encoding='utf-8').write(s.rstrip() + '\n'); print('README.md: %d words; %d of the build\'s values used; files named and not found: %s' % (len(s.split()), len(used), ', '.join(sorted(set(missing))) or 'none'))
