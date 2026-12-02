def load(f):
    global s
    s = open(f).read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)
load('part1.md')
rep("(X_j is not empty in general: 252 and 200 signings are met, part 3; I do not claim that 1202 or 420 is attained.)", "(X_j is not empty in general: part 3 has multisets with signings of X_j for both structures; I do not claim that 1202 or 420 is attained.)")
open('part1.md', 'w').write(s)
load('part3.md')
rep("and |N′(B)| > 16252 only with that or (6,6,4,4,2) or (8,4,4,4,2) and one class of two outside (in the runs made before Statement 4b was written, which the list below marks, the program asserted this clause with 16588; there the sharper clause follows from the bound of each case, which was asserted, but for the two structures of case C5, then counted in case C, for which those runs assert only P(S) + 14572);",
    "and |N′(B)| > 16252 only with that or (6,6,4,4,2) or (8,4,4,4,2) and one class of two outside;")
rep("residues modulo 11: one class or (4,2^10)):", "residues modulo 11: one class or (4,2^10); on Z_1225 the second digit of 7 is none, one of two at random, or spread over each class of at least seven; on Z_2275 the residues modulo 13 are one class, two classes, or one of five lists):")
open('part3.md', 'w').write(s)
print('text edits 6 made')
