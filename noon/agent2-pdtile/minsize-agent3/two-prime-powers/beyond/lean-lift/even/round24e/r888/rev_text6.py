"""Role R888, revision: the two built multisets L1, L2 give the numbers of TRIPLES; |III \\ F_0| is smaller there."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
s = open(D + 'part3.md').read()
i0 = s.index("and two for the clause added to Remark L (L1, L2:"); i1 = s.index("**). The lines of the pieces:", i0)
s = s[:i0] + "and two for the clause added to Remark L (L1, L2: three classes (4,2,2) at the split levels 2, 3, 3 on Z_27 and at the level 2 on Z_9: the triples number 49952 and 18944, so both numbers of the clause are attained, asserted; |III \\ F_0| is 49184 and 16640 there, less than the triples, because a triple with two parts in O of the sums +6 and −6 and a part of sum 0 has the sum 0)" + s[i1:]
old = "Attained (asserted on built multisets): 49952 and 18944 of Remark L (L1, L2 of (2));"
assert s.count(old) == 1
s = s.replace(old, "Attained (asserted on built multisets): 49952 and 18944 of Remark L, as numbers of triples (L1, L2 of (2); the multisets themselves have |III \\ F_0| = 49184 and 16640);")
open(D + 'part3.md', 'w').write(s)
a = open(D + 'assemble.py').read()
a += "for num in (49184, 16640): has(num, 'built888.out')\n"
open(D + 'assemble.py', 'w').write(a)
print('rev_text6: done')
