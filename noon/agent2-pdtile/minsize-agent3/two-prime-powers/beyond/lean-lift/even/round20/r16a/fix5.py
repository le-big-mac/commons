s = open('rowtest.py').read()
old = "    for k in ('S', 'W', 'NP', 'BAD', 'XW', 'sC', 'nA', 'S1'): mx[k] = max(mx[k], o[k])"
new = """    if s5 is None or s5[1] not in H8:
        NV['outside the five lists (Hypothesis H): multisets'] += 1
        NV['outside the five lists (Hypothesis H): largest NP'] = max(NV['outside the five lists (Hypothesis H): largest NP'], o['NP'])
        NV['outside the five lists (Hypothesis H): largest 4 sC + S + NP'] = max(NV['outside the five lists (Hypothesis H): largest 4 sC + S + NP'], 4 * o['sC'] + o['S'] + o['NP'])
        NV['outside the five lists (Hypothesis H): largest BAD'] = max(NV['outside the five lists (Hypothesis H): largest BAD'], o['BAD'])
    for k in ('S', 'W', 'NP', 'BAD', 'XW', 'sC', 'nA', 'S1'): mx[k] = max(mx[k], o[k])"""
assert s.count(old) == 1; s = s.replace(old, new); open('rowtest.py', 'w').write(s)
u = open('u18.py').read()
old = "    heavy4 = None; excA = 0\n"
new = """    heavy4 = None; excA = 0
    if M == 20:
        h20 = None
        for i5 in (1, 2):
            if n % 5 ** i5 == 0 and len(set(b % 5 ** (i5 - 1) for b in A)) == 1:
                c5 = tuple(sorted(Counter(b % 5 ** i5 for b in A).values(), reverse=True))
                if c5 in H20B: h20 = c5
        if h20: assert npr <= H20B[h20], ('Lemma N20h', A, n, npr); n20[h20] = max(n20[h20], npr); n20c[h20] += 1
        else:
            assert npr <= 2106, ('Hypothesis H', A, n, npr, describe(A, n)); n20c['other'] += 1
            if npr > n20['other']: n20['other'] = npr; n20best[0] = (n, A, describe(A, n))
        continue
"""
assert u.count(old) == 1; u = u.replace(old, new)
old = "nE = 0; nI = 0;"
new = "H20B = {(4, 4, 4, 4, 4): 2178, (6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808}; n20 = Counter(); n20c = Counter(); n20best = [None]\nnE = 0; nI = 0;"
assert u.count(old) == 1; u = u.replace(old, new)
old = "print('assertions: Fact E18+ on"
new = """if M == 20:
    print('seed %d mode %s: %d multisets of twenty elements on moduli prime to 3, %.0f seconds; all assertions passed (Lemma N20h for the five lists; |N\\'| <= 2106 for every other multiset: Hypothesis H)' % (seed, MODE, cnt, time.time() - t0))
    print('multisets by kind: %s' % sorted(n20c.items(), key=str)); print('largest |N\\'| met by kind: %s' % sorted(n20.items(), key=str)); print('the multiset with the largest |N\\'| outside the five lists: %s' % (n20best[0],))
    sys.exit(0)
print('assertions: Fact E18+ on"""
assert u.count(old) == 1; u = u.replace(old, new)
# heavier structures for twenty elements in the block builder
old = "def rand_sizes(m):\n"
new = """HV20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (4, 4, 4, 4, 2, 2), (4, 4, 4, 2, 2, 4),
        (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (14, 1, 1, 1, 1, 1, 1), (12, 3, 1, 1, 1, 1, 1), (9, 6, 1, 1, 1, 1, 1), (11, 1, 1, 1, 1, 5), (9, 3, 1, 1, 1, 5), (7, 5, 1, 1, 1, 5), (14, 2, 2, 2), (10, 10)]
def rand_sizes(m):
    if m == 20 and rng.random() < 0.6: return list(rng.choice(HV20))
"""
assert u.count(old) == 1; u = u.replace(old, new)
open('u18.py', 'w').write(u)
