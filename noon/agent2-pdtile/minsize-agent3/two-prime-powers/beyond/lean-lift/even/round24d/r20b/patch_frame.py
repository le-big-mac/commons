"""one-off edit of frame24.py: also keep A(B) (bad at some e > 1 prime to 15, outside F_0) and Pure_1(B) (bad at 5)"""
s = open('frame24.py').read()
a = "    F0 = np.zeros(N, dtype=bool); NP = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)\n"
assert s.count(a) == 1
s = s.replace(a, a + "    AB = np.zeros(N, dtype=bool); P5 = np.zeros(N, dtype=bool); n5 = {}\n")
a = "        if d % 3: NP[s] = True\n"
assert s.count(a) == 1
s = s.replace(a, a + "        if d % 3 and d % 5 and d > 1: AB[s] = True\n        if d % 3 and d > 1 and set(c.factor(d)) == {5}: n5[d] = s\n")
a = "    NP &= ~F0\n"
assert s.count(a) == 1
s = s.replace(a, a + "    AB &= ~F0\n")
a = "    res = dict(total=total,"
assert s.count(a) == 1
s = s.replace(a, "    pure = {d: int((~F0[s]).sum()) for d, s in n5.items()}\n    for d, s in n5.items(): P5[s] = True\n    P5 &= ~F0\n    res = dict(AB=int(AB.sum()), pure=pure, NB_is_pure_or_A=bool((NP == (P5 | AB)).all()), total=total,")
open('frame24.py', 'w').write(s)
print('patched')
