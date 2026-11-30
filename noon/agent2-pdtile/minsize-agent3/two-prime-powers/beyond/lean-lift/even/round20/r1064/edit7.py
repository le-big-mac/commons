# one-off edit of t_s.py: kind 'n7': the fourteen elements A = X u Z carry a structure of 7 with a single element
# ((8,1^6), (5,4,1^5), (6,3,1^5) or (4,4,1^5)... at level 1 of 7) whose single elements are 0 modulo 5, and the other
# subclasses have residues modulo 5 from patterns with equal sums together with a single element; Z is a random four of
# the fourteen; Y copies six of them or is random; then a climb on |S'|.  (For Lemma B (2) with N_5(A) empty.)
t = open('t_s.py').read()
old = "def rand_pal(rng, m):\n"
new = '''def rand_n7(rng, m):
    assert m % 35 == 0
    rest = m // 35
    def el(c3, r7, r5, rr=0):
        rm = (r7 * 5 * rest * pow(5 * rest, -1, 7) + r5 * 7 * rest * pow(7 * rest, -1, 5) + (rr * 35 * pow(35, -1, rest) if rest > 1 else 0)) % m
        return crt2(c3, rm, m)
    shape = rng.choice([(8,), (5, 4), (6, 3), (4, 4, 2), (4, 3, 3), (8,), (5, 4)])
    pats = {8: [[1, 1, 1, 1, 1, 2, 3, 4], [0, 0, 0, 0, 1, 2, 3, 4], [1, 1, 1, 2, 2, 2, 3, 4], [0, 0, 1, 1, 1, 2, 3, 4]], 5: [[0, 0, 1, 1, 1], [1, 2, 3, 4, 0], [0, 0, 0, 0, 0], [1, 1, 1, 0, 0]],
            4: [[1, 2, 3, 4], [0, 0, 0, 0], [1, 1, 2, 2]], 6: [[0, 0, 0, 0, 0, 0], [1, 1, 2, 2, 3, 4], [0, 0, 1, 2, 3, 4]], 3: [[0, 0, 0], [1, 1, 1], [0, 1, 1]], 2: [[0, 0], [1, 1]]}
    cls7 = rng.sample(range(7), 7); A = []
    for k, sz in enumerate(shape): A += [(cls7[k], r5) for r5 in rng.choice(pats[sz])]
    for k in range(len(shape), 7): A.append((cls7[k], 0))
    A = A[:14]
    while len(A) < 14: A.append((cls7[0], 0))
    zi = set(rng.sample(range(14), 4)); out = []
    for i, (r7, r5) in enumerate(A): out.append(el(2 if i in zi else 0, r7, r5))
    if rng.random() < 0.7:
        for i in rng.sample(range(14), 6): out.append(el(1, A[i][0], A[i][1]))
    else:
        for _ in range(6): out.append(el(1, rng.randrange(7), rng.randrange(5)))
    return out
def rand_pal(rng, m):
'''
assert t.count(old) == 1; t = t.replace(old, new)
old = "            elif kind == 'h4': B = rand_heavy(rng, m, [(4, 4, 4, 4, 4)])\n"
new = old + "            elif kind == 'n7': B = rand_n7(rng, m)\n"
assert t.count(old) == 1; t = t.replace(old, new)
old = "            if kind == 'climb' or rng.random() < 0.3:\n"
new = "            if kind in ('climb', 'n7') or rng.random() < 0.3:\n"
assert t.count(old) == 1; t = t.replace(old, new)
open('t_s.py', 'w').write(t); print('edit made')
