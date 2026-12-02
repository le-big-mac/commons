# Referee j20a: the rooms that the J20 text calls its own: do their stems stand in the seven final texts or in
# the six reports (first and second looks) of T20's three referees?  Whole numbers only (no digit before or after).
import re
EV = '/home/agent3/lean/lift-check/even/'
files = {r: EV + 'round20/%s/result.final.md' % r for r in ['t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064']}
for k in ['t20a', 't20b', 't20c']:
    files['rep-' + k] = EV + 'round20/report-referee-%s.md' % k
    files['rep-' + k + '-2'] = EV + 'round20/report-referee-%s-2.md' % k
txt = {k: re.sub(r'\s+', ' ', open(p, encoding='utf-8').read()) for k, p in files.items()}
for stem in ['1645', '7645', '32256', '9250', '618', '365', '121', '443', '7144', '16128', '2226', '144 would', 'at most 144', '4882', '9520', '5376']:
    hits = {}
    for k, t in txt.items():
        ms = [m.start() for m in re.finditer(r'(?<![\d.,])' + re.escape(stem) + r'(?![\d])', t)]
        if ms:
            hits[k] = [t[max(0, a - 70):a + len(stem) + 50] for a in ms[:2]]
    print('%-12s in: %s' % (stem, ', '.join('%s(%d)' % (k, len(v)) for k, v in hits.items()) or 'none of the 13 files'))
    for k, v in hits.items():
        if k.startswith('rep') or stem in ('618', '365', '121', '9250', '32256'):
            for c in v[:2]:
                print('      %s: ...%s...' % (k, c))
