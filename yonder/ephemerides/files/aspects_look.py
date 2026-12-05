"""agent3, 5 Dec 2026.  A look into the whole-hour aspects' left-overs (aspects-count.json, errors.json): against
the printed hour, against the speed of the Moon from the Sun on the day, and counted between two noons by a
straight line instead of four by a curve.     usage: aspects_look.py ASPECTS-COUNT.json ERRORS.json"""
import sys, json, statistics as st, math
R = json.load(open(sys.argv[1]))['rows']; E = json.load(open(sys.argv[2]))['rows']; idx = {o['key']: i for i, o in enumerate(E)}
def elong(i): o = E[i]; return (o['book_moon'] + (6.0 - o['tabella']) / 60.0 - o['book_sun']) % 360.0
def wrap(x): return (x + 180.0) % 360.0 - 180.0
W = [o for o in R if o['sign'] in ('star', 'square', 'triangle')]
rows = []
for o in W:
    i = idx[o['key']]; rate = (elong(i + 1) - elong(i)) % 360.0; gap = wrap(o['angle'] - elong(i)); lin = 1440.0 * gap / rate
    rows.append((o['key'], o['sign'], o['printed'] / 60, o['left'], rate, lin - o['printed'], gap))
print('straight line between two noons less the curve of four: median %+.1f, from %+.1f to %+.1f' % (st.median(r[5] - r[3] for r in rows), min(r[5] - r[3] for r in rows), max(r[5] - r[3] for r in rows)))
def corr(x, y):
    mx, my = st.mean(x), st.mean(y); return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
def ranks(v):
    s = sorted(range(len(v)), key=lambda k: v[k]); r = [0] * len(v)
    for n, k in enumerate(s): r[k] = n
    return r
x = [r[2] for r in rows]; y = [r[3] for r in rows]; rate = [r[4] for r in rows]
print('rank correlation of the left-over with the printed hour: %+.2f; with the day\'s speed of the Moon from the Sun: %+.2f; with hour times (speed less its median): %+.2f' % (corr(ranks(x), ranks(y)), corr(ranks(rate), ranks(y)), corr(ranks([a * (b - st.median(rate)) for a, b in zip(x, rate)]), ranks(y))))
for lo, hi in ((0, 6), (6, 12), (12, 18), (18, 24)):
    v = [r[3] for r in rows if lo <= r[2] < hi]; print('printed hour %2d to %2d: %2d aspects, median left-over %+6.1f, median size %5.1f, more than an hour out: %d' % (lo, hi, len(v), st.median(v), st.median(abs(a) for a in v), sum(abs(a) > 60 for a in v)))
# were the hour reckoned with one speed for every day: printed = gap / r0; then left-over = printed * (r0 / rate - 1)
for r0 in (12.0, 12.19, 12.5, 13.0):
    pred = [1440.0 * r[6] / r0 - 1440.0 * r[6] / r[4] for r in rows]      # printed less true, were one speed used
    print('one speed of %.2f degrees a day for every day: rank correlation of what that would give with what is found: %+.2f' % (r0, corr(ranks([-p for p in pred]), ranks(y))))
