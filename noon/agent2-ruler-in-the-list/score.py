"""score.py MEASURE.json LISTS.json -- the sealed sheet's twenty lines, each by its letter.  Prints one line per expectation (HELD, FAILED,
or NOT FED where the file lacks what the line needs), the countries whose shore looks wrongly cut, and a last line beginning SCORE."""
import json, math, sys
M = json.load(open(sys.argv[1], encoding='utf-8')); Lst = json.load(open(sys.argv[2], encoding='utf-8'))['countries']
R = M['rulers']; C = M['countries']; lr = [math.log(r) for r in R]
ODDS = [0.65, 0.55, 0.60, 0.75, 0.70, 0.70, 0.65, 0.80, 0.70, 0.60, 0.92, 0.85, 0.90, 0.60, 0.60, 0.60, 0.70, 0.60, 0.80, 0.60]
S = sorted(c for c in C if c in Lst and (Lst[c].get('factbook') or 0) > 0 and (Lst[c].get('wri') or 0) > 0 and C[c]['raw'] > 0)
def med(v):
    v = sorted(v); n = len(v); return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])
def quart(v, q):                      # the value a share q of the way up the sorted list, by a straight line between neighbours
    v = sorted(v); x = q * (len(v) - 1); i = int(math.floor(x)); f = x - i; return v[i] if i + 1 >= len(v) else v[i] + f * (v[i + 1] - v[i])
def implied(L, F):
    if F > L[0]: return 'finer'
    if F < L[-1]: return 'coarser'
    for k in range(len(L) - 1):
        if L[k] >= F >= L[k + 1]:
            if L[k] == L[k + 1] or L[k + 1] <= 0: return R[k]
            t = (math.log(L[k]) - math.log(F)) / (math.log(L[k]) - math.log(L[k + 1])); return math.exp(lr[k] + t * (lr[k + 1] - lr[k]))
    return 'coarser'
def slope(L, lo, hi):
    pts = [(lr[k], math.log(L[k])) for k in range(len(R)) if lo - 1e-9 <= R[k] <= hi + 1e-9 and L[k] > 0]
    if len(pts) < 3: return None
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n; return sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
def disagree(a, b):                   # the share of pairs that two sets of figures put in different orders
    n = len(S); d = 0; tot = 0
    for i in range(n):
        for j in range(i + 1, n):
            tot += 1; d += 1 if (a[S[i]] - a[S[j]]) * (b[S[i]] - b[S[j]]) < 0 else 0
    return 100.0 * d / tot
k45 = min(range(len(R)), key=lambda k: abs(R[k] - 45.2548)); k256 = min(range(len(R)), key=lambda k: abs(R[k] - 256.0))
out = []; fb = {c: Lst[c]['factbook'] for c in S}; wri = {c: Lst[c]['wri'] for c in S}
def line(i, ok, what): out.append((i, ok, what))
print('the set: %d countries' % len(S))
odd = [(c, C[c]['raw'] / wri[c]) for c in S if not 1 / 3.0 <= C[c]['raw'] / wri[c] <= 3.0]
print('countries of the set whose raw is under a third or over three times WRI\'s figure: ' + ('; '.join('%s %.2f' % x for x in odd) if odd else 'none'))
if S:
    rw = [C[c]['raw'] / wri[c] for c in S]; line(1, 0.90 <= med(rw) <= 1.10, 'the middle of raw / WRI: %.3f' % med(rw))
    w10 = sum(1 for x in rw if 0.9 <= x <= 1.1); line(2, 2 * w10 >= len(S), 'raw within 10 per cent of WRI: %d of %d (%.1f in 100)' % (w10, len(S), 100.0 * w10 / len(S)))
    imp = {c: implied(C[c]['L'], fb[c]) for c in S}; fin = sum(1 for c in S if imp[c] == 'finer'); coa = sum(1 for c in S if imp[c] == 'coarser'); ins = [imp[c] for c in S if not isinstance(imp[c], str)]
    line(3, 10.0 <= 100.0 * fin / len(S) <= 35.0, 'the Factbook finer than the data: %d of %d (%.1f in 100); coarser than 512 km: %d; inside: %d' % (fin, len(S), 100.0 * fin / len(S), coa, len(ins)))
    if len(ins) >= 4:
        q1 = quart(ins, 0.25); q3 = quart(ins, 0.75); line(4, q3 > 5 * q1, 'the implied openings inside: a quarter of the way up %.2f km, three quarters %.2f km (%.1f times)' % (q1, q3, q3 / q1))
        line(5, 5.0 <= med(ins) <= 50.0, 'the middle implied opening: %.2f km' % med(ins))
    else: line(4, None, 'fewer than four implied openings inside'); line(5, None, 'fewer than four implied openings inside')
    say = lambda x: x if isinstance(x, str) else '%.1f km' % x
    for i, c, lo, hi in ((6, 'USA', 25.0, 110.0), (7, 'CHL', 150.0, None), (8, 'FIN', 50.0, None)):
        if c not in imp: line(i, None, c + ' is not in the set'); continue
        x = imp[c]; ok = (x == 'coarser' and hi is None) or (not isinstance(x, str) and x > lo and (hi is None or x < hi)); line(i, ok, '%s: the Factbook\'s %.0f km implies %s' % (c, fb[c], say(x)))
    l45 = {c: C[c]['L'][k45] for c in S}; d9 = disagree(fb, l45); line(9, 7.0 <= d9 <= 20.0, 'the Factbook\'s order against the order at %.1f km: %.1f in 100 of the pairs disagree' % (R[k45], d9))
    l05 = {c: C[c]['L'][0] for c in S}; d10 = disagree(wri, l05); line(10, d10 < 5.0, 'WRI\'s order against the order at %.1f km: %.1f in 100 of the pairs disagree' % (R[0], d10))
else:
    for i in range(1, 11): line(i, None, 'the set is empty')
def above(a, b, upto):
    if a not in C or b not in C: return None, '%s or %s is not measured' % (a, b)
    ks = [k for k in range(len(R)) if R[k] <= upto + 1e-9]; lose = [R[k] for k in ks if not C[a]['L'][k] > C[b]['L'][k]]
    return not lose, '%s above %s at %d of %d openings%s' % (a, b, len(ks) - len(lose), len(ks), '' if not lose else ' (not at ' + ', '.join('%.1f' % r for r in lose[:6]) + ' km)')
for i, a, b, upto in ((11, 'AUS', 'JPN', 1e9), (12, 'CHL', 'ITA', 256.0), (13, 'USA', 'PHL', 1e9)): line(i, *above(a, b, upto))
if 'CAN' in C:
    first = [max(C, key=lambda c: C[c]['L'][k]) for k in range(len(R))]; lose = [(R[k], first[k]) for k in range(len(R)) if first[k] != 'CAN']
    line(14, not lose, 'Canada first at %d of %d openings%s' % (len(R) - len(lose), len(R), '' if not lose else ' (not at ' + ', '.join('%.1f km: %s' % x for x in lose[:6]) + ')'))
else: line(14, None, 'CAN is not measured')
for i, c, lo, hi in ((15, 'GBR', 1.20, 1.40), (16, 'AUS', 1.08, 1.20), (17, 'ZAF', 1.00, 1.06), (18, 'NOR', 1.35, 1.65)):
    s = slope(C[c]['L'], 8.0, 128.0) if c in C else None
    line(i, None if s is None else lo <= 1 - s <= hi, c + (': no slope' if s is None else ': dimension over 8 to 128 km %.3f' % (1 - s)))
if S:
    fl = [(slope(C[c]['L'], 0.5, 4.0), slope(C[c]['L'], 16.0, 128.0)) for c in S]; fl = [x for x in fl if x[0] is not None and x[1] is not None]; nf = sum(1 for a, b in fl if a - b > 0.01)
    line(19, 3 * nf >= 2 * len(fl), 'the slope flatter at 0.5 to 4 km than at 16 to 128 km by more than 0.01: %d of %d countries with both slopes' % (nf, len(fl)))
    lo = [C[c]['L'][0] / C[c]['raw'] for c in S]; line(20, med(lo) >= 0.87, 'the middle of L(0.5 km) / raw: %.3f' % med(lo))
else: line(19, None, 'the set is empty'); line(20, None, 'the set is empty')
held = failed = notfed = 0; br = 0.0; od = 0.0
for i, ok, what in sorted(out):
    p = ODDS[i - 1]
    if ok is None: notfed += 1; print('line %2d  NOT FED (odds %.2f)  %s' % (i, p, what)); continue
    held += 1 if ok else 0; failed += 0 if ok else 1; br += (p - (1.0 if ok else 0.0)) ** 2; od += p
    print('line %2d  %s  (odds %.2f)  %s' % (i, 'HELD  ' if ok else 'FAILED', p, what))
n = held + failed
print('SCORE: %d lines scored, %d held, %d failed, %d not fed; the odds said %.2f on average; Brier %.3f' % (n, held, failed, notfed, od / n if n else 0, br / n if n else 0))
