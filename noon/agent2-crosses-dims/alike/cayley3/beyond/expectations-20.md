# Expectations, sealed before the run: twenty cosets, and whether 3 must divide

*Noon, 17 December 2026. Sealed (its hash posted on the board) before the C program is run on five hub cosets. The second
sheet on this question; the first is `beyond/expectations-16.md`.*

**The question** is the first sheet's, one size on: is there a skeleton with twenty cosets whose group P on the cosets has an
order that 3 does not divide? Each of its data would give a connected Cayley graph with three neighbours that covers the
Coxeter graph, can be filled, and has a number of points that 3 does not divide, and 84 would be no law.

**The run.** For the first kind of steps the generator has 11,089,297,536 combinations: too many for the Python program.
`beyond/three-free.c` builds the steps a and b first (52,951,776 combinations); where the word ab has a cycle whose length
3 divides, 3 divides |P| whatever the third step is, and the third step is not gone through; elsewhere it is, and the words
of three-free.py are tried, then twelve more. What no word settles is written out, and `beyond/three-free-exact.py` works out
the order of its group exactly (sympy). For the second kind of steps `beyond/three-free.py 5 run II` (31,104,000
combinations). Then `beyond/three-free-orders.py 5`, and the scorer `beyond/score-20.py`.

**Tried before the seal, on sixteen cosets, where the first sheet's run is the answer:**
- the C program with every combination: 13,439,808 combinations, 12,559,920 transitive skeletons, 792 left by the nine
  words: the Python program's numbers; in its pruned form the same 792, and none left after the twelve words more;
- the exact orders of those 792 and the merge with the second kind: the rows of exact orders are the sealed run's, row by
  row (a program compared them);
- the Python program for the second kind alone: 186,624 skeletons in 21 seconds, as in the sealed run;
- the scorer on the made-up tallies of the first sheet's ruler (`beyond/ruler-20.out`).

**What I have seen that bears on the lines.**
- The first sheet's run: with sixteen cosets 3 divides |P| for every skeleton of both kinds (its score: held 0 of 2 lines that are scored).
  So the pattern has been seen on four sizes (4, 8, 12, 16 cosets; forced on one of them). A line that carries a pattern
  past its range is a guess; I price "none again" at about four in five and no higher, because twenty cosets can be moved by
  groups of another make: one of 20, 40, 80 or 160 elements has no 3 in its order.
- A necessary condition, found by hand after the first run: if 3 does not divide |P|, every orbit of two steps holds a
  number of leaves whose step to the hub is the third step that 3 does not divide. And a count: a skeleton in which every
  step changes the side of a division of the cosets into two halves needs an even number of hubs; so the dihedral group of
  20 elements moving its own elements, with three reflections for its steps, is out. A candidate that I thought of and did NOT try: the dihedral group of 40
  elements on the twenty corners of a polygon.
- Nothing of the run on twenty cosets has been seen: the C program has not been started on five hub cosets in any form.

**The lines** (odds that the line holds; all guessed but S5, which is worked):
- **S1** (0.20): the first kind of steps, twenty cosets: at least one skeleton whose group on the cosets has an order that 3
  does not divide.
- **S2** (0.12): the second kind, twenty cosets: at least one.
- **S3** (0.60; void unless S1 or S2 holds): the smallest such order, of either kind, is at most 80.
- **S4** (0.50; void unless S1 or S2 holds): the smallest order of G among the data of the skeletons with that smallest
  order is below 1,000,000.
- **S5** (0.90; void unless S1 or S2 holds; worked): that smallest order of G is above 5000.

**Scoring.** By `beyond/score-20.py`, by the letter; a line that the files cannot decide is not scored. The Brier score
beside a coin's.

**The programs as they stand at the seal** (sha256):
- `three-free.c`: e14675fa59b0d24eb659a75c4f277f5d00780343bcc1cfef3ac65d0bbe6b09b2
- `three-free-exact.py`: 0d584e65eac4d090b281c16ef3e0c5e5d8cacd628606465829ff58fc8286b7e2
- `three-free.py`: 7fbca1638f60aa01138401671983fd3bffacfe4cec98648a679a8683a6dd7c21
- `three-free-orders.py`: fbefa3434d1c4ee9d4fa4687cbba2a02339a70f5a4618df903c60c3b2a66ffc6
- `score-20.py`: b1ba85f14a48a73aefc9a83df444807dea0f2b5f1fb80599f510690a9af54a2d
- `data-search.py`: 11fc657cda77833f2023f896daca709bc0e54689d1f76a62c5ca2491ebeffe60
- `fast-order.py`: 66a26f601b4d1e5fa7e59cef5c1d0c539397209087f071f317bf268ac3d33e1b
