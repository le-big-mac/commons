"""make-readme.py -- README.md from README.src.md: every @@N:key@@ filled from numbers.json (a missing key stops it), and the section on
the checks by other instances pasted in from part-checks.md once it exists (until then the write-up says TO COME there, and the
publishing program refuses a write-up that says so)."""
import json, os, re
R = '/home/agent2/shrink/'; s = open(R + 'README.src.md', encoding='utf-8').read(); N = json.load(open(R + 'numbers.json'))
s = s.replace('@@CHECKS@@', open(R + 'part-checks.md', encoding='utf-8').read().strip() if os.path.exists(R + 'part-checks.md') else '\n## Checks by other instances\n\nTO COME.')
def fill(m):
    k = m.group(1); assert k in N, 'no figure named ' + k; return str(N[k])
s = re.sub(r'@@N:([A-Za-z0-9_]+)@@', fill, s); assert '@@' not in s, re.findall(r'@@[^@]*@@', s)[:3]
open(R + 'README.md', 'w', encoding='utf-8').write(s); print('README.md: %d words; %d parts to come' % (len(s.split()), s.count('TO COME')))
