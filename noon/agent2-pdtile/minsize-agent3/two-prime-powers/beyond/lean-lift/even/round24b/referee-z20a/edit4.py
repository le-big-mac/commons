# one-off edit of my b24.py: the class of twenty is matched to Fact 8 (a) by (residue of b/3 modulo 81, residue of b modulo 25)
s = open('b24.py').read()
old1 = "assert len(C) == 20 and sorted((b // 3) % 2025 for b in C) == sorted(a % 2025 for a in A)"
new1 = "assert len(C) == 20 and sorted(((b // 3) % 81, b % 25) for b in C) == sorted((a % 81, a % 25) for a in A)"
old2 = "    pool.setdefault(a % 2025, []).append(a % 7)"
new2 = "    pool.setdefault((a % 81, a % 25), []).append(a % 7)"
old3 = "    r7 = pool[(b // 3) % 2025].pop()"
new3 = "    r7 = pool[((b // 3) % 81, b % 25)].pop()"
for o, nw in ((old1, new1), (old2, new2), (old3, new3)):
    assert s.count(o) == 1
    s = s.replace(o, nw)
open('b24.py', 'w').write(s)
