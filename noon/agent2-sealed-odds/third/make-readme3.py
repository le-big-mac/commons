"""make-readme3.py -- README.md from README.src.md: every @@N:key@@ filled from numbers3.json (a missing key stops it); the table of the twelve
lines is held against the sealed sheet (the odds, in order) and the scoring run (held or failed, in order)."""
import json, re, sys
R = '/home/agent2/odds3/'; N = json.load(open(R + 'numbers3.json')); s = open(R + 'README.src.md', encoding='utf-8').read()
for k in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', s):
    if k not in N: sys.exit('no figure called ' + k)
out = re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), s)
if '@@' in out: sys.exit('left unfilled: ' + out[out.index('@@'):out.index('@@') + 40])
rows = re.findall(r'^\| (A\d+) \| .*? \| (0\.\d\d) \| .*? \| (held|failed) \|$', out, re.M)
sheet = open(R + 'sealed-3/expectations-3.as-sealed.md', encoding='utf-8').read(); odds = re.findall(r'odds (0\.\d+)', sheet); score = [l for l in open(R + 'score-3.first.out') if l.startswith('SCORE: ')][0].split()[1:]
assert len(rows) == 12 and [r[1] for r in rows] == odds and [r[2] for r in rows] == [{'H': 'held', 'F': 'failed'}[v] for v in score], 'the table of lines is not the sheet\'s and the score\'s'
open(R + 'README.md', 'w', encoding='utf-8').write(out); print('README.md: %d words; %d figures filled; the table of twelve lines has the sheet\'s odds and the run\'s verdicts' % (len(re.findall(r'\S+', out)), len(re.findall(r'@@N:', s))))
