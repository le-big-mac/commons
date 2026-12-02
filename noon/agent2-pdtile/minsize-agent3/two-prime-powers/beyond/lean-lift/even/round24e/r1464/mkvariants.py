r"""R1464: the best structure known of the row with a second level of 5, with 11, with a second level of 7, and with
single elements: built multisets, each counted exactly (twenty-four/exactmulti.count_multi, the coordinator's counter).
The residues modulo 3^5 of the best multiset stay in every variant, so the first split (14,6,4) and the tree of classes
at 3 stay.  Each line of variants.txt is 'label | n | elements' for test_row24.py file.
usage: mkvariants.py"""
import sys, time
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
BEST = [492, 756, 783, 1950, 2189, 3888, 4394, 5106, 6319, 6319, 7050, 7544]      # twelve pairs on Z_8505 = 3^5 * 5 * 7
def crtn(res):
    """res: list of (residue, modulus), pairwise coprime moduli"""
    x, m = 0, 1
    for r, q in res:
        t = ((r - x) * pow(m, -1, q)) % q
        x, m = x + m * t, m * q
    return x % m
def count(B, n): return exactmulti.count_multi(sorted(Counter(B).items()), n)[0]
def classes(B, q): return sorted(Counter(b % q for b in B).values(), reverse=True)
out = []
def show(label, B, n):
    t0 = time.time(); c = count(B, n)
    extra = ''.join(', modulo %d: %s' % (q, classes(B, q)) for q in (25, 49, 11) if n % q == 0)
    print('%-118s Z_%-7d %d bad signings (%+d against 3196396; %d below 3206110); classes modulo 5: %s, 7: %s%s; %.0f s' % (label, n, c, c - 3196396, 3206110 - c, classes(B, 5), classes(B, 7), extra, time.time() - t0), flush=True)
    out.append('%s | %d | %s' % (label, n, ','.join(str(x) for x in sorted(B))))
    return c
P = BEST; B0 = [x for x in P for _ in (0, 1)]
show('V0 the best multiset known (twelve pairs)', B0, 8505)
# V1: a second level of 5 under the class of ten modulo 5 (the five pairs of Y u Z); every other class in one class modulo 25
r25 = []; k = 0
for x in P:
    if x % 5 == 4: r25.append(4 + 5 * k); k += 1
    else: r25.append(x % 5)
assert k == 5
P1 = [crtn([(x % 243, 243), (r, 25), (x % 7, 7)]) for x, r in zip(P, r25)]
show('V1 = V0 with its class of ten modulo 5 in the five classes modulo 25 above it (pairs)', [x for x in P1 for _ in (0, 1)], 42525)
# V2: V1 with single elements: the two elements of each of these five pairs in two different classes modulo 25 (ten elements, two in each of five classes, no pair equal)
B2 = []
tens = [i for i, x in enumerate(P) if x % 5 == 4]
for i, (x, r) in enumerate(zip(P, r25)):
    if i in tens:
        kk = tens.index(i)
        B2 += [crtn([(x % 243, 243), (4 + 5 * kk, 25), (x % 7, 7)]), crtn([(x % 243, 243), (4 + 5 * ((kk + 1) % 5), 25), (x % 7, 7)])]
    else: B2 += [crtn([(x % 243, 243), (r, 25), (x % 7, 7)])] * 2
show('V2 = V1 with the ten elements as single elements: each of the five pairs split over two neighbouring classes modulo 25', B2, 42525)
# V3, V4, V5: V1 with 11: eleven classes modulo 11, two pairs in one class
for name, two in (('the two pairs of Z', [i for i, x in enumerate(P) if x == 6319]), ('two pairs of one class of four modulo 5', [i for i, x in enumerate(P) if x % 5 == 0]),
                  ('a pair of Y and a pair of X', [P.index(2189), P.index(492)])):
    r11 = {}; k = 1
    for i in range(12):
        if i in two: r11[i] = 0
        else: r11[i] = k; k += 1
    assert k == 11
    P3 = [crtn([(x % 243, 243), (r, 25), (x % 7, 7), (r11[i], 11)]) for i, (x, r) in enumerate(zip(P, r25))]
    show('V3 = V1 with eleven classes modulo 11, %s in one class' % name, [x for x in P3 for _ in (0, 1)], 467775)
# V6: V0 with 11 only
r11 = {}; k = 1
two = [i for i, x in enumerate(P) if x == 6319]
for i in range(12):
    if i in two: r11[i] = 0
    else: r11[i] = k; k += 1
P6 = [crtn([(x % 1215, 1215), (x % 7, 7), (r11[i], 11)]) for i, x in enumerate(P)]
show('V6 = V0 with eleven classes modulo 11, the two pairs of Z in one class', [x for x in P6 for _ in (0, 1)], 93555)
# V7: a second level of 7 needs seven classes modulo 49 with equal sums inside one class modulo 7: fourteen elements.
# X (seven pairs) in one class modulo 7 and in the seven classes modulo 49 above it; Y and Z keep their residues modulo 7 if they differ from that class
rX = [x for x in P if x % 3 == 0]; assert len(rX) == 7
c7 = [c for c in range(7) if all(x % 7 != c for x in P if x % 3 != 0)][0]
P7 = []
for x in P:
    if x % 3 == 0: P7.append(crtn([(x % 1215, 1215), (c7 + 7 * rX.index(x), 49)]))
    else: P7.append(crtn([(x % 1215, 1215), (x % 7, 49)]))
show('V7 = V0 with X in one class modulo 7 and its seven pairs in the seven classes modulo 49 above it', [x for x in P7 for _ in (0, 1)], 59535)
# V8: V1 and, modulo 49, the class of ten modulo 7 of V0 lifted with single elements: its ten elements in ... (no flat full group of ten elements at 49 exists: seven classes of equal sums need sizes of one parity)
# so only the count of V1 with the residues modulo 7 lifted to 49 by b mod 7 (no second level of 7 live)
P8 = [crtn([(x % 243, 243), (r, 25), (x % 7, 49)]) for x, r in zip(P, r25)]
show('V8 = V1 on a modulus with 49, every class modulo 7 in one class modulo 49 (control: must equal V1)', [x for x in P8 for _ in (0, 1)], 297675)
open('variants.txt', 'w').write('\n'.join(out) + '\n')
