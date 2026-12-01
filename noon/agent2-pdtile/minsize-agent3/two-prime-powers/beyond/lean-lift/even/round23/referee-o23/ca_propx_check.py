# COUNTS-A: how Proposition X's multiset differs from the brief's (which elements were moved, and where).
from ca_search import BRIEF, PR, to_res
from ca_validate_lists import PROPX

RB = {b: {p: b % p for p in PR} for b in BRIEF}
cnt = {p: {} for p in PR}
for b in BRIEF:
    for p in PR:
        cnt[p][b % p] = cnt[p].get(b % p, 0) + 1
single = {p: [b for b in BRIEF if cnt[p][b % p] == 1] for p in PR}
print('the brief: numbers of single elements at 3, 5, 7:', [len(single[p]) for p in (3, 5, 7)])
K = [b for b in BRIEF if b not in single[3] + single[5] + single[7]]
print('elements of the brief outside S_3, S_5, S_7:', len(K))
new = sorted(set(PROPX) - set(BRIEF))
old = sorted(set(BRIEF) - set(PROPX))
print('elements of X not in the brief:', new, '; elements of the brief not in X:', old)
for x in new:
    match = [b for b in old if all(b % p == x % p for p in PR if p != 7)]
    assert len(match) == 1
    b = match[0]
    tgt = [s for s in single[7] if s % 7 == x % 7]
    print('  %d is the brief\'s %d with the residue modulo 7 changed from %d to %d; the old element is outside S_3, S_5, '
          'S_7: %s; the new residue is that of a single element of 7 of the brief: %s (%s)'
          % (x, b, b % 7, x % 7, b in K, len(tgt) == 1, tgt))
