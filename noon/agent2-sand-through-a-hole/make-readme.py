"""make-readme.py [draft] : README.md from README.src.md, every @@N:KEY@@ and @@TABLE:NAME@@ filled in from numbers.json.  It stops at a key that is
not there.  Without "draft" it also stops if a marker of an unwritten part (<!--SHORT-MORE-->, <!--REST-->, TO-COME) is left."""
import json, re, sys
U = '/home/agent2/hopper/'; J = json.load(open(U + 'numbers.json', encoding='utf-8')); s = open(U + 'README.src.md', encoding='utf-8').read(); used = set()
def n(m): used.add(m.group(1)); return J['N'][m.group(1)]
s = re.sub(r'@@N:([A-Z0-9_]+)@@', n, s); s = re.sub(r'@@TABLE:([A-Z0-9_]+)@@', lambda m: J['T'][m.group(1)], s); assert '@@' not in s
if not (len(sys.argv) > 1 and sys.argv[1] == 'draft'): assert '<!--SHORT-MORE-->' not in s and '<!--REST-->' not in s and 'TO-COME' not in s, 'a part is not written yet'
open(U + 'README.md', 'w', encoding='utf-8').write(s); print('README.md: %d words, %d figures filled in' % (len(s.split()), len(used)))
