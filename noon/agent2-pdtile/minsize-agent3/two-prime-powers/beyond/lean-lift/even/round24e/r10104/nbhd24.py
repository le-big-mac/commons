"""R10104: the whole neighbourhood of the best multiset known of the row (twelve pairs on Z_8505, 3182924 bad signings)
under moves of SINGLE elements at the first levels of 5 and 7, each multiset counted exactly over all signings
(single24b.total):
  (x5) two elements exchange their residues modulo 5 (every pair of elements with different residues);
  (x7) the same modulo 7;
  (n5) one element takes another residue modulo 5 (every element, every other residue);
  (n7) the same modulo 7.
Multisets that occur twice are counted once.  This is an exhaustive list of single moves, not a search.
usage: nbhd24.py"""
import time
import r10lib as L
import single24b as S

n = 8505; BASE = S.BASE; t0 = time.time()
j0, cls = L.split(BASE, n); order = cls[0] + cls[1] + cls[2]
start = S.total(BASE, n, order); assert start == 3182924


def put(b, r5=None, r7=None):
    return L.crt([b % 243, b % 5 if r5 is None else r5, b % 7 if r7 is None else r7], [243, 5, 7])


for name, q in (('x5', 5), ('x7', 7), ('n5', 5), ('n7', 7)):
    seen = set(); res = []
    if name[0] == 'x':
        moves = [(i, k) for i in range(24) for k in range(i + 1, 24) if BASE[i] % q != BASE[k] % q]
    else:
        moves = [(i, r) for i in range(24) for r in range(q) if r != BASE[i] % q]
    for i, k in moves:
        B = list(BASE)
        if name == 'x5': B[i], B[k] = put(BASE[i], r5=BASE[k] % 5), put(BASE[k], r5=BASE[i] % 5)
        elif name == 'x7': B[i], B[k] = put(BASE[i], r7=BASE[k] % 7), put(BASE[k], r7=BASE[i] % 7)
        elif name == 'n5': B[i] = put(BASE[i], r5=k)
        else: B[i] = put(BASE[i], r7=k)
        key = tuple(sorted(B))
        if key in seen: continue
        seen.add(key)
        res.append((S.total(B, n, order), key))
    top = max(res); eq = sum(1 for t, _ in res if t == start); above = sum(1 for t, _ in res if t > start)
    print('%s: %d moves, %d different multisets, each counted exactly; %d of them have more than %d bad signings, %d have exactly %d; the largest number is %d, at %s; the least is %d' % (
        name, len(moves), len(res), above, start, eq, start, top[0], list(top[1]), min(res)[0]), flush=True)
print('%d s' % (time.time() - t0))
