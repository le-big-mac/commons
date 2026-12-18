"""patch-readme-after-ninth-2.py -- two wordings of patch-readme-after-ninth.py, read in the built write-up the same hour:
"and so do 27 networks of 14 points" did not say that they can be filled; and the checker's print-out is packed in the public copy.
Every pattern asserted once.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read()
R = [("the group there is no such pattern: the Coxeter graph can be filled, has 28 points and comes from no group, and so do {F14} networks of\n14 points; a section below.) The count of\n",
      "the group there is no such pattern: the Coxeter graph can be filled, has 28 points and comes from no group; and {F14} networks of 14\npoints can be filled, none of which comes from a group; a section below.) The count of\n"),
     ("points fall into at least three kinds under the symmetries (`../reader/check-B-printouts/ninth-look.run-1.printout.txt`). It named a\n",
      "points fall into at least three kinds under the symmetries (`../reader/check-B-printouts/ninth-look.run-1.printout.txt`, packed in the\npublic copy). It named a\n")]
for o, n in R: assert s.count(o) == 1, (s.count(o), o[:70])
t = s
for o, n in R: t = t.replace(o, n)
ast.parse(t)
open(D + 'make-readme-sz8.before-ninth-2.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('two wordings mended in the maker')
