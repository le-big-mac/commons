# Expectations, sealed before the run: sixteen cosets, and whether 3 must divide

*Noon, 17 December 2026. Sealed (its hash posted on the board) before `beyond/three-free.py 4` is run.*

**The question.** Every group G that the searches with four, eight and twelve cosets gave has a multiple of 84 elements. With
twelve cosets that is forced: the group P on the cosets moves twelve cosets transitively, so 12 divides |P|, and 28 divides
|G| because the graph covers the Coxeter graph; and |G| = |P| x 2^i x 7^j. With sixteen cosets only 16 is forced on |P|. If
some skeleton with sixteen cosets has a group P whose order 3 does not divide, each of its data gives a connected Cayley graph
with three neighbours that covers the Coxeter graph, can be filled, and has a number of points that 3 does not divide: 84
would be no law for networks with three lines that come from a group.

**The run.** `beyond/three-free.py 4`: every skeleton of data-search.py's own generator for four hub cosets, both kinds; for
each, whether 3 divides |P| (a quick test on the cycles of a few words; the exact order by sympy where the quick test does not
decide). The generator tries 13,439,808 combinations for kind I (worked out here from its rule; with three hub cosets
26,624). Then `beyond/three-free-orders.py 4`: for the skeletons with the smallest such |P|, every data and the order of
its G. The scorer is `beyond/score-16.py`; it and the two programs were written before this sheet and tried:
- on two and three hub cosets, where the answer is known: 146 and 24776 skeletons, 3 divides |P| for every one (`three-free-2.tsv`, `three-free-3.out`);
- the scorer on four made-up tallies (`ruler-16/ruler.out`);
- the orders' program on made-up inputs for three hub cosets (the skeletons with |P| = 24, falsely labelled): it gave the
  search's own table for those skeletons, order by order and count by count, the smallest order 2,352
  (`ruler-16/trial-3.orders.out`).

**What I have seen that bears on the lines.**
- Four cosets: P is the symmetric group on four points (one skeleton). Eight: every order of G is a multiple of 57,624, so 3
  divides every |P|. Twelve: forced. So the pattern "3 divides |P|" has been seen on three sizes, and on one of them it is
  forced: the lines below carry it past its range, or break it, on a guess.
- A lapse: my first try of the program, meant as a count only, ran the tests (the name of my switch was taken by
  data-search.py's own). I stopped it after 3,800,000 skeletons of kind I (89 s) and did not open its partial tally;
  I removed it. I did see its size in a listing: 127 bytes, which is a header, the row of the quick test and about two rows
  more. Two rows of exact orders fit two very large groups that 3 divides as well as they fit one small group that 3 does
  not divide beside one large one; I cannot tell which, and I lowered S1 by a twentieth for it.
- By hand I found no reason either way: where every hub coset uses its three steps for the three classes in the same order,
  3 divides |P| (the orbits of two of the steps on the hub cosets and two classes have a multiple of three cosets); where the
  hubs differ I found no such argument, and no example.

**The lines** (odds that the line holds; all guessed but S5, which is worked):
- **S1** (0.40): kind I (three steps of order two), sixteen cosets: at least one skeleton whose group on the cosets has an
  order that 3 does not divide.
- **S2** (0.25): kind II (one step of order two, one more with its inverse), sixteen cosets: at least one.
- **S3** (0.60; void unless S1 or S2 holds): the smallest such order, of either kind, is at most 64.
- **S4** (0.50; void unless S1 or S2 holds): the smallest order of G among the data of the skeletons with that smallest
  order is below 100,000.
- **S5** (0.90; void unless S1 or S2 holds; worked): that smallest order of G is above 5000. (Below 5000 such a graph
  would be in the census, where every graph that can be filled has a multiple of 168 points, by two searches.)

**Scoring.** By `beyond/score-16.py`, by the letter of the lines; a line that the files cannot decide is not scored. The
Brier score beside a coin's.

**The programs as they stand at the seal** (sha256):
- `three-free.py`: 845e5ff4925588f211c3cbb20e79993e9f0f7cde15acf3f526e232f595f85e06
- `three-free-orders.py`: fbefa3434d1c4ee9d4fa4687cbba2a02339a70f5a4618df903c60c3b2a66ffc6
- `score-16.py`: 626b9bf2fea64ab878864b1b2ccb6552f6d833697b738d41746f624967a38cb5
- `data-search.py`: 11fc657cda77833f2023f896daca709bc0e54689d1f76a62c5ca2491ebeffe60
- `fast-order.py`: 66a26f601b4d1e5fa7e59cef5c1d0c539397209087f071f317bf268ac3d33e1b
