"""shapes43.py (the reader of section 43): the sentences of the section about classes and about sets of divisors,
from my own counter (recount43.py) and plain arithmetic on the residues.
usage: shapes43.py classes | sets KEY"""
import sys, json
from collections import Counter
import numpy as np
import recount43 as R

TW = R.TW


def classes(B, q):
    return sorted(Counter(b % q for b in B).values(), reverse=True)


def by_class(B, q):
    d = {}
    for b in B:
        d.setdefault(b % q, []).append(b)
    return d


def do_classes():
    J43 = json.load(open(TW + 'final43.json'))
    J24 = json.load(open(TW + 'final24.json'))
    new24 = J43['24']['elements']
    old24 = sorted(J24['24']['pairs'] * 2)
    c = Counter(new24)
    print('NEW24 different values', len(c), 'pairs', sum(1 for v in c.values() if v == 2), 'single', sum(1 for v in c.values() if v == 1),
          'other multiplicities', sum(1 for v in c.values() if v > 2))
    for q in (243, 7, 11, 5, 3, 9, 27, 81):
        print(f'NEW24 against section 42 modulo {q}: multiset of residues equal: {sorted(b % q for b in new24) == sorted(b % q for b in old24)}')
    q = 243 * 7 * 11
    print(f'NEW24 against section 42 modulo 243*7*11 = {q}: multiset of residues equal: {sorted(b % q for b in new24) == sorted(b % q for b in old24)}')
    q = 93555
    print(f'NEW24 against section 42 modulo 93555: multiset of residues equal: {sorted(b % q for b in new24) == sorted(b % q for b in old24)}')
    print('NEW24 classes modulo 5:', classes(new24, 5), ' modulo 25:', classes(new24, 25))
    for r, els in sorted(by_class(new24, 5).items()):
        print(f'NEW24 class {r} modulo 5: {len(els)} elements; their classes modulo 25: {sorted(Counter(b % 25 for b in els).values(), reverse=True)};'
              f' different values {len(set(els))}; classes modulo 3: {sorted(Counter(b % 3 for b in els).items())}')
    print('NEW24 classes modulo 3:', classes(new24, 3), '9:', classes(new24, 9), '27:', classes(new24, 27), '81:', classes(new24, 81), '243:', classes(new24, 243))
    big = [b for b in new24 if Counter(x % 3 for x in new24)[b % 3] == 20]
    print('NEW24 the class of twenty modulo 3 parts modulo 9 as', classes(big, 9))
    for r, els in sorted(by_class(big, 9).items()):
        print(f'NEW24   class {r} modulo 9 of the twenty: {len(els)} elements; single elements {sum(1 for b in els if c[b] == 1)}; by class modulo 5: {sorted(Counter(b % 5 for b in els).items())}')
    new26 = J43['26']['elements']
    old26 = sorted(J24['26']['pairs'] * 2)
    print('NEW26 different values', len(set(new26)), 'all pairs:', all(v == 2 for v in Counter(new26).values()))
    print('NEW26 values not in section 42:', sorted(set(new26) - set(old26)), ' section 42 values not in it:', sorted(set(old26) - set(new26)))
    for a in sorted(set(old26) - set(new26)):
        for b in sorted(set(new26) - set(old26)):
            print(f'NEW26 {a} -> {b}: equal modulo 729: {a % 729 == b % 729}, 7: {a % 7 == b % 7}, 11: {a % 11 == b % 11}, 13: {a % 13 == b % 13}, 5: {a % 5 == b % 5}; modulo 25: {a % 25} -> {b % 25}')
    for name, B in (('OLD26', old26), ('NEW26', new26)):
        print(name, 'classes modulo 5:', classes(B, 5), ' modulo 25:', classes(B, 25))
        for r, els in sorted(by_class(B, 5).items()):
            print(f'{name} class {r} modulo 5: {len(els)} elements; residues modulo 25: {sorted(Counter(b % 25 for b in els).items())}')
    for m in ('28', '30', '32'):
        B = sorted(J24[m]['pairs'] * 2)
        print(f'SEC42 {m}: classes modulo 5: {classes(B, 5)}; modulo 25: {classes(B, 25)}')
        for r, els in sorted(by_class(B, 5).items()):
            print(f'SEC42 {m} class {r} modulo 5: {len(els)} elements in {len(set(b % 25 for b in els))} class(es) modulo 25 {sorted(Counter(b % 25 for b in els).values(), reverse=True)}')
    import math
    for m, cnt in ((24, J43['24']['count']), (26, J43['26']['count']), (24, J24['24']['count']), (26, J24['26']['count'])):
        print(f'SCALED {m}: {cnt} * sqrt({m}) / 2^{m} = {cnt * math.sqrt(m) / 2 ** m:.6f}')
    print('PRODUCTS 2*6*6*4*4 =', 2 * 6 * 6 * 4 * 4, ' 2*6^4 =', 2 * 6 ** 4, ' difference', 2 * 6 ** 4 - 2 * 6 * 6 * 4 * 4, ' 12324942 + 1440 =', 12324942 + 1440,
          ' 3205822 + 288 =', 3205822 + 288, ' 3^5*5^2*7*11 =', 3 ** 5 * 25 * 7 * 11, ' 3^6*5^2*7*11*13 =', 3 ** 6 * 25 * 7 * 11 * 13, ' 9*25 =', 9 * 25)


def do_sets(key):
    B, n, J = R.load(key)
    m = len(B)
    ds = R.divisors(n)
    pow3 = [d for d in ds if d > 1 and set(p for p, a in R.factor(d)) == {3}]
    prime3 = [d for d in ds if d > 1 and d % 3]
    sum0 = np.zeros(1 << m, dtype=bool)
    sum0[R.bad_mitm(R.row_basis(R.matrix_rows(B, 1), m), m)] = True
    for name, group in (('a power of 3', pow3), ('a divisor prime to 3 (other than 1)', prime3)):
        hit = np.zeros(1 << m, dtype=bool)
        for d in group:
            idx = R.bad_mitm(R.row_basis(R.matrix_rows(B, d), m), m)
            hit[idx] = True
        print(f'SETS {key}: signings outside "sum 0" that are bad at {name}: {int((hit & ~sum0).sum())}   (divisors {group})', flush=True)
    for dd in (25, 225):
        if dd in ds:
            idx = R.bad_mitm(R.row_basis(R.matrix_rows(B, dd), m), m)
            at = np.zeros(1 << m, dtype=bool)
            at[idx] = True
            others = np.zeros(1 << m, dtype=np.uint8)
            where = {}
            for d in ds:
                if d != dd:
                    i2 = R.bad_mitm(R.row_basis(R.matrix_rows(B, d), m), m)
                    i2 = i2[at[i2]]
                    others[i2] += 1
                    if len(i2):
                        where[d] = len(i2)
            print(f'SETS {key}: bad at {dd}: {len(idx)}; of them with sum 0: {int((at & sum0).sum())}; bad at {dd} and at no other divisor of n: {int((at & (others == 0)).sum())}')
            print(f'SETS {key}: the signings bad at {dd}, by the other divisors at which they are bad too (number at each): {where}')


if sys.argv[1] == 'classes':
    do_classes()
else:
    do_sets(sys.argv[2])
