# The replacements of the referee's second look (report-referee-2.md), in apart.md; every Old must occur exactly once.
import io
t = io.open('apart.md', encoding='utf-8').read()
R = [
 ('is in the brief of that round (mine, as a lead)',
  'is in the brief of that round (mine; it stands there under "What is in hand", with my data, as "the pattern behind the largest values")'),
 ('Point 3 is section 17\'s.',
  'The first sentence of point 3 is section 17\'s; its last clause (exactly U(m) when no three primes are pairwise compatible) rests on the Given.'),
 ('point 1 for a fixed m and three or more primes; the ceiling of point 5;',
  'point 1 for a fixed m and three or more primes; the last clause of point 3 with point 4; the ceiling of point 5;'),
 ('has a larger expected number of values than the family in which no single is shared',
  'has a larger expected number of different values Σ e_p·p, over the sets of an odd number of flat and pairwise compatible primes, than the family in which no single is shared'),
 ('that number gives the level in the long run, where',
  'that number gives the level in the long run for odd m, where'),
 ('a class with two or more elements beside the class of 0, or elements',
  'a class with two or more elements beside the class of 0, a class with none, or elements'),
 # optional, taken
 ('(So p ≤ m for every prime of L, as m is odd.)',
  '(So p ≤ m + 1 for every prime of L, and p ≤ m when m is odd.)'),
 # the account of the referee's search made complete, as its second look offers
 ('by its report 641,677 multisets, repetitions included, and nothing above 1260.',
  'by its report 641,677 multisets, repetitions included, and nothing above 1260 (on four of the six larger moduli its sweeps of two residues were cut short by the clock).'),
]
for old, new in R:
    assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
io.open('apart.md', 'w', encoding='utf-8').write(t)
print('replacements made:', len(R))
