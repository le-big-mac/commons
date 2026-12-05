"""looks1.py -- looks at the measurement after the sheet was scored (not sealed; I had seen the score).
LOOK 1: the Factbook's implied opening for every country of the set, with France set right (the sealed lists.json compared metropolitan
        France's shore with the Factbook's figure for all France, 4,853 km, because my pattern missed the figure for metropolitan France,
        3,427 km; here 3,427 is used).  The spread, and who is finer than the data and who coarser than 512 km.
LOOK 2: the share of pairs on which a list's order and the order at one opening disagree, for every opening.
LOOK 3: the countries whose raw length is not within 10 per cent of WRI's figure.
LOOK 4: pairs of countries, both with more than 3,000 km of raw shore, whose order turns round between 0.5 km and 45.3 km.
LOOK 5: the United States at 55.6 km (thirty minutes of latitude)."""
import json, math
M = json.load(open('/home/agent2/coast/measure.json')); Lst = json.load(open('/home/agent2/coast/lists.json'))['countries']; R = M['rulers']; C = M['countries']; lr = [math.log(r) for r in R]
fbfig = {c: d.get('factbook') for c, d in Lst.items()}; fbfig['FRA'] = 3427.0
S = sorted(c for c in C if c in Lst and (fbfig.get(c) or 0) > 0 and (Lst[c].get('wri') or 0) > 0 and C[c]['raw'] > 0); name = lambda c: Lst[c]['ne_name']
def implied(L, F):
    if F > L[0]: return 'finer'
    if F < L[-1]: return 'coarser'
    for k in range(len(L) - 1):
        if L[k] >= F >= L[k + 1]:
            if L[k] == L[k + 1] or L[k + 1] <= 0: return R[k]
            t = (math.log(L[k]) - math.log(F)) / (math.log(L[k]) - math.log(L[k + 1])); return math.exp(lr[k] + t * (lr[k + 1] - lr[k]))
    return 'coarser'
def at(L, r):
    x = math.log(r)
    for k in range(len(R) - 1):
        if lr[k] <= x <= lr[k + 1] and L[k] > 0 and L[k + 1] > 0: t = (x - lr[k]) / (lr[k + 1] - lr[k]); return math.exp(math.log(L[k]) + t * (math.log(L[k + 1]) - math.log(L[k])))
def quart(v, q):
    v = sorted(v); x = q * (len(v) - 1); i = int(math.floor(x)); f = x - i; return v[i] if i + 1 >= len(v) else v[i] + f * (v[i + 1] - v[i])
imp = {c: implied(C[c]['L'], fbfig[c]) for c in S}; ins = sorted((imp[c], c) for c in S if not isinstance(imp[c], str))
print('LOOK 1. The Factbook\'s implied openings, France set right. The set: %d countries.' % len(S))
print('  finer than the data (%d): %s' % (sum(1 for c in S if imp[c] == 'finer'), ', '.join('%s (%.0f against %.0f at 0.5 km; raw %.0f)' % (name(c), fbfig[c], C[c]['L'][0], C[c]['raw']) for c in sorted(S, key=lambda c: -fbfig[c]) if imp[c] == 'finer')))
print('  above the shoreline\'s own length too: %d of them' % sum(1 for c in S if fbfig[c] > C[c]['raw']))
print('  coarser than 512 km (%d): %s' % (sum(1 for c in S if imp[c] == 'coarser'), ', '.join('%s (%.0f against %.0f at 512 km)' % (name(c), fbfig[c], C[c]['L'][-1]) for c in S if imp[c] == 'coarser')))
v = [x[0] for x in ins]; print('  inside (%d): the smallest %.2f km (%s), a tenth of the way up %.2f, a quarter %.2f, the middle %.2f, three quarters %.2f, nine tenths %.2f, the largest %.1f km (%s)' % (len(v), v[0], name(ins[0][1]), quart(v, 0.1), quart(v, 0.25), quart(v, 0.5), quart(v, 0.75), quart(v, 0.9), v[-1], name(ins[-1][1])))
for lo, hi in ((0.5, 1), (1, 2), (2, 4), (4, 8), (8, 16), (16, 32), (32, 64), (64, 128), (128, 256), (256, 512)):
    here = [c for x, c in ins if lo <= x < hi]; print('  %5.1f to %5.1f km: %3d  %s' % (lo, hi, len(here), ', '.join(name(c) for c in sorted(here, key=lambda c: -C[c]['raw'])[:9])))
print('  the fifty longest shores, with the Factbook\'s figure and its implied opening:')
for c in sorted(S, key=lambda c: -C[c]['raw'])[:50]: print('    %-26s Factbook %7.0f km: %s' % (name(c)[:26], fbfig[c], imp[c] if isinstance(imp[c], str) else '%.1f km' % imp[c]))
print()
print('LOOK 2. Pairs of the set (%d pairs) on which a list\'s order and the order at one opening disagree, in 100:' % (len(S) * (len(S) - 1) // 2))
def dis(a, b):
    n = len(S); d = 0
    for i in range(n):
        for j in range(i + 1, n): d += 1 if (a[S[i]] - a[S[j]]) * (b[S[i]] - b[S[j]]) < 0 else 0
    return 200.0 * d / (n * (n - 1))
wri = {c: Lst[c]['wri'] for c in S}; fb = {c: fbfig[c] for c in S}; raw = {c: C[c]['raw'] for c in S}
print('  opening (km):  ' + ' '.join('%5.1f' % r for r in R)); print('  the Factbook:  ' + ' '.join('%5.1f' % dis(fb, {c: C[c]['L'][k] for c in S}) for k in range(len(R)))); print('  WRI:           ' + ' '.join('%5.1f' % dis(wri, {c: C[c]['L'][k] for c in S}) for k in range(len(R))))
print('  the Factbook against the shoreline\'s own length: %.1f; WRI against it: %.1f; the Factbook against WRI: %.1f' % (dis(fb, raw), dis(wri, raw), dis(fb, wri)))
print()
out = sorted(((C[c]['raw'] / wri[c], c) for c in S if not 0.9 <= C[c]['raw'] / wri[c] <= 1.1)); print('LOOK 3. Raw not within 10 per cent of WRI (%d of %d): %s' % (len(out), len(S), '; '.join('%s %.2f (raw %.0f, WRI %.0f)' % (name(c), x, C[c]['raw'], wri[c]) for x, c in out)))
rw = sorted(C[c]['raw'] / wri[c] for c in S); print('  raw / WRI: a tenth of the way up %.3f, the middle %.3f, nine tenths %.3f' % (quart(rw, 0.1), quart(rw, 0.5), quart(rw, 0.9)))
print()
big = [c for c in S if C[c]['raw'] > 3000]; turn = []
for i, a in enumerate(big):
    for b in big[i + 1:]:
        fa, fb_ = C[a]['L'][0], C[b]['L'][0]; ca, cb = C[a]['L'][13], C[b]['L'][13]
        if (fa - fb_) * (ca - cb) < 0:
            x, y = (a, b) if fa > fb_ else (b, a); turn.append((min(C[x]['L'][0] / C[y]['L'][0], C[y]['L'][13] / C[x]['L'][13]), x, y))
turn.sort(reverse=True); print('LOOK 4. Of %d countries with more than 3,000 km of raw shore, %d pairs turn round between 0.5 km and 45.3 km. The clearest (the first is longer at 0.5 km, the second at 45.3 km):' % (len(big), len(turn)))
for q, x, y in turn[:14]: print('    %-18s %6.0f against %-18s %6.0f at 0.5 km;  %6.0f against %6.0f at 45.3 km;  the Factbook: %6.0f and %6.0f' % (name(x)[:18], C[x]['L'][0], name(y)[:18], C[y]['L'][0], C[x]['L'][13], C[y]['L'][13], fbfig[x], fbfig[y]))
print()
u = C['USA']['L']; print('LOOK 5. The United States at 55.6 km (thirty minutes of latitude): %.0f km; the Factbook\'s 19,924 km is %.2f of that. At 45.3 km: %.0f; at 64 km: %.0f; at 90.5 km: %.0f.' % (at(u, 55.6), 19924 / at(u, 55.6), u[13], u[14], u[15]))
