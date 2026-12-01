"""one-off: two more assertions in the test programs.
u20.py: (U20 a, b in one) a signing of N'(A) has at most ONE minimal member whose primes are among 5 and 7.
z18.py: in the case alpha (classes (6,4,4,4) modulo 5) the consequences of Lemma L5 for the unions U of two classes of
        the 3-split of C with an even number of elements: N'(U) empty for at most twelve elements, at most the two
        signings with equal signs for fourteen, at most 8 signings for sixteen."""
s = open('u20.py').read()
old = """    nmin = np.zeros(N, dtype=np.int8); nmin15 = np.zeros(N, dtype=np.int8); big = np.zeros(N, dtype=bool)
"""
new = """    nmin = np.zeros(N, dtype=np.int8); nmin15 = np.zeros(N, dtype=np.int8); big = np.zeros(N, dtype=bool)
    n57 = np.zeros(N, dtype=np.int8)
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """        if max(primes(e)) >= 11: big |= mn
"""
new = """        if max(primes(e)) >= 11: big |= mn
        else: n57 += mn
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """    assert not (Exc & ~big).any(), ('U20 b', A, n)
"""
new = """    assert not (Exc & ~big).any(), ('U20 b', A, n)
    assert not (Np & (n57 >= 2)).any(), ('U20 a', A, n)     # at most one minimal member with primes among 5, 7
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('u20.py', 'w').write(s)

z = open('z18.py').read()
old = """    key = (sp, 'alpha' if alpha else 'any')
"""
new = """    if alpha:      # Lemma L5 for the unions of two classes of the 3-split of C
        for a in range(len(parts)):
            for b in range(a + 1, len(parts)):
                U = [C[i] for i in parts[a] + parts[b]]
                if len(U) % 2 or len(U) > 16: continue
                NpU = lib22.exc(U, n)[0]
                idx = set(np.flatnonzero(NpU).tolist())
                if len(U) <= 12: assert not idx, ('L5', len(U), U, n)
                elif len(U) == 14: assert idx <= {0, (1 << 14) - 1}, ('L5 14', U, n)
                else: assert len(idx) <= 8, ('L5 16', U, n)
                mx[('L5 unions', len(U))] = mx.get(('L5 unions', len(U)), 0) + 1
                mx[('L5 N\\'(U) largest', len(U))] = max(mx.get(('L5 N\\'(U) largest', len(U)), 0), len(idx))
    key = (sp, 'alpha' if alpha else 'any')
"""
assert z.count(old) == 1; z = z.replace(old, new)
open('z18.py', 'w').write(z)
print('patched u20.py and z18.py')

# u20.py: a mode 'perturb': a named multiset with K of its elements replaced by random residues (families around the
# multisets that have signings without a least divisor)
s = open('u20.py').read()
old = """    if sys.argv[1] == 'named':
        named = ["""
new = """    if sys.argv[1] in ('named', 'perturb'):
        named = ["""
assert s.count(old) == 1; s = s.replace(old, new)
old = """        for name, n, A in named:
            nnp, nexc, f = analyse(A, n, mx)
            print('%s: |N\\'| = %d, |Exc| = %d, full group of 5: %s' % (name, nnp, nexc, f), flush=True)
"""
new = """        if sys.argv[1] == 'named':
            for name, n, A in named:
                nnp, nexc, f = analyse(A, n, mx)
                print('%s: |N\\'| = %d, |Exc| = %d, full group of 5: %s' % (name, nnp, nexc, f), flush=True)
        else:
            seed, count, budget, base, K = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
            rng = random.Random(seed)
            name, n, A0 = named[base]
            done = 0; withexc = 0
            for it in range(count):
                if time.time() - t0 > budget: break
                A = list(A0)
                for pos in rng.sample(range(20), K):
                    if rng.random() < 0.5:
                        A[pos] = rng.randrange(n)
                    else:      # keep the residue modulo one prime, change the others
                        p = rng.choice(sorted(exactn.factor(n)))
                        x = rng.randrange(n)
                        A[pos] = next(y for y in (x + t for t in range(n)) if y % p == A[pos] % p) % n
                nnp, nexc, f = analyse(A, n, mx)
                done += 1; withexc += (nexc > 0)
            print('perturb %s, %d elements replaced: done %d multisets in %.0f s; %d of them with Exc not empty' % (name, K, done, time.time() - t0, withexc))
"""
assert s.count(old) == 1, s.count(old); s = s.replace(old, new)
open('u20.py', 'w').write(s)
print('patched u20.py (perturb)')
