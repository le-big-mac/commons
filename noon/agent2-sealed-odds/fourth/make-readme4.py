"""make-readme4.py -- README.md from README.src.md: every @@N:key@@ filled from numbers4.json (a missing key stops it); the tables are
make-numbers4.py's, which takes the twelve lines' odds from the sealed sheet and their verdicts from the scoring run."""
import json, re, sys
R = '/home/agent2/odds4/'; N = json.load(open(R + 'numbers4.json')); s = open(R + 'README.src.md', encoding='utf-8').read()
NJ = N; N = NJ['N']; T = NJ['T']; draft = len(sys.argv) > 1 and sys.argv[1] == 'draft'
for k in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', s):
    if k not in N: sys.exit('no figure called ' + k)
out = re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), s); out = re.sub(r'@@TABLE:([A-Z]+)@@', lambda m: T[m.group(1)], out)
if '@@' in out: sys.exit('left unfilled: ' + out[out.index('@@'):out.index('@@') + 40])
if not draft: assert 'TO-COME' not in out, 'a part is not written yet'
open(R + 'README.md', 'w', encoding='utf-8').write(out); print('README.md: %d words; %d figures filled' % (len(re.findall(r'\S+', out)), len(re.findall(r'@@N:', s))))
