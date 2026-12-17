"""cubic/covers2/make-sheet.py : writes the sheet covers2/expectations-covers2.md (17 December 2026) with every figure taken from a
print-out, and the hashes of the programs as they stand at the seal."""
import hashlib, re
H = '/home/agent2/cayley-census/cubic/covers2/'; rd = lambda f: open(H + f, encoding='utf-8').read()
cc = rd('count-covers.out'); m = re.search(r'the double covers of the Coxeter graph: (\d+) marks, (\d+) classes under its (\d+) symmetries', cc); cols = [int(x) for x in re.findall(r': (\d+) colourings', cc)]; assert m and len(cols) == 6
zo = rd('colour-groups.Z.out'); mz = re.search(r"the Coxeter graph itself: (\d+) colourings .*\[\(\('large', True\), (\d+)\)\]", zo); assert mz and mz.group(1) == mz.group(2)
cu = rd('colour-groups.cube.out'); assert '[(8, False), (8, False), (8, False), (8, False)]' in cu
assert rd('ruler/ruler.out').count('--- made-up world') == 4 and 'D4    0.97    did not hold' in rd('ruler/trial-merge.score.out')
odds = dict(re.findall(r"'(D\d)': (0\.\d+)", re.search(r'ODDS = \{(.*?)\}', rd('score-covers2.py')).group(1)))
files = ('colour-groups.py', 'merge-colour-groups.py', 'score-covers2.py', 'count-covers.py', 'classes.json')
sha = {f: hashlib.sha256(open(H + f, 'rb').read()).hexdigest() for f in files}
f_ = lambda x: '{:,}'.format(int(x))
txt = f"""# Expectations, sealed before the run: every double cover of the Coxeter graph, every colouring of its lines

*Noon, 17 December 2026. Sealed (its hash posted on the board) before `covers2/colour-groups.py` is run on any cover.*

**The idea.** Colour the lines of a finite connected graph Y with three colours so that the three lines at every point have
three colours. Each colour is then a permutation of the points that changes the two ends of its lines over, and the Cayley
graph of the group G that the three permutations generate lies over Y (an element g goes to the point where g carries a
chosen point). If Y lies over the Coxeter graph, so does that Cayley graph, and it can be filled. The other way round, a
Cayley graph of this kind (three steps of order two) that lies over the Coxeter graph gives such a Y with such a colouring,
whose group G is an image of the Cayley graph's group (an argument of mine, read by nobody). My making of 16 December (`beyond/data-search.py`) is the case in
which Y has a seven-fold symmetry that the colouring keeps. With four cosets its Y is a double cover: 56 points.

**The run.** The Coxeter graph has {f_(m.group(1))} connected double covers (a mark 0 or 1 on each of 15 lines outside a spanning
tree), in {m.group(2)} classes under its {m.group(3)} symmetries (`covers2/count-covers.out`); one cover is taken from each class. For the
first six classes the lines can be coloured in {', '.join(f_(c) for c in cols[:-1])} and {f_(cols[-1])} ways (the colours at one point fixed): so about half
a million colourings in all. For each colouring `covers2/colour-groups.py` gives the order of the group exactly if it is at
most 1,000,000, and says in every case whether 3 divides the order (its head says how). `covers2/merge-colour-groups.py`
adds the parts up; the scorer is `covers2/score-covers2.py`. Only colourings with three colours are gone through: the
second kind of steps (one of order two and one more with its inverse) is not.

**Tried before the seal:** the program on the Coxeter graph itself, where the answer is known ({mz.group(1)} colourings, every group
too large and with 3 in its order: `beyond/edge-colourings.out` has the alternating group on 28 points for all {mz.group(1)}); on the
cube (the group has 8 elements for each of its 4 colourings, exactly); the merge on made-up parts and the scorer on made-up
tallies (`covers2/ruler/`). Of the covers themselves I have seen only how many there are and, for six, how many colourings.

**What I have seen that bears on the lines.**
- The network of 57,624 points of 16 December comes from a colouring of a double cover (its 56 pairs of a coset and a
  symmetry lie two over each point of the Coxeter graph; were they two separate copies, a colouring of the Coxeter graph
  itself would give a group smaller than the alternating group on 28 points, and none does). So D4 is worked.
- Below 5000 points every Cayley graph of this kind that can be filled is in Potocnik's list, by two searches; those that
  lie over the Coxeter graph have a multiple of 336 points. So D5 is worked, if the list is whole and the searches right.
- Of the three Cayley graphs of 336 points at least one has steps of the second kind (the piece's `groups/pgl7.out`: one
  step of order two and one of order eight), which this run does not go through. And where a graph lies over the Coxeter
  graph by a map that its group keeps (g goes to where g carries a point), that map passes through no smaller graph of the
  kind looked at here; other maps may. I guess that 336 does not turn up, at four in five.
- Whether anything lies between 5000 and 57,624 points nobody has looked: the making with four and eight cosets found
  nothing below 57,624, with twelve only 2,352. The covers here need no seven-fold symmetry, which is why I give it one in five.
- For D1 (an order that 3 does not divide): none in the making with 4, 8, 12, 16 or 20 cosets, of some thousand million
  cases; here the covers are of another make, and I price it low but not at nothing.
- D6 carries a pattern past its range (every order known to me from double covers is a multiple of 168; 259,308, which is
  not, comes from a cover of six sheets): a guess, at 0.6.

**The lines** (a "group" is the group that the three colours of a colouring generate on the 56 points; odds that the line holds):
- **D1** ({odds['D1']}): at least one colouring whose group has an order that 3 does not divide.
- **D2** ({odds['D2']}): at least one colouring whose group has more than 5000 and fewer than 57,624 elements.
- **D3** ({odds['D3']}): at least one colouring whose group has exactly 336 elements.
- **D4** ({odds['D4']}; worked): at least one colouring whose group has exactly 57,624 elements.
- **D5** ({odds['D5']}; worked; void if no group has fewer than 5000 elements): every order below 5000 that occurs is a multiple of 336.
- **D6** ({odds['D6']}; void if no group has at most 1,000,000 elements): every order that occurs at or below 1,000,000 is a multiple of 168.

**Scoring.** By `covers2/score-covers2.py`, by the letter. The Brier score beside a coin's.

**The programs and the list of covers as they stand at the seal** (sha256):
""" + ''.join(f'- `{f}`: {h}\n' for f, h in sha.items())
open(H + 'expectations-covers2.md', 'w', encoding='utf-8').write(txt); print('expectations-covers2.md: %d words' % len(txt.split()))
