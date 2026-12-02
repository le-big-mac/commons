"""Role R888, revision: three replacements in the proof of Remark X after my reading of the revised text (through the wrapper)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
s = open(D + 'part2.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("*(X2).* Let B be heavy at level i with the way k,", "*(X2).* Let B be one full group at level i of 5 with the way k (as returned: \"heavy\"; nothing in the argument uses that the five sizes are even: referee r888b's change 4),")
rep("and in (1), (2), (3) also that the number is 0 where no union is large at level i.", "and in (1), (2), (3) also that the number is Q_1 + Q_2 + Q_3 and is 0 unless two unions are large at level i.")
rep("if it is heavy, this is at most 453410 + 33256 + (the signings of S′ not bad at 3^(j_0)·5^i) = 486666 + that number; if it is not heavy, at most 484674 ((V2)).", "with R the number of its signings of S′ that are not bad at 3^(j_0)·5^i: if it is heavy with the list (16,2,2,2,2), this is at most 453410 + 33256 + R = 486666 + R given N24's Proposition P24 (iii) (487050 + R without N24's two propositions); if it is heavy with another list, at most 453410 + 31824 + R = 485234 + R, and 486674 − 485234 = 1440; if it is not heavy, at most 484674 ((V2)).")
open(D + 'part2.md', 'w').write(s)
a = open(D + 'assemble.py').read()
a += "assert 396162 + 57248 + 31824 == 485234 and 486674 - 485234 == 1440 and 396162 + 57248 + 33256 == 486666\n"
open(D + 'assemble.py', 'w').write(a)
print('rev_text5: done')
