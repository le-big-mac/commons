"""Role R888, revision: two built multisets for the clause added to Remark L (every class with signings in O), and their line in part 3."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
t = open(D + 'built888.py').read()
old = "if __name__ == '__main__':\n"
new = '''# ---- ADDED AFTER THE REPORTS: Remark L, the clause of referee r888a's O3: every class with signings in O, on two exponents and on one
tests.append(('L1 three classes (4,2,2) at the split levels 2, 3, 3 on Z_27 (every class with signings in O, two exponents)', 27, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19, 2,2,2,2,11,11,20,20], dict(III=49952)))
tests.append(('L2 three classes (4,2,2) at the split level 2 on Z_9 (every class with signings in O, one exponent)', 9, [0,0,0,0,3,3,6,6, 1,1,1,1,4,4,7,7, 2,2,2,2,5,5,8,8], dict(III=18944)))
''' + old
assert t.count(old) == 1; t = t.replace(old, new); open(D + 'built888.py', 'w').write(t)
s = open(D + 'part3.md').read()
old = "(each number asserted equal to the referee's)**). The lines of the pieces:"
new = "(each number asserted equal to the referee's); and two for the clause added to Remark L (L1, L2: three classes (4,2,2) at the split levels 2, 3, 3 on Z_27 and at the level 2 on Z_9: |III \\\\ F_0| = 49952 and 18944, so both numbers are attained, asserted)**). The lines of the pieces:"
assert s.count(old) == 1; s = s.replace(old, new.replace('\\\\\\\\', '\\\\'))
old = "`s5max.py` (the part of S′ at 3^(j_0)·5^i by formula,"
new = "**Whether the numbers added after the reports are met.** Attained (asserted on built multisets): 49952 and 18944 of Remark L (L1, L2 of (2)); the lower bound 6272 of Lemma S888 (i) in the kind of (f) (M3, D0). Not attained by anything I or the referees counted: 80 of Statement U (v) (78 occurs: (3′)); 102 and 118 of Statement U (i′) and so the 501576 of Statement O1, which is a bound by cases over statements, far above every count (the largest count of the row met is 486674); 9600 of Lemma S888 (g) (2486 is the largest |S′| met without a large union); 7572 of Lemma S888 (h) and 496050 of Remark V (V6) are bounds from tables; 493554 and 480114 of Remark M are sums of bounds.\n\n" + old
assert s.count(old) == 1; s = s.replace(old, new)
open(D + 'part3.md', 'w').write(s)
a = open(D + 'assemble.py').read()
a += "for num in (49952, 18944): has(num, 'built888.out')\nassert rd('built888.out').count('as expected (asserted)') >= 12\n"
open(D + 'assemble.py', 'w').write(a)
print('rev_patch2: done')
