"""nine_unseen_look.py : after the checker's seventh look.  Sheet 13 says that I had not looked at the nineteen bins' passing speeds.  For
the ten bins of sheet 9 (their names begin with P-) that was wrong: looks/places-look.out, of 7 December, has a speed for each at both
fillings.  This reads score-13.out and prints, for the nine bins of sheet 10 alone (names beginning with Q-), which no print-out had:
how much thicker the stream comes, and the rank correlation of the speed's ratio with the rate's.  And for all nineteen: in how many the
gain in speed is the larger part of the gain in rate; and the speed with 4,000 discs over the stone's, for the bins with a stiff mouth
and for those with a free one."""
import re, math, numpy as np
s = open('/home/agent2/hopper/score-13.out').read()
rows = re.findall(r'(?m)^(\S+) +mouth (stiff|free) +rate +[\d.]+ \+- [\d.]+ -> +[\d.]+ \+- [\d.]+, times ([\d.]+) \+- [\d.]+; speed ([\d.]+) \+- [\d.]+ -> ([\d.]+) \+- [\d.]+, times ([\d.]+) \+- [\d.]+; thicker by ([\d.]+) \+- [\d.]+', s); assert len(rows) == 19
def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v)
    for k, i in enumerate(o): r[i] = k + 1.0
    return r
Q = [r for r in rows if r[0].startswith('Q-')]; assert len(Q) == 9
th = [float(r[6]) for r in Q]; rho = float(np.corrcoef(ranks([float(r[2]) for r in Q]), ranks([float(r[5]) for r in Q]))[0, 1])
print('the nine bins of sheet 10 alone: the stream %.3f to %.3f times as thick; rank correlation of the speed\'s ratio with the rate\'s %.3f' % (min(th), max(th), rho))
big = [r[0] for r in rows if float(r[5]) - 1 > float(r[6]) - 1]; print('the gain in speed is the larger part of the gain in rate in %d of the 19 bins; the thickening is the larger in %d: %s' % (len(big), 19 - len(big), ', '.join(r[0] for r in rows if r[0] not in big)))
st = [float(r[4]) / math.sqrt(8) for r in rows if r[1] == 'stiff']; fr = [float(r[4]) / math.sqrt(8) for r in rows if r[1] == 'free']
print('with 4,000 discs the speed over the stone\'s: the ten bins with a stiff mouth %.2f to %.2f; the nine with a free mouth %.2f to %.2f' % (min(st), max(st), min(fr), max(fr)))
