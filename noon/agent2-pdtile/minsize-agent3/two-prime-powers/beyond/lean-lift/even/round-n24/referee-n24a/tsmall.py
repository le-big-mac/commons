"""Referee n24a, 1 December 2026: the author's four built multisets for the kinds (its built24e.out), recounted from the
definition (cntref.py); and fifteen elements on Z_77 at the divisors 7, 11, 77 (the list for D = {7^b 11^a} at fifteen)."""
import numpy as np
from cntref import analyse, union, kinds, crt, bad_set

AUTH = {'K11': (385, [16, 51, 86, 121, 156, 186, 191, 226, 261, 285, 296, 296, 296, 296, 296, 296, 296, 296, 307, 318, 329, 331, 351, 366], {'A_11': 252, 'N_11': 1176}),
        'K13': (5005, [197, 202, 275, 587, 587, 972, 1042, 1357, 1497, 1523, 1742, 2082, 2127, 2407, 2512, 2576, 2897, 3282, 3667, 4052, 4437, 4604, 4682, 4822], {'A_13': 76, 'N_13': 328}),
        'K17': (595, [12, 47, 82, 105, 117, 122, 152, 156, 187, 222, 257, 292, 292, 327, 362, 377, 397, 428, 432, 467, 502, 537, 564, 572], {'A_17': 6, 'N_17': 26}),
        'K19': (665, [1, 71, 93, 106, 141, 176, 211, 246, 281, 316, 340, 351, 386, 397, 416, 421, 454, 456, 491, 511, 526, 561, 596, 631], {'A_19': 2, 'N_19': 8})}
for name, (n, B, want) in AUTH.items():
    assert len(B) == 24
    res, live = analyse(B, n); out = {}
    for q, s in kinds(res, live, True).items(): out['A_%d' % q] = len(s)
    for q, s in kinds(res, live, False).items(): out['N_%d' % q] = len(s)
    out['A'] = len(union([s for d, s in res.items() if d % 5])); out['Nprime'] = len(union(list(res.values())))
    print(name, 'n =', n, {k: v for k, v in sorted(out.items()) if v})
    for k, v in want.items(): assert out[k] == v, (name, k, out[k], v)
print('the author\'s numbers 252/1176, 76/328, 6/26, 2/8 recounted: asserted')
# fifteen elements: (9,1^6) modulo 7 and (5,1^10) modulo 11
r7 = [0] * 9 + [1, 2, 3, 4, 5, 6]; r11 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] + [0] * 5
B = [crt([a, b], [7, 11]) for a, b in zip(r7, r11)]
sets = {d: bad_set(B, d, outside_f0=False) for d in (7, 11, 77)}
print('fifteen elements on Z_77, (9,1^6) at 7 and (5,1^10) at 11: bad at 7, 11, 77:', {d: len(s) for d, s in sets.items()}, ' in all', len(union(list(sets.values()))))
assert len(union(list(sets.values()))) == 272
print('asserted: 272 (the text\'s list for D = {7^b 11^a} would read 252 at fifteen)')
