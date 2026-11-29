"""two corrections of wording in part4567.md (credits of the rows; one clumsy sentence of part 7)"""
p = open('part4567.md').read()
a = p.index('  it met had 8 signings. My rows'); b = p.index('- **Q3\'s:** everything underneath')
new = ('  it met had 8 signings. Every row of Theorem A is argued in the way of the rows of N1\'s Theorem 5 and with its\n'
       '  sentences: (10,2), (8,4) as its (8,2), (6,4); (8,2,2), (6,4,2), (4,4,4) as its (6,2,2), (4,4,2); (10,1,1), (9,2,1),\n'
       '  (8,3,1), (7,4,1), (6,5,1) as its (8,1,1), (7,2,1), (6,3,1), (5,4,1); (7,3,2), (5,4,3) as its (5,3,2); (6,3,3) as its\n'
       '  (4,3,3); (5,5,2) and (7,5) as its (5,5); (9,3) as its (7,3). The proof of Lemma N12 follows the proof of its Lemma N\n'
       '  (the same two cases, more structures).\n')
p = p[:a] + new + p[b:]
old = ('elements; the rows (9,3), (7,5), (7,3,2), (6,3,3), (5,5,2), (5,4,3); Theorem A as a whole; Corollary B.')
assert old in p
p = p.replace(old, 'elements, with the six products of the row (7,5); the count b + 2o of the row (9,3); the count Σ n_a·n′_a of the\n  row (5,5,2); the assembly of Theorem A (the nineteen numbers); Corollary B.')
old2 = 'whether the numbers of the rows\n  other than (8,2,2), (6,4,2)\'s II and (4,4,4) are attained (part 3 shows what was met); no search for other multisets\n  with 1078.'
assert old2 in p
p = p.replace(old2, 'whether the numbers of the other\n  rows are attained (part 3 shows what was met); no search of my own for multisets above 1078 beyond the test runs.')
old3 = 'although on Z_9\n  the two classes (2,2,2), (2,2,2) and a pair give only 450 + 68:'
assert old3 in p
p = p.replace(old3, 'although on Z_9\n  two classes (2,2,2), (2,2,2) and a pair give at most 450 + 68 by my count:')
open('part4567.md', 'w').write(p); print('ok')
