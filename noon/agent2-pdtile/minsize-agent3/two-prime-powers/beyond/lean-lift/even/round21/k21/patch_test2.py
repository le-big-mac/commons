"""Role K21.  Second one-off edit of test_m21.py, after the runs 13, 14 and 15 (kept as
test_m21.as-in-runs-13-14-15.py): the assertions of Proposition T3 (1) and (2)."""
import shutil
shutil.copyfile('test_m21.py', 'test_m21.as-in-runs-13-14-15.py')
t = open('test_m21.py').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)
rep('''    fam['A'] += famA; fam['B'] += famB; fam['C'] += famC
''', '''    fam['A'] += famA; fam['B'] += famB; fam['C'] += famC
    # Proposition T3 (1), (2): the formula at the two largest structures of 17 and of 19; 248456 for every other multiset
    d17 = 0 if c7 else (1 if shape(17) == ([3, 3], []) else None); d19 = 0 if c8 else (1 if shape(19) == ([], [2]) else None)
    if c and c5 and c6 and d17 is not None and d19 is not None:
        assert cnt == MAXC - 2 * d17 - 2 * d19 - cc * (cc + 1) - 2 * cp, ('T3 (1)', B, n, cnt)
        near[(d17, d19, cc, cp)] = near.get((d17, d19, cc, cp), 0) + 1
    else:
        assert cnt <= MAXC - 6, ('T3 (2)', B, n, cnt); n_far += 1; mx_far = max(mx_far, cnt)
''')
rep('''n_all = n_disj = n_notdisj = n_deep = n_two11 = n_k1 = n_k2 = n_u1 = n_max = 0;''', '''n_all = n_disj = n_notdisj = n_deep = n_two11 = n_k1 = n_k2 = n_u1 = n_max = 0; near = {}; n_far = 0; mx_far = 0;''')
rep('''print('  different (prime, sizes of the larger subclasses''', '''print('  ASSERTED (Proposition T3 (1), (2)): with (iv), (v), (vi), 17 at ((5,1^16); 0) or ((3,3,1^15); 0) (d17 = 0 or 1) and 19 at ((3,1^18); 0) or ((1^19); 2) in one outside class (d19 = 0 or 1): count = 248462 - 2 d17 - 2 d19 - c(c+1) - 2c\\': %d multisets, by (d17, d19, c, c\\'): %s; every other multiset: count <= 248456: %d multisets, the largest count met among them: %d' % (sum(near.values()), sorted(near.items()), n_far, mx_far))
print('  different (prime, sizes of the larger subclasses''')
open('test_m21.py', 'w').write(t); print('test_m21.py edited a second time')
t = open('test_m21.py').read()
rep('''    pr = setm21.predict(B, n); assert pr is not None, (B, n)
''', '''    if MODE == '' and rng.random() < 0.15:          # a further prime, 23, which has no live level for twenty-one elements
        pool = rng.sample(range(23), rng.choice([2, 3, 12, 21])); rr = [rng.choice(pool) for _ in range(21)]
        B = [lib21.crt([b, r], [n, 23]) for b, r in zip(B, rr)]; n *= 23; n_23 += 1
    pr = setm21.predict(B, n); assert pr is not None, (B, n)
''')
rep('''near = {}; n_far = 0; mx_far = 0;''', '''near = {}; n_far = 0; mx_far = 0; n_23 = 0;''')
rep('''print('  different (prime, sizes of the larger subclasses''', '''print('  moduli with the further prime 23 (random residues in 2 to 21 classes; every divisor with 23 gone through as well): %d multisets' % n_23)
print('  different (prime, sizes of the larger subclasses''')
open('test_m21.py', 'w').write(t); print('and the further prime 23 in the random mode')
