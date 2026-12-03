"""make-readme.py -- README.md from README.src.md: every @@N:key@@ filled from numbers.json (a missing key stops it); the table of the
sheet's lines made from the sealed sheet (words and odds) and the scoring run (verdict and figures); the tally pasted from the tally
program's output; the parts on the eye check and the referee from their own files once they exist (until then: TO COME)."""
import json, os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/'
def rd(n): return open(R + n, encoding='utf-8').read()
N = json.load(open(R + 'numbers.json')); s = rd('README.src.md')
N['seven_12_gain'] = N['seven_12_1816'] - N['seven_12_1792']; N['seven_11_loss'] = N['seven_11_1792'] - N['seven_11_1816']
for key, fn in (('EYE', 'part-eye.md'), ('REFEREE', 'part-referee.md'), ('CALENDAR', 'part-calendar.md')):
    s = s.replace('@@%s@@' % key, rd(fn).strip() if os.path.exists(R + fn) else '(TO COME: %s)' % key)
sheet = rd('sealed-1/expectations-1.as-sealed.md'); score = rd('score-1.out')
lines = re.findall(r'^\| (\d+) \| (.*?) \| (0\.\d+)(?: \((0\.\d+)\))? \|$', sheet, re.M); assert len(lines) == 13, len(lines)
found = {int(m.group(1)): (m.group(2), m.group(3)) for m in re.finditer(r'^\s*(\d+)\s+(HELD|FAILED|VOID)\s+(.*)$', score, re.M)}; assert len(found) == 13
t = ['| | what I said | my odds | found | |', '|---|---|---|---|---|']
for n, what, odds, first in lines:
    v, text = found[int(n)]; fig = re.sub(r'\s*\(said:.*\)\s*$', '', text); fig = re.sub(r'^(T2 against T|T|C)( by the second reader.s program)?: ', '', fig)
    what = re.sub(r' \(`second/compare2\.py`, written by a fresh instance that saw only 1780 and 1783\)', '', what)
    t.append('| %s | %s | %s | %s | %s |' % (n, what, odds, fig, v.lower()))
s = s.replace('@@TABLE1@@', '\n'.join(t))
s = s.replace('@@TALLY1@@', 'The tally, as the tally program prints it:\n\n```\n' + rd('score-1.tally.out').strip() + '\n```')
names = ['Candlemas', 'Lady Day', 'May Day', 'Midsummer', 'Lammas', 'Michaelmas', 'Martinmas']
s = s.replace('@@BYFEAST@@', 'One day later, of the pairs on each great old day: ' + ', '.join('%s %d of %d' % (nm, N['T_%s_plus1' % nm.lower().replace(' ', '')], N['T_%s_n' % nm.lower().replace(' ', '')]) for nm in names) + '.')
import csv
mv = list(csv.DictReader(open(R + 'moves.csv', encoding='utf-8'))); assert len(mv) == N['T_great_plus1'], len(mv); N['moves_places'] = len(set(r['place'] for r in mv))
s = s.replace('@@MOVES@@', '\n'.join(['| place | county | in the list of 1792 | in that of 1816 |', '|---|---|---|---|'] + ['| %s | %s | %s | %s |' % (r['place'], r['county'], r['in_1792'], r['in_1816']) for r in mv]))
def fill(m):
    k = m.group(1); assert k in N, 'no figure named ' + k; return '{:,}'.format(N[k]) if isinstance(N[k], int) else str(N[k])
s = re.sub(r'@@N:([A-Za-z0-9_]+)@@', fill, s); assert '@@' not in s, re.findall(r'@@[^@]*@@', s)[:3]
open(R + 'README.md', 'w', encoding='utf-8').write(s); print('README.md:', len(s.split()), 'words;', s.count('TO COME'), 'parts to come')
