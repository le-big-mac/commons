# Referee's recomputation of the numbers of the main case, from the statements quoted as Given (not from the author's program).
from math import comb
from itertools import combinations_with_replacement

def partitions(total, parts, least=1, most=None):
    # partitions of total into exactly `parts` parts, each >= least, non-increasing
    most = total if most is None else most
    if parts == 0:
        if total == 0:
            yield ()
        return
    for first in range(min(most, total - least * (parts - 1)), least - 1, -1):
        if first * parts < total:
            break
        for rest in partitions(total - first, parts - 1, least, first):
            yield (first,) + rest

def allparts(R):
    if R == 0:
        yield ()
        return
    for k in range(1, R + 1):
        for p in partitions(R, k):
            yield p

# n(r): given the sign v of the single elements, the patterns on a subclass T of r elements: half of the bound for r + 1 elements
# omega(r): the patterns on a subclass of r elements with slice 0: the bound for r elements
# "at any e prime to 3": (8.2) two: opposite signs (2); (8.3) three: none; (8.4) four: sum 0 (6); (8.5) five: equal signs (2);
# (8.6) six: sum 0 (20); (8.7) seven: at most 8; (8.8) eight: sum 0 (70)
N_any = {2: 2, 3: 0, 4: comb(4, 2), 5: 2, 6: comb(6, 3), 7: 8, 8: comb(8, 4)}
# at powers of 5: seven: 6 (Lemma A7); nine: 20 (Lemma A9); ten: 252 + 2 (Lemma N); eleven: 70 (Lemma A11); twelve: 924 + 8 (Lemma N12)
N_five = dict(N_any); N_five.update({7: 6, 9: 20, 10: comb(10, 5) + 2, 11: 70, 12: comb(12, 6) + 8})

def table(m, q, Nb, label):
    n = {r: Nb[r + 1] // 2 for r in range(2, 12) if r + 1 in Nb}
    om = dict(Nb); om[1] = 0
    def W(R):
        best = 0
        for p in allparts(R):
            v = 1
            for x in p:
                v *= om.get(x, None) if x in om else 0
            best = max(best, v)
        # a further full group with single elements (needs q elements)
        for g in range(q, R + 1):
            for sz in partitions(g, q):
                v = 2
                for x in sz:
                    if x >= 2:
                        v *= n.get(x, 0)
                best = max(best, v * W(R - g))
        return best
    rows = []
    for R in range(0, m - q + 1):
        for sz in partitions(m - R, q):
            if sz[-1] != 1:
                continue          # groups without a single element are counted by hand in the text
            v = 2
            for x in sz:
                if x >= 2:
                    v *= n.get(x, 0)
            v *= W(R)
            if v:
                rows.append((v, sz, R))
    rows.sort(reverse=True)
    print(label)
    for v, sz, R in rows:
        print('   %5d  %r; %d' % (v, sz, R))
    if not rows:
        print('   (every structure 0)')

print('n at any e:', {r: N_any[r + 1] // 2 for r in range(2, 8)}, ' omega:', {r: N_any[r] for r in range(2, 7)})
print('n at powers of 5:', {r: N_five[r + 1] // 2 for r in range(2, 12)}, ' omega:', {r: N_five[r] for r in sorted(N_five)})
table(17, 13, N_any, 'seventeen elements, level of 13 (full group with a single element):')
table(17, 11, N_any, 'seventeen elements, level of 11:')
table(16, 13, N_any, 'sixteen elements, level of 13:')
table(16, 11, N_any, 'sixteen elements, level of 11:')
table(16, 7, N_five, 'sixteen elements, level of 7 (numbers at powers of 5):')
table(17, 7, N_five, 'seventeen elements, level of 7 (numbers at powers of 5):')
print('named events:', '2*C(15,8) =', 2 * comb(15, 8), ' 2*C(13,7) =', 2 * comb(13, 7), ' 2*C(11,6) =', 2 * comb(11, 6), ' 2*C(7,4) =', 2 * comb(7, 4), ' 2*C(5,3) =', 2 * comb(5, 3))
a = 12870 + 3432 + 924 + 70 + 20 + 2
print('17318 =', a)
print('Theorem 1, not heavy at 5:', 12870 + 2772 + 128 + 932 + 70 + 70 + 8 + 20 + 2 + 2, ' (4004 =', 2772 + 128 + 932 + 70 + 70 + 8 + 20 + 2 + 2, ')')
print('Theorem 1, heavy at 5 and not at 7:', 12870 + 3432 + (762 + 70) + 78 + 20 + 2)
print('Theorem 1, heavy at 5 and at 7:', 12870 + 3432 + (924 + 70) + 76 + 20 + 2)
print('Proposition 4 (c) values:', sorted({a + 70 * x + 6 * y - 2 * (y and not z) for x in (0, 1) for y in (0, 1) for z in (0, 1)}))
print('Corollary 5 bounds: without (vii)', 17226 + 0 + 76 + 20 + 2, ' without (iv)', 17226 + 70 + 68 + 20 + 2, ' without (viii)', 17226 + 70 + 70 + 20 + 2,
      ' Y_13 not empty', 17226 + 70 + 76 + 2 + 2, ' N_13 at most 12', 17226 + 70 + 76 + 12 + 2)
# the signings of Y_7 and Y_11 by pattern (w, v, s): number and sum
from itertools import product
y7 = {}; y11 = {}
for w, v, s in product((1, -1), repeat=3):
    t = s + w + v                      # the five z add up to t
    if abs(t) <= 5 and (5 + t) % 2 == 0:
        y7[(w, v, s)] = (comb(5, (5 + t) // 2), 2 * w + 6 * v + 4 * s + t)
    if abs(t) == 1:
        y11[(w, v, s)] = (1, 2 * w + 10 * v + 4 * s + t)
print('Y_7 by pattern (w, v, s): (number, sum):', y7, ' total', sum(c for c, _ in y7.values()))
print('Y_11 by pattern (w, v, s): (number, sum):', y11, ' total', sum(c for c, _ in y11.values()))
