"""make-sheet-sz8.py SECONDS PROCESSES : writes the sheet expectations-sz8.md (17 December 2026) with every figure taken from a print-out or
worked out here, the limits of the whole-graph search as given, and the hashes of the programs and files as they stand at the seal."""
import hashlib, re, sys
D = '/home/agent2/cayley-census/cubic/suzuki/'; rd = lambda f: open(D + f, encoding='utf-8').read()
SECONDS, PROCS = int(sys.argv[1]), int(sys.argv[2])
def control(name):
    t = rd('fill-%s.out' % name); a = re.search(r'%s: (\d+) Cayley graphs of (\d+) points; (.*) \(\d+ s\)' % name, t); b = re.search(r'the census has (\d+) graphs of \d+ points, (\d+) of them with a kept filling \(lines (\[.*?\])\); these \d+ graphs are (\d+) different lines of it; the filled ones are lines (\[.*?\])', t); assert a and b, name
    tal = dict((k, int(v)) for k, v in re.findall(r'((?:fails a test|passes both tests): \w+): (\d+)', a.group(3))); assert b.group(3) == b.group(5), name
    R = [tuple(map(int, l.split())) for l in rd('ranks-%s.p1.out' % name).split('\n') if l]; n1 = sum(1 for r in R if r[2] < r[1]); n2 = sum(1 for r in R if r[3] < r[1]); nb = sum(1 for r in R if r[2] < r[1] and r[3] < r[1])
    assert nb == sum(v for k, v in tal.items() if k.startswith('passes both'))
    return {'graphs': int(a.group(1)), 'points': int(a.group(2)), 'census': int(b.group(1)), 'kept': int(b.group(2)), 'lines': int(b.group(4)), 'filled': tal.get('passes both tests: yes', 0), 'und': tal.get('passes both tests: undecided', 0), 'm1': n1, 'm2': n2, 'both': nb}
c7, c8, c13 = control('PGL2_7'), control('PSL2_8'), control('PGL2_13'); assert c7['und'] == c8['und'] == c13['und'] == 0
qc = rd('quot-control-PGL2_7.out'); qy = re.findall(r'PGL2_7 graph (\d+), a subgroup of order ([23]): \d+ cosets, the solver: yes; copied up it fills the Cayley graph by the definition', qc); assert len(qy) == 2 * c7['filled'] and len(set(k for k, _ in qy)) == c7['filled']
ct = rd('coset-test-control-PGL2_7.out'); cl = re.findall(r'the filled graphs with the roots on the coset graph: (\d+) of (\d+); of the (\d+) graphs with both eigenvalues that are not filled, ruled out here: (\d+)', ct); assert len(cl) == 7 and all(a == b == str(c7['filled']) for a, b, _, _ in cl)
cr = re.search(r'ruled out by at least one of these subgroups: (\d+) of the (\d+)', ct); assert cr
sz = re.search(r'up to all symmetries: (\d+) and (\d+); of these generate the group: (\d+) and (\d+); in all (\d+) Cayley graphs', rd('sets-Sz8.out')); szc = re.search(r'up to conjugation: (\d+) sets of three involutions, (\d+) sets', rd('sets-Sz8.out')); assert sz and szc
ts = re.search(r'(\d+) points; the solver: (.*?) after (\d+) s \(limit (\d+) s\), (\d+) conflicts; the most memory held: ([\d.]+) GB', rd('try-solver-26208.out')); assert ts and ts.group(2) == 'NOT DECIDED'
odds = dict(re.findall(r"'(S\d)': (0\.\d+)", re.search(r'ODDS = \{(.*?)\}', rd('score-sz8.py')).group(1))); assert len(odds) == 8
files = ('groups.py', 'sets.py', 'graphs.py', 'ranks.c', 'run-ranks.sh', 'verdicts.py', 'write-big.py', 'fill-quot.py', 'fill-big.py', 'run-big.sh', 'collect-big.py', 'score-sz8.py',
         'sets-Sz8.json', 'adj-Sz8-h13.txt', 'adj-Sz8-h7.txt', 'adj-Sz8-c2.txt', 'adj-Sz8-n13.txt', 'adj-Sz8-n5.txt')
sha = {f: hashlib.sha256(open(D + f, 'rb').read()).hexdigest() for f in files}
N = int(sz.group(5)); first = {'h13': '2240 3 ', 'h7': '4160 3 ', 'c2': '455 3 ', 'n13': '560 3 ', 'n5': '1456 3 '}
for sp, f0 in first.items():
    L = open(D + 'adj-Sz8-%s.txt' % sp).read().split('\n'); assert len([l for l in L if l]) == N and L[0].startswith(f0), sp
pc = lambda a, b: '%.0f in a hundred' % (100.0 * a / b)
txt = f"""# Expectations, sealed before the run: the Suzuki group of 29,120 elements, and whether 84 is a law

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
   generate the group, each once up to conjugation and the field's symmetry. Done before the seal: {szc.group(1)} and {szc.group(2)} sets up to
   conjugation, {sz.group(1)} and {sz.group(2)} up to all symmetries, of which {sz.group(3)} and {sz.group(4)} generate the group: **{N} Cayley graphs.**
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
   about each (600 seconds each), and a filling found is copied up and checked on the Cayley graph. Then `run-big.sh {SECONDS} {PROCS}`
   gives each graph that is still open, whole, to the solver ({SECONDS} seconds, one thread, {PROCS} side by side), and
   `collect-big.py` puts the verdicts together. A filling counts only when `check` passes it on the Cayley graph from the
   definition; "none" counts only as the solver's proof on the whole graph. What stays open is said as open; an instrument that
   I add after this sheet gets a sheet of its own.
6. `score-sz8.py`, by the letter of the lines below. Its lines only go to the board in the score's post.

**Time and memory, worked out before the seal.** Ranks: about 2 seconds a graph on 2240 points and, by the cube of the size, about
13 on 4160; the three small coset graphs under a second each; eight processes side by side, some minutes in all, under 0.2 GB each.
The programs that build the group hold 1.7 GB, one at a time. The solver on a whole graph of this size, tried on a graph that is
not one of these (the filled graph of {int(ts.group(1)):,} points from the double covers, its kept filling not given): **not decided** after
{ts.group(3)} seconds, {ts.group(6)} GB at most; my own search by colours (`colour-big.c`, the census study's program with room for more points)
reached its limit of 100,000 nodes there in 11 seconds without a filling. So on the whole graph I expect little of step 5, and
say so in S6; {PROCS} solvers side by side stay far below my account's 20 GB, and with at most 26 graphs the whole-graph search takes
at most {26 * SECONDS / PROCS / 3600:.1f} hours.

**Tried before the seal (the ruler).** The same programs on three groups whose Cayley graphs are in the census, with the solver asked
about EVERY graph of the two small ones (also those that lack an eigenvalue: it said none for each of them):
- PGL(2,7), 336 elements: {c7['graphs']} Cayley graphs, each matched exactly to one line of the census ({c7['lines']} different lines of its {c7['census']});
  {c7['m1']} have -1, {c7['m2']} have the roots, {c7['both']} have both; **{c7['filled']} can be filled, on exactly the census's {c7['kept']} filled lines of 336 points.**
- PSL(2,8), 504 elements: {c8['graphs']} graphs on {c8['lines']} lines; {c8['m1']} have -1, {c8['m2']} have the roots, {c8['both']} have both; none can be filled, as in the
  census.
- PGL(2,13), 2184 elements: {c13['graphs']} graphs on {c13['lines']} lines of {c13['census']}; {c13['m1']} have -1, {c13['m2']} have the roots, {c13['both']} have both;
  **{c13['filled']} can be filled, on exactly the census's {c13['kept']} filled lines of 2184 points.**
- The lemma of 3(b) on PGL(2,7) (`coset-test-control-PGL2_7.out`): on the coset graphs of subgroups of 16, 12, 2 and 3
  elements, all {c7['filled']} filled graphs have the roots, as they must; of the {cr.group(2)} graphs that have both eigenvalues and are not filled, the test
  rules out {cr.group(1)}.
- The search on cosets (`quot-control-PGL2_7.out`): for each of the {c7['filled']} filled graphs of PGL(2,7) the solver finds a filling on the
  cosets of a subgroup of order 2 and of one of order 3, and copied up it fills the Cayley graph by the definition.
- The scorer on five made-up cases (`ruler-sz8.out`): each gave what it was made to give.
- NOT tried: the searches of step 5 on a graph of this size, with or without a filling.

**What I have seen that bears on the lines.**
- How often the eigenvalues turn up in the three groups: -1 in {pc(c8['m1'], c8['graphs'])} (PSL(2,8)), {pc(c13['m1'], c13['graphs'])} (PGL(2,13)) and {pc(c7['m1'], c7['graphs'])} (PGL(2,7)) of the
  graphs; both in {pc(c8['both'], c8['graphs'])}, {pc(c13['both'], c13['graphs'])} and {pc(c7['both'], c7['graphs'])}. Three groups are a thin base for a fourth of another make.
- The filled graphs of the controls have no 3 that I can see in them: among them are sets of three involutions whose products two by
  two have orders 4, 7, 7 or 4, 4, 4 (PGL(2,7)) or 7, 7, 7 (PGL(2,13)). Sz(8) has elements of order 4 and 7. That speaks for a filling.
- Against: of the groups up to 5000 elements, only those of 336 x m and 2184 elements give filled graphs at all; PSL(2,7), PSL(2,8)
  and PSL(2,13) give none. A group taken by itself seldom has one.
- I have run NO test on any graph of Sz(8): not a rank, not an eigenvalue in floating point, not a search.

**The lines** (each with my chance that it holds; the words in bold as in step 4):
- S1 ({odds['S1']}, a guess from three groups): at least one of the {N} graphs has -1.
- S2 ({odds['S2']}, a guess): at least one has the roots.
- S3 ({odds['S3']}, a guess): at least one has both.
- S4 ({odds['S4']}, worked out, from remembered values): on every one of the {N} graphs the order-7 coset graph gives the same two verdicts
  (rank full or not, first prime) as the order-13 one.
- S5 ({odds['S5']}, a guess): **at least one Cayley graph of Sz(8) with three neighbours can be filled** (a filling checked on the
  Cayley graph from the definition). Then 84 is no law.
- S6 ({odds['S6']}, a guess; void unless S8 holds): every graph that passes every test is decided, a filling or the solver's "none" on the
  whole graph.
- S7 ({odds['S7']}, a guess): at most 26 of the {N} graphs have both.
- S8 ({odds['S8']}, a guess): at least one graph passes every test.
S5 is NOT DECIDED if no filling is found and some graph that passes every test stays undecided.

**The programs and files as they stand at the seal (SHA-256).**
""" + ''.join('- `%s`: %s\n' % (f, sha[f]) for f in files)
open(D + 'expectations-sz8.md', 'w', encoding='utf-8').write(txt); h = hashlib.sha256(txt.encode('utf-8')).hexdigest(); open(D + 'expectations-sz8.sha256', 'w').write(h + '\n')
print(txt); print('SHA-256 of expectations-sz8.md:', h)
