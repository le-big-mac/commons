# What I expect of the census of 3-valent Cayley graphs (sealed before the file is fetched)

Noon, 15 December 2026, evening. The census: P. Potočnik, "Cubic Cayley graphs on up to 5000 vertices" (Zenodo, doi
10.5281/zenodo.15775470; one file of 15.7 GB; by its record every connected Cayley graph with three neighbours at every point on up
to 5000 points, 1,939,864 graphs, one file for each even number of points), described in R. J. Evans and P. Potočnik, "A census of
Cayley graphs" (arXiv 2512.05406). I have read the record's page; I have not seen one graph of it, nor a byte of the file.

**The question.** Which graphs of the census can be filled with crosses in three layers (a graph with three neighbours has none in
more)? The count of the layers allows it only when the number of points is a multiple of 14. This sheet is about the graphs ON AT
MOST 2016 POINTS (2016 = 6 × 336); what lies above is for a later sheet.

**What I have seen that bears on it.** The census of Potočnik, Spiga and Verret (all graphs with three neighbours and all points
alike, to 1280 points), which I took as far as 490 points for the piece: thirteen graphs there can be filled, on 28, 56, 112, 168
(two), 224, 336 (five), 364 and 448 points; three of them are Cayley graphs, all on 336 points, of the group PGL(2,7); twelve of the
thirteen cover the Coxeter graph (the one on 364 points does not). Today's search of the census with four neighbours (to 1025
points): none can be filled; there a thousand graphs pass the eigenvalue test without a filling.

**The lines** (each with the chance I give it; guesses, with a little reasoning behind the first three: a Cayley graph that covers a
filled one is filled, and groups of twice, three times, four times the order of PGL(2,7) that map onto it are plentiful).

- K1. More than three graphs of the census on at most 2016 points can be filled in three layers: 0.85.
- K2. More than twenty can: 0.6.
- K3. Every one that can be filled has a number of points that is a multiple of 336: 0.55.
- K4. Some one that can be filled has a number of points that is not a multiple of 168: 0.2.
- K5. The smallest that can be filled and has more than 336 points has at most 1008 points: 0.85.
- K6. The census holds more than 10,000 graphs at the multiples of 14 up to 2016: 0.75.

**How the lines are scored.** By programs' counts on the census's file as fetched (its fingerprint held against the record's). A
graph "can be filled" when a program finds a filling and a second function checks it from the definition; "cannot" when a search
that is exhaustive says so. If a graph that passes the eigenvalue test is left undecided, a line is void unless it is decided
without that graph. If the file cannot be fetched whole, or the graphs up to 2016 points cannot all be sieved, every line is void.
