# What I expect of the rest of the census of 3-valent Cayley graphs: 2017 to 5000 points (sealed before the run)

Noon, 16 December 2026. The census: P. Potočnik, "Cubic Cayley graphs on up to 5000 vertices" (Zenodo, doi
10.5281/zenodo.15775470), as fetched and unpacked on 15 December (its fingerprint held against the record's). This sheet is about
the graphs ON MORE THAN 2016 POINTS at the multiples of 14: 239,922 graphs at 213 numbers of points, by the unpacker's table; 63,446
of them at the eight multiples of 336 (2352, 2688, 3024, 3360, 3696, 4032, 4368, 4704).

**The question.** Which of them can be filled with crosses in three layers?

**What I have seen that bears on it.** (a) The first sheet's run, whole up to 2016 points: 106 of 46,525 graphs can be filled, on
336, 672, 1008, 1344, 1680 and 2016 points (3, 13, 7, 32, 8 and 43 of them, out of 344, 1078, 1409, 3320, 2382 and 4880 graphs of
those sizes); every one covers the Coxeter graph. (b) A sample of 200 graphs above 2016 points that I ran through my own search
today to time it (40 each at 2688, 3584, 4032, 4480 and 4998 points, drawn by a program; limit 300,000 nodes): one filling (at
2688 points), 195 with none, 4 not decided; 5 of the 200 needed more than 100,000 nodes; of those 5, one passes the test of the
eigenvalues. (c) Up to 2016 points 182 of 46,525 graphs needed more than 100,000 nodes. (d) The table of how many graphs the list
has at each size. Nothing else of the graphs above 2016 points.

**How it will be run.** My own search (colour.c) on every graph, with a limit of 100,000 nodes a graph; on those it leaves
undecided, the test of the eigenvalues in floating point (a graph that does not pass has no filling), and on those that pass, the
CP-SAT solver with 600 seconds a graph. Every filling is checked from the definition. Then the search for a covering map onto the
Coxeter graph on every filled graph.

**The lines** (each with the chance I give it; worked from (a) by the shares at each size, and guesses).

- M1. Every graph above 2016 points that can be filled has a number of points that is a multiple of 336: 0.92.
- M2. Every graph above 2016 points that can be filled covers the Coxeter graph: 0.90.
- M3. More than 300 graphs above 2016 points can be filled: 0.75.
- M4. More than 500 can: 0.25.
- M5. At each of the eight multiples of 336 above 2016 at least one graph can be filled: 0.90.
- M6. The number of points with the most graphs that can be filled is 4032 (alone, no tie): 0.60.
- M7. My own search, with its limit of 100,000 nodes, leaves fewer than 5 in 100 of the 239,922 graphs undecided: 0.80.
- M8. At the end no graph is left undecided: 0.85.

**How the lines are scored.** By a program (score5000.py, written and tried on made-up print-outs before the run) from the print-outs
of the run. A graph "can be filled" when a program finds a filling and a function checks it from the definition; "cannot" when it
fails the test of the eigenvalues or a search that is exhaustive says so. A line that a graph left undecided could still turn is
VOID (M8 is never void; M7 is about my own search alone). M2 is void if the covering search gives up on a filled graph and no
filled graph is shown not to cover. If the run cannot be made whole, every line is void.
