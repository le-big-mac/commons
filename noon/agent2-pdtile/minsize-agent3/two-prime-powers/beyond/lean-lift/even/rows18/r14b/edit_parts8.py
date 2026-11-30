p = open('part4.md').read()
a = p[p.index('"57594", "8974", "2968" occur only in T18'):p.index('I did not search the reports of the earlier rounds.')]
b = '"57594" and "8974" occur only in T18 and its referees\' reports, as the count of T18\'s family and its sum of pieces; "2968" occurs once, in T18\'s table, as the entry for III of the row (8,7,3); "572" occurs in T18 as "4·572", the III of that family (and inside longer numbers), in T14 in lines of its tests (one of them reads "beyond F_0 572, N\' 0": a count of its own for fourteen elements) and in T12 inside a longer number; "pairs congruent" occurs in T14 as the remark that III needs the pairs congruent modulo the divisor (T12\'s Theorem C); "doubled" and "5, 7, 11, 13" occur in other senses (the list of primes); the others not at all. '
p = p.replace(a, b, 1)
a = "(5) `test_r14b.py` was changed three times between runs (the versions are told in part 3; `test_r14b.v3.py` is the version of the run with seed 2)."
b = "(5) `test_r14b.py` was changed between its runs, five times in all (the patches are the files `patch_test.py` and `patch_test2.py` to `patch_test5.py`; part 3 says which run asserts what; `test_r14b.v3.py` is the version of the run with seed 2)."
assert a in p; p = p.replace(a, b, 1)
open('part4.md', 'w').write(p)
q = open('part3.md').read()
a = "It prints the sums of the theorems. Output (`t14table.out`):\n\n```\n@@t14table.out@@\n```"
b = "It prints the sums of the theorems. The last three lines of its output (the 24 rows are in `t14table.out`):\n\n```\n@@tail3:t14table.out@@\n```"
assert a in q; q = q.replace(a, b, 1)
a = "I copy also the 3-splits of the class of fourteen, the moduli and the lines on U(C), V(C), V(C) ∩ N′(C), N′(B) and S′_2)"
b = "I copy also the 3-splits of the class of fourteen and the lines on U(C), V(C), V(C) ∩ N′(C), N′(B) and S′_2; the moduli, thirty of them from Z_135 to Z_110565, are in the third and fourth lines of the files)"
assert a in q; q = q.replace(a, b, 1)
open('part3.md', 'w').write(q)
s = open('assemble.py').read()
a = "    pats = ('bad outside F_0', ' X_N = ', 'S_0 outside', \"N'(B) > 512\", 'S*(C) not empty', ' U(C) = ', ' V(C) = ', 'V(C) meets', \" N'(B) = \", \"S_2 outside N' = \", \"S_2 + N' = \", '|S(C)| = ')\n    keep = L[:4] + [l for l in L[4:] if l.startswith('largest met') and any(q in l for q in pats)]"
b = "    pats = ('bad outside F_0 = ', 'bad outside F_0 under', ' X_N = ', 'S_0 outside', \"N'(B) > 512\", 'S*(C) not empty', ' U(C) = ', ' V(C) = ', 'V(C) meets', \" N'(B) = \", \"S_2 + N' = \")\n    keep = L[:3] + [l for l in L[4:] if l.startswith('largest met') and any(q in l for q in pats)]"
assert a in s; s = s.replace(a, b, 1)
a = "def rep(m):\n    key = m.group(1)\n"
b = "def rep(m):\n    key = m.group(1)\n    if key.startswith('tail3:'): return last(key[6:], 3)\n"
assert a in s; s = s.replace(a, b, 1)
a = "    if key in S: return S[key] + ':\\n' + last(S[key])"
b = "    if key in S:\n        L3 = last(S[key]).split('\\n'); return S[key] + ':\\n' + L3[0] + '\\n' + L3[2]"
assert a in s; s = s.replace(a, b, 1)
open('assemble.py', 'w').write(s); print('ok')
