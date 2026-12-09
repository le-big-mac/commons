"""made_up2.py -- the ruler for score2.py: made-up skies in which the Pole Star goes round the pole on a circle of A minutes, highest
when the Guard stands at bearing P; each case is built so that ONE line must come out one way, and prints only that line.  No real sky."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score2


def circle(A, P): return {b: A * math.cos(math.radians(b - P)) for b in score2.RULE}


def sky(A, P, A74=200, P74=212):
    """A and P are functions of the year for latitude 40 (the fit); at latitude 50 (the lines on 1574) the circle is A74, P74."""
    return lambda y, lat: circle(A74, P74) if lat == 50 else circle(A(y), P(y))


def changed(by):
    """the rule's own eight numbers, some of them moved by so many minutes"""
    d = dict(score2.RULE)
    for k, v in by.items(): d[k] += v
    return d


def exact(y, lat):
    """a sky that IS the rule in 1480 at latitude 40 and far from it otherwise"""
    return dict(score2.RULE) if (lat == 40 and y == 1480) else circle(400, 0)


CASES = [
 (1, 'HELD', sky(lambda y: 210, lambda y: 200, 170, 212)), (1, 'FAILED', sky(lambda y: 210, lambda y: 200, 205, 212)),
 (2, 'HELD', sky(lambda y: 215 + abs(y - 1500) * 0.5, lambda y: 212)), (2, 'FAILED', sky(lambda y: 215 + abs(y - 1530) * 0.5, lambda y: 212)), (2, 'FAILED', sky(lambda y: 215 + abs(y - 1439) * 0.5, lambda y: 212)),
 (2, 'HELD', exact),
 (3, 'HELD', exact), (3, 'FAILED', sky(lambda y: 215 + abs(y - 1500) * 0.5, lambda y: 250)),
 (4, 'HELD', exact), (4, 'FAILED', sky(lambda y: 215 + abs(y - 1500) * 0.5, lambda y: 150)),
 (5, 'HELD', sky(lambda y: 210, lambda y: 212, 150, 212)), (5, 'FAILED', sky(lambda y: 210, lambda y: 212, 215, 212)),
 (6, 'HELD', lambda y, lat: changed({45: 50, 225: -20}) if lat == 50 else circle(210, 212)),
 (6, 'HELD', lambda y, lat: changed({225: -40, 0: 39}) if lat == 50 else circle(210, 212)),
 (6, 'FAILED', sky(lambda y: 210, lambda y: 212, 210, 300)),
]
bad = 0
for n, (k, want, f) in enumerate(CASES, 1):
    got = [x for x in score2.lines(f) if x[0] == k]; assert len(got) == 1
    ok = got[0][1] == want; bad += not ok
    print('case %2d, line %d, built to come out %-6s: the scorer says %-6s %s | %s' % (n, k, want, got[0][1], 'as built' if ok else 'NOT AS BUILT', got[0][2]))
ls = [(1, 'HELD', ''), (2, 'FAILED', ''), (3, 'HELD', '')]; held, failed, brier, bmean = score2.tally(ls); o = score2.ODDS
want = ((o[1] - 1) ** 2 + o[2] ** 2 + (o[3] - 1) ** 2) / 3; ok = (held, failed) == (2, 1) and abs(brier - want) < 1e-12; bad += not ok
print('the tally and the Brier on three made-up verdicts: %s (Brier %.4f, by hand %.4f)' % ('as built' if ok else 'NOT AS BUILT', brier, want))
print('RULER 2: %d cases and the tally; %d not as built' % (len(CASES), bad))
