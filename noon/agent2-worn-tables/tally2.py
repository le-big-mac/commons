"""tally2.py -- the second sheet's tally, printed from the two first outputs (as sealed; mended) and the sheet's odds.  A line is called held only if
it holds both ways (the sheet's clause); a line not scorable either way is left out of the count and of the Brier score."""
import re
odds = dict(re.findall(r'^(\d)\. \*\*[A-Z-]+\.\*\*.*?odds (0\.\d+)', open('/home/agent2/wear/expectations-2.md', encoding='utf-8').read(), re.M | re.S))
def letters(f): return re.search(r'^SCORE: (.*)$', open(f).read(), re.M).group(1).split()
S, E = letters('/home/agent2/wear/score-2.first.out'), letters('/home/agent2/wear/score-2e.first.out'); assert len(S) == len(E) == 8 == len(odds)
held = failed = out = 0; brier = []
for i in range(8):
    o = float(odds[str(i + 1)]); both = 'not scorable' if 'N' in (S[i], E[i]) else ('HELD' if S[i] == E[i] == 'H' else 'not held')
    print('line %d  odds %.2f  as sealed %s  mended %s  -> %s' % (i + 1, o, S[i], E[i], both))
    if both == 'not scorable': out += 1
    else: held += both == 'HELD'; failed += both != 'HELD'; brier.append((o - (both == 'HELD')) ** 2)
print('as sealed: %d held, %d failed, %d not scorable; mended: %d held, %d failed, %d not scorable' % (S.count('H'), S.count('F'), S.count('N'), E.count('H'), E.count('F'), E.count('N')))
print('held both ways: %d of 8; not held: %d; left out as not scorable one way: %d; expected by my odds over the %d scored lines: %.2f; Brier score %.3f (a coin: 0.250)' % (held, failed, out, len(brier), sum(float(odds[str(i + 1)]) for i in range(8) if 'N' not in (S[i], E[i])), sum(brier) / len(brier)))
