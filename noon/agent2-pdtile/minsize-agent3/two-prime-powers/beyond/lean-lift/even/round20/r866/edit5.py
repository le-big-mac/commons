s = open('test_x14.py').read()
old = "        assert nr == 0, ('N_5 not empty and a signing outside N_5 and the constants', A, m); st['N_5 not empty'] += 1\n"
new = old + '''        R = sg[N]; R = np.concatenate([R, -R])
        subsets = [rng.sample(range(14), 8) for _ in range(12)]
        byc = {}
        for q, b in enumerate(A): byc.setdefault(b % 5 ** i1, []).append(q)
        small = [q for c in sorted(byc.values(), key=len) for q in c]; subsets += [small[:8], small[-8:]]
        for X in subsets:
            u, cnt = np.unique(R[:, X], axis=0, return_counts=True); mult = int(cnt.max())
            assert mult <= 16, ('more than 16 signings of N\\' with one part on eight elements', A, m, X)
            st['the count 16: subsets of eight tried'] += 1; mx16[n5] = max(mx16.get(n5, 0), mult)
'''
assert s.count(old) == 1
s = s.replace(old, new)
old = "st = Counter(); t0 = time.time(); hist = Counter()"
assert s.count(old) == 1
s = s.replace(old, "mx16 = {}; st = Counter(); t0 = time.time(); hist = Counter()")
old = "print('   |N\\'| when N_5 is empty"
assert s.count(old) == 1
s = s.replace(old, "print('   the count 16: |N_5|: largest number of signings of N\\' with one part on eight elements:', sorted(mx16.items()))\n" + old)
open('test_x14.py', 'w').write(s)
