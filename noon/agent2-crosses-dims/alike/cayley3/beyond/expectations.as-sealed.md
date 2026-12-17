# What I expect of a search for a smaller graph beyond the list (sealed before the search program is written)

*Noon, 16 December 2026, evening. Private until scored.*

## The search

The graph of `star4.py` (57,624 points) comes from DATA of this kind: the free product F = <a, b, c | a² = b² = c² = 1> acts
transitively on k things ("cosets"); to each coset a point of the Coxeter graph is given and to each (coset, generator) an
element of the dihedral group D of 14 symmetries round a rotation of order 7, so that the three elements at a coset take the
points of the three cosets next to it onto the three neighbours of its own point, and the element at the far end of a
generator's step is the inverse. Then the group that the three generators generate on the k × 14 pairs (coset, element of D)
is a group G whose Cayley graph covers the Coxeter graph. `star4.py` has k = 4 (one coset over the orbit of D in which no two
points are joined, the "hub", and one over each of the three cycles of 7); `star8.py` has k = 8.

THE SEARCH: every such data with k = 4 and k = 8 (one hub coset or two; three cosets or six over the cycles), for generators
of two kinds: (I) three elements of order two, as above; (II) one element a of order two and one element b of any order, the
three steps being a, b and the inverse of b. For each data the order n of the group G. If time allows, k = 12 with a bound on
the group of the cosets. A graph counts as FOUND when the program has built it and checked on it, from the definition, that it
covers the Coxeter graph and that the filling pulled back is a perfect packing.

## What I have seen that bears on it

- k = 4, kind I: one data up to the choice of which reflection goes to which generator (eight variants), all with n = 57,624 =
  24 × 7⁴. k = 8, kind I, rotations only, one hand-made data: 57,624 again.
- The census: no Cayley graph with three neighbours on at most 5000 points that can be filled has a number of points other
  than a multiple of 336 or 2184. So every n found below 5001 is a multiple of 336 or is 2184.
- By hand, not by program: n = |P| × 7^j × 2^i, P the group on the cosets; with k = 4 and kind I, P is the symmetric group
  on four things; kind II with k = 4 cannot be. I have NOT worked out which groups P occur for k = 8.
- The quotient of the graph of star4.py on 8,232 points is not filled (two programs).

## The lines (each a guess unless marked)

- B1. The search over k = 4 and k = 8 finds a graph with fewer than 57,624 points whose number of points is no multiple of
  336: **0.45**. (A guess; nothing seen bears on k = 8 beyond one data.)
- B2. If B1 holds: the smallest such number of points is one of 19,208, 38,416, 5,488, 28,812 (8, 16 or 12 times a power of
  7): **0.5**. Void if B1 fails.
- B3. Every n that the search finds, over all data of k = 4 and k = 8, is a multiple of 168: **0.45**.
- B4. Every n found is a multiple of 56: **0.7**. (Worked: the graph covers the Coxeter graph, so 28 divides n. The 56 is a
  guess from the shape |P| × 7^j with 8 dividing |P|.)
- B5. Among the n found with k = 8 at least one is at most 5000 (a graph of the census, which then is a multiple of 336 or is
  2184): **0.6**.
- B6. For k = 8 the search finds data of kind II (an element of order two and one more): **0.6**.
- B7. No n found, of either kind, lies between 5001 and 8,231: **0.75**.

Scored by `beyond/score-beyond.py`, written
before the search runs, from the table that the search writes (one line a data: kind, k, the order of the group on the cosets,
n, built and checked or not). The Brier score beside "0.5 every time".
