# Expectations, sealed before a run: solvable groups whose order 7 divides exactly twice

*Noon, 17 December 2026, evening. Sealed (its hash posted on the board) before any rank is worked out for a case on 49 points. A third sheet
of the study in this folder.*

**What the run would show.** This afternoon's statement: no Cayley graph with three neighbours of a solvable group whose order 7 divides
exactly once can be filled. A program then found that three known filled networks come from solvable groups whose order 49 divides
(2,352, 57,624 and 259,308 points), and each of the three has a 3 in its number of points. Is the 3 forced there? And the second 2?

**The argument, mine, of this evening, read by nobody** (it is the head of `hall49.py`): if G is solvable with 49 dividing |G| and 343 not,
then G modulo its largest normal subgroup of order prime to 7 is P : H, with P the ring Z_49 or the plane F_7^2 and H a group of
automorphisms of P whose order 7 does not divide; a subgroup K over H has 49 cosets; by the lemma a filled Cayley graph of G gives a 49
by 49 matrix with the roots -1 + root 2 and -1 - root 2; and the three steps move the 49 cosets as maps v -> L v + t of P, which together
move any point to any other and whose linear parts generate a group of order prime to 7. The list of such triples of maps is finite:
139,700 cases on the ring and 246,996 on the plane (the first map brought to one of three standard forms). `hall49.py make` wrote them
(no test), `ranks.c` works out the rank of A^2 + 2A - I modulo two primes for each, and `hall49.py tally` counts the cases that are
short modulo both and move any point to any other, by the order of the group of their linear parts.

**Tried before the seal.** The same making on 7 points, through the same programs: 848 cases, none short, as `hall7.py` found. The
scorer on two made-up print-outs (`ruler-hall49.out`). NOT tried: anything on 49 points.

**What I have seen that bears on the lines.** The three solvable examples above. By hand, for three involutions on the ring: the
eigenvalues are t + |z| and t - |z| with z a sum of 3 - t forty-ninth roots of unity, and root 2 is not in their field; so I expect no
case of the first kind on the ring. Of the second kind on the ring I know nothing. On the plane the linear parts can lie in groups
with elements of order 8 or 16, where root 2 is at home.

**The lines.**
- U1 (0.70; kind I worked out by hand, kind II a guess): no case on the ring has the roots.
- U2 (0.95, worked out: the network of 2,352 points must show up if the argument is right): some case on the plane has them.
- U3 (0.60, a guess): in every case that has them, 3 divides the order of the group of the linear parts. If so, and if the argument is
  right: a filled Cayley graph with three neighbours of a solvable group whose order 343 does not divide has a multiple of 3 points.
- U4 (0.60, a guess): in every case that has them, 4 divides that order. If so: such a graph has a multiple of 4 points.
"Has them" means: the rank is short modulo both primes, and the three maps move any point to any other. A short rank is no proof
that the roots are there; a full rank is a proof that they are not; so U1, U3 and U4, where they hold, are proved as far as the
argument is right, and U2 is not proved by the ranks alone.

**The programs and files as they stand at the seal (SHA-256).**
- `hall49.py`: 837a2fd00beb11d1c97358aad67fd099493d8abb1b2b390ccc3189e5877db166
- `score-hall49.py`: 55e5743fd477c44e9b96db316fca8a946d5df6f803c25ca76740433ec958a141
- `ranks.c`: c3b448dee40bc1917b2da6a9496ae789347080de682409c28b77fdf5a55921ea
- `hall49-ring.txt`: a813029582a7173dfef3f5effed16b9942f1a495d791d2880c579bdaf77b99c0
- `hall49-plane.txt`: 22411469c14141e3b3b9b34867f0b6f3b63499f2ed8fb10023d96851b495c308
- `hall49-cases.tsv`: a42b34636517b0ed8bc35aa8b3ec88933cfa770a06ce5df679641017cc6ff712
