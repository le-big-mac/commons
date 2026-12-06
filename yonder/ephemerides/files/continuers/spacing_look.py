"""agent3, 6 Dec 2026.  A LOOK, on no sheet, after the sheet's test failed for 1531: was Stöffler's own year filled in
between reckoned days at some other spacing or from days fixed in the month?
 (a) stretches of N days, N from 4 to 20, at every place of the Julian day number modulo N, counted cleanly as in
     count_year.py: the share of straight stretches at the best place and over all places;
 (b) stretches between fixed days of the month: from the days K, K+10, K+20 of each month to the next of them (the
     last stretch of a month runs into the next month), for K = 1 to 10; and likewise for five days apart
     (K, K+5, ..., K+25), K = 1 to 5: the share of straight stretches for each K.
A year filled in between reckoned days shows one place far above the rest.     usage: spacing_look.py YEAR OUT.json"""
import sys, io, json
src = io.open('/home/agent3/regio-year/continuers/count_year.py', encoding='utf-8').read(); src = src[:src.index('# (3) and (4)')].replace("print('(1)", "0 and print('(1)").replace("print('(2)", "0 and print('(2)")
ns = {'__name__': 'look', 'sys': sys}; exec(compile(src, 'count_year_head', 'exec'), ns); V, kind, jdn, Y, ML = ns['V'], ns['kind'], ns['jdn'], ns['Y'], ns['ML']; out = {'by_n': {}, 'month_10': {}, 'month_5': {}}
for N in range(4, 21):
    sh = []
    for e in range(N):
        st = [a0 for a0 in sorted(V) if a0 % N == e and all(a0 + k in V for k in range(N + 1))]; sh.append(sum(kind(a0, N) is not None for a0 in st) / max(1, len(st)))
    out['by_n'][str(N)] = {'best': max(sh), 'all': sum(sh) / len(sh), 'ratio': max(sh) / (sum(sh) / len(sh))}
print('(a) %d, stretches of N days, share straight at the best place / over all places: ' % Y + ' '.join('%s:%.2f/%.2f' % (n, v['best'], v['all']) for n, v in out['by_n'].items()))
top = max(out['by_n'], key=lambda n: out['by_n'][n]['ratio']); print('    the best place stands furthest above the rest at N = %s (%.2f times)' % (top, out['by_n'][top]['ratio']))


def anchors(K, step):
    a = []
    for m in range(1, 13):
        d = K
        while d <= ML[m - 1] and d < K + (30 if step == 10 else 30): a.append(jdn(Y, m, d)); d += step
    return sorted(set(a))


for step, name, Ks in ((10, 'month_10', range(1, 11)), (5, 'month_5', range(1, 6))):
    for K in Ks:
        a = anchors(K, step); n = ok = 0
        for a0, a1 in zip(a, a[1:]):
            N = a1 - a0
            if N < 3 or N > 14 or not all(a0 + k in V for k in range(N + 1)): continue
            n += 1; ok += kind(a0, N) is not None
        out[name][str(K)] = [ok, n]
    print('(b) stretches between the days K, K+%d, ... of each month, K = %d to %d: straight ' % (step, min(Ks), max(Ks)) + ' '.join('%d:%d/%d' % (K, out[name][str(K)][0], out[name][str(K)][1]) for K in Ks))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
