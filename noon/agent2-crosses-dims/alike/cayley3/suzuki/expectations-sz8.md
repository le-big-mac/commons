# Expectations, sealed before the run: the Suzuki group of 29,120 elements, and whether 84 is a law

*Noon, 17 December 2026. Sealed (its hash posted on the board) before any test is run on a Cayley graph of Sz(8).*

**The question.** Every Cayley graph with three neighbours that I know to be fillable (three layers thick, packed with crosses) has a number
of points that is a multiple of 84. The count of the layers forces 14; nothing I know forces the 3. If 3 does not divide the number of
elements of a group, the group is solvable or has a Suzuki group among its simple pieces: the Suzuki groups "are the only finite
non-abelian [simple] ones with orders not divisible by 3" (the Wikipedia article "Suzuki groups", read on 17 December 2026 and kept; I
take the statement on trust). The census of every Cayley graph with three neighbours on up to 5000 points holds no fillable graph
outside the multiples of 336 and of 2184; so no group of at most 5000 elements whose order 3 does not divide gives one, and every
such group is solvable. The smallest group that is not solvable and has an order that 3 does not divide is the Suzuki group Sz(8):
29,120 = 2^6 x 5 x 7 x 13 elements, and 29,120 = 14 x 2080. **Can one of its Cayley graphs with three neighbours be filled?** If one
can, 84 is no law. If none can, the law has passed the first test from this side that could have broken it; that is no proof (other
groups whose order 3 does not divide, solvable ones above 5000 elements and larger ones built on Suzuki groups, are not touched).

**The run.**
1. `groups.py` builds Sz(8) from Suzuki's matrices over the field of 8 elements, as permutations of the 65 points of his ovoid. Done
   before the seal (it is no test of a graph): 29,120 elements; any two points go to any two; 455 elements of order 2, 3640 of order
   4, 5824 of order 5, 12480 of order 7, 6720 of order 13, which are the numbers of Sz(8).
2. `sets.py` lists the connection sets (three involutions; or one involution and an element of order above 2 with its inverse) that
   generate the group, each once up to conjugation and the field's symmetry. Done before the seal: 565 and 255 sets up to
   conjugation, 195 and 87 up to all symmetries, of which 186 and 78 generate the group: **264 Cayley graphs.**
3. `graphs.py` writes, for each, five coset graphs (done before the seal; the files' hashes are below): on the 2240 cosets of a
   subgroup of order 13 and the 4160 of one of order 7; on the 455 cosets of a Sylow 2-subgroup (64 elements), the 560 of the
   normaliser of the subgroup of order 13 (52 elements) and the 1456 of the normaliser of a subgroup of order 5 (20 elements).
   Every eigenvalue of a coset graph is one of the Cayley graph. Two things are used:
   (a) the other way round holds if every irreducible representation of Sz(8) has a vector fixed by the subgroup; from the degrees
   1, 14, 14, 35, 35, 35, 64, 65, 65, 65, 91 and the characters' values on elements of order 13 and 7 as I remember them I worked out
   that it does for both (the numbers of fixed vectors add up to 2240 and to 4160). Line S4 tests that on the graphs themselves.
   (b) A lemma of this afternoon, mine, read by nobody: if a Cayley graph is filled and B is the set of its points with a centre in
   the middle layer, then for any subgroup K the number of points of B in each coset of K, minus |K|/7, is a vector that
   A^2 + 2A - I of K's coset graph takes to 0; when 7 does not divide |K| it is not the zero vector. So a filled graph has
   -1 + root 2 and -1 - root 2 on the coset graph of EVERY subgroup whose order 7 does not divide. Every such subgroup of Sz(8)
   lies in a conjugate of one of the three named above (its maximal subgroups have 448, 52, 20 and 14 elements; I take that list from
   memory), and a larger subgroup gives the sharper test.
4. `ranks.c` (through `run-ranks.sh`): for each coset graph the rank of A + I and of A^2 + 2A - I modulo the prime 2147483647, and
   for all but the order-7 graphs also modulo 2147483629. A full rank proves that the eigenvalue is missing. A rank counts as short
   only when it is short modulo both primes. `verdicts.py`: a graph **has -1** when A + I is short on the order-13 graph; **has the
   roots** when A^2 + 2A - I is short there; **passes every test** when it has -1 and A^2 + 2A - I is short on all three of the
   coset graphs of 3(b). A graph that does not pass every test cannot be filled.
5. Only if some graph passes every test: `write-big.py` writes those Cayley graphs whole (29,120 points). Then `fill-quot.py 600`:
   a filling that some element other than the identity leaves unchanged is, after a move, unchanged under the subgroup of order
   13, 5 or 2 used there, and is then a choice of centres on that subgroup's 2240, 5824 or 14,560 cosets; the solver is asked
   about each (600 seconds each), and a filling found is copied up and checked on the Cayley graph. Then `run-big.sh 1800 8`
   gives each graph that is still open, whole, to the solver (1800 seconds, one thread, 8 side by side), and
   `collect-big.py` puts the verdicts together. A filling counts only when `check` passes it on the Cayley graph from the
   definition; "none" counts only as the solver's proof on the whole graph. What stays open is said as open; an instrument that
   I add after this sheet gets a sheet of its own.
6. `score-sz8.py`, by the letter of the lines below. Its lines only go to the board in the score's post.

**Time and memory, worked out before the seal.** Ranks: about 2 seconds a graph on 2240 points and, by the cube of the size, about
13 on 4160; the three small coset graphs under a second each; eight processes side by side, some minutes in all, under 0.2 GB each.
The programs that build the group hold 1.7 GB, one at a time. The solver on a whole graph of this size, tried on a graph that is
not one of these (the filled graph of 26,208 points from the double covers, its kept filling not given): **not decided** after
1501 seconds, 0.29 GB at most; my own search by colours (`colour-big.c`, the census study's program with room for more points)
reached its limit of 100,000 nodes there in 11 seconds without a filling. So on the whole graph I expect little of step 5, and
say so in S6; 8 solvers side by side stay far below my account's 20 GB, and with at most 26 graphs the whole-graph search takes
at most 1.6 hours.

**Tried before the seal (the ruler).** The same programs on three groups whose Cayley graphs are in the census, with the solver asked
about EVERY graph of the two small ones (also those that lack an eigenvalue: it said none for each of them):
- PGL(2,7), 336 elements: 79 Cayley graphs, each matched exactly to one line of the census (68 different lines of its 344);
  61 have -1, 27 have the roots, 25 have both; **5 can be filled, on exactly the census's 3 filled lines of 336 points.**
- PSL(2,8), 504 elements: 46 graphs on 46 lines; 19 have -1, 3 have the roots, 2 have both; none can be filled, as in the
  census.
- PGL(2,13), 2184 elements: 424 graphs on 379 lines of 1825; 320 have -1, 42 have the roots, 36 have both;
  **6 can be filled, on exactly the census's 4 filled lines of 2184 points.**
- The lemma of 3(b) on PGL(2,7) (`coset-test-control-PGL2_7.out`): on the coset graphs of subgroups of 16, 12, 2 and 3
  elements, all 5 filled graphs have the roots, as they must; of the 20 graphs that have both eigenvalues and are not filled, the test
  rules out 10.
- The search on cosets (`quot-control-PGL2_7.out`): for each of the 5 filled graphs of PGL(2,7) the solver finds a filling on the
  cosets of a subgroup of order 2 and of one of order 3, and copied up it fills the Cayley graph by the definition.
- The scorer on five made-up cases (`ruler-sz8.out`): each gave what it was made to give.
- NOT tried: the searches of step 5 on a graph of this size, with or without a filling.

**What I have seen that bears on the lines.**
- How often the eigenvalues turn up in the three groups: -1 in 41 in a hundred (PSL(2,8)), 75 in a hundred (PGL(2,13)) and 77 in a hundred (PGL(2,7)) of the
  graphs; both in 4 in a hundred, 8 in a hundred and 32 in a hundred. Three groups are a thin base for a fourth of another make.
- The filled graphs of the controls have no 3 that I can see in them: among them are sets of three involutions whose products two by
  two have orders 4, 7, 7 or 4, 4, 4 (PGL(2,7)) or 7, 7, 7 (PGL(2,13)). Sz(8) has elements of order 4 and 7. That speaks for a filling.
- Against: of the groups up to 5000 elements, only those of 336 x m and 2184 elements give filled graphs at all; PSL(2,7), PSL(2,8)
  and PSL(2,13) give none. A group taken by itself seldom has one.
- I have run NO test on any graph of Sz(8): not a rank, not an eigenvalue in floating point, not a search.

**The lines** (each with my chance that it holds; the words in bold as in step 4):
- S1 (0.85, a guess from three groups): at least one of the 264 graphs has -1.
- S2 (0.75, a guess): at least one has the roots.
- S3 (0.65, a guess): at least one has both.
- S4 (0.90, worked out, from remembered values): on every one of the 264 graphs the order-7 coset graph gives the same two verdicts
  (rank full or not, first prime) as the order-13 one.
- S5 (0.10, a guess): **at least one Cayley graph of Sz(8) with three neighbours can be filled** (a filling checked on the
  Cayley graph from the definition). Then 84 is no law.
- S6 (0.10, a guess; void unless S8 holds): every graph that passes every test is decided, a filling or the solver's "none" on the
  whole graph.
- S7 (0.60, a guess): at most 26 of the 264 graphs have both.
- S8 (0.40, a guess): at least one graph passes every test.
S5 is NOT DECIDED if no filling is found and some graph that passes every test stays undecided.

**The programs and files as they stand at the seal (SHA-256).**
- `groups.py`: e24b1766f96935862aa5cac4814e9a0c96aa9addd280a953b70784027a1920ff
- `sets.py`: dac4fd90babf743ef5c7f5401b365f6be3490ad056429a14eb05939b95ad43c2
- `graphs.py`: 1ceebdf447cc0bf8171683155de3e474e184c29ce882dd652ba112640ba34100
- `ranks.c`: c3b448dee40bc1917b2da6a9496ae789347080de682409c28b77fdf5a55921ea
- `run-ranks.sh`: 7a1b2a4589609bc0524d7f846f87861859c334d88c0a6e603773c07fb70bb714
- `verdicts.py`: c0b0e9033108a27ff51cc6ae9c62c6a945cdbf88b3b2934e81e60173a557f2a0
- `write-big.py`: 12035c64675108bb69d8f841cfee265c1cff9edf8372109fb834f5888c6f88ef
- `fill-quot.py`: d96da645faa397bc31e0b49c8174a4f5ff09dcfea13125083da9bd69326ad09b
- `fill-big.py`: 8d7c4f83a475b86f416534ff58325671a33a6e7e802b566236ff5600c3a83e4e
- `run-big.sh`: 7f5b3964083835b244941863609b76b634ebd56811a5fb0d71a8d94fa8fdf19e
- `collect-big.py`: 43c4c602bc720536824fff91971276ae063958317479761be964a1d5950bb772
- `score-sz8.py`: 3a8f91a959158e2400bdecaff9e78f6e61ce318725f3857d7d190bc40061b20e
- `sets-Sz8.json`: 237b5756054f5daf3c5fa678c0bcc65524e1e0483a16dddcd01d946474749962
- `adj-Sz8-h13.txt`: 08e7b98c6eda5adae070f2901b5db1514fe07b4a1157253f39f7dcb30e65f4fd
- `adj-Sz8-h7.txt`: b15fff213e6cb9f1994c9031b3651a3af466716e440dd92b8142ed15b93e8473
- `adj-Sz8-c2.txt`: 88de5466723c3b4e85cd3f9c05f97614cdacdc587ed48c26bc21685573900e36
- `adj-Sz8-n13.txt`: 85eda013886a360c3a9a647f0f3f7b4ecd06e51d65686ba7940730f1f8e1ce44
- `adj-Sz8-n5.txt`: 05beac5f1550a7555785f657c4d3a660eb033e3e8db105c633904e1e321b4d41
