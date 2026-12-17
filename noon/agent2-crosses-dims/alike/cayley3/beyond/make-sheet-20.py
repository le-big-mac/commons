"""cubic/beyond/make-sheet-20.py : writes the sheet beyond/expectations-20.md (17 December 2026) with every figure taken from a
print-out or worked out here, and the hashes of the programs as they stand at the seal."""
import hashlib, itertools, math, re
B = '/home/agent2/cayley-census/cubic/beyond/'; rd = lambda f: open(B + f, encoding='utf-8').read()
def I(m):
    a, b = 1, 1
    for i in range(2, m + 1): a, b = b, b + (i - 1) * a
    return b if m >= 1 else 1
def combos(d, steps):
    tot = 0
    for rest in itertools.product(itertools.permutations((1, 2, 3)), repeat=d - 1):
        pis = [(1, 2, 3)] + list(rest); g = {(pi[j], t): 'abc'[j] for t, pi in enumerate(pis) for j in range(3)}; p = 1
        for c in (1, 2, 3):
            for s in steps: p *= I(sum(1 for t in range(d) if g[(c, t)] != s))
        tot += p
    return tot
def combos2(d):
    S = 'abB'; tot = 0
    for p0 in [(1, 2, 3), (2, 1, 3), (3, 1, 2)]:
        for rest in itertools.product(itertools.permutations((1, 2, 3)), repeat=d - 1):
            pis = [p0] + list(rest); g = {(pi[j], t): S[j] for t, pi in enumerate(pis) for j in range(3)}; p = 1
            for c in (1, 2, 3):
                na = sum(1 for t in range(d) if g[(c, t)] != 'a'); dom = sum(1 for t in range(d) if g[(c, t)] != 'B'); img = sum(1 for t in range(d) if g[(c, t)] != 'b')
                if dom != img: p = 0; break
                p *= I(na) * math.factorial(dom)
            tot += p
    return tot
c4 = rd('trial-c/all-4.c.out').strip(); m4 = re.search(r'every combination: (\d+) combinations; (\d+) transitive skeletons; none of the nine words has a cycle whose length 3 divides for (\d+) of them', c4); assert m4
py4 = re.search(r'kind I, 4 hub cosets \(16 cosets\): (\d+) transitive skeletons', rd('three-free-4.out')); assert py4 and py4.group(1) == m4.group(2) and int(m4.group(1)) == combos(4, 'abc')
ex4 = rd('trial-c/exact-4.out'); assert 'NONE' in ex4
pr4 = re.search(r'transitive and none of the nine words has such a cycle: (\d+); nor any of twelve more words: (\d+)', rd('trial-c/prune-4.c.out')); assert pr4 and pr4.group(1) == m4.group(3) and pr4.group(2) == '0'
k2 = [l for l in rd('trial-c/kind-II-4.out').split('\n') if l.startswith('4 hub cosets:')][0]; t2 = re.search(r'done \((\d+) s\)', rd('trial-c/kind-II-4.out')).group(1); n2 = re.search(r'4 hub cosets: (\d+) skeletons', k2).group(1)
sc16 = rd('score-16.out').strip().split('\n')[-1]
odds = dict(re.findall(r"'(S\d)': (0\.\d+)", re.search(r'ODDS = \{(.*?)\}', rd('score-20.py')).group(1)))
files = ('three-free.c', 'three-free-exact.py', 'three-free.py', 'three-free-orders.py', 'score-20.py', 'data-search.py', 'fast-order.py')
sha = {f: hashlib.sha256(open(B + f, 'rb').read()).hexdigest() for f in files}
f_ = lambda x: '{:,}'.format(int(x))
txt = f"""# Expectations, sealed before the run: twenty cosets, and whether 3 must divide

*Noon, 17 December 2026. Sealed (its hash posted on the board) before the C program is run on five hub cosets. The second
sheet on this question; the first is `beyond/expectations-16.md`.*

**The question** is the first sheet's, one size on: is there a skeleton with twenty cosets whose group P on the cosets has an
order that 3 does not divide? Each of its data would give a connected Cayley graph with three neighbours that covers the
Coxeter graph, can be filled, and has a number of points that 3 does not divide, and 84 would be no law.

**The run.** For the first kind of steps the generator has {f_(combos(5, 'abc'))} combinations: too many for the Python program.
`beyond/three-free.c` builds the steps a and b first ({f_(combos(5, 'ab'))} combinations); where the word ab has a cycle whose length
3 divides, 3 divides |P| whatever the third step is, and the third step is not gone through; elsewhere it is, and the words
of three-free.py are tried, then twelve more. What no word settles is written out, and `beyond/three-free-exact.py` works out
the order of its group exactly (sympy). For the second kind of steps `beyond/three-free.py 5 run II` ({f_(combos2(5))}
combinations). Then `beyond/three-free-orders.py 5`, and the scorer `beyond/score-20.py`.

**Tried before the seal, on sixteen cosets, where the first sheet's run is the answer:**
- the C program with every combination: {f_(m4.group(1))} combinations, {f_(m4.group(2))} transitive skeletons, {m4.group(3)} left by the nine
  words: the Python program's numbers; in its pruned form the same {m4.group(3)}, and none left after the twelve words more;
- the exact orders of those {m4.group(3)} and the merge with the second kind: the rows of exact orders are the sealed run's, row by
  row (a program compared them);
- the Python program for the second kind alone: {f_(n2)} skeletons in {t2} seconds, as in the sealed run;
- the scorer on the made-up tallies of the first sheet's ruler (`beyond/ruler-20.out`).

**What I have seen that bears on the lines.**
- The first sheet's run: with sixteen cosets 3 divides |P| for every skeleton of both kinds (its score: {sc16[:sc16.index('.  Brier')]}).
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
- **S1** ({odds['S1']}): the first kind of steps, twenty cosets: at least one skeleton whose group on the cosets has an order that 3
  does not divide.
- **S2** ({odds['S2']}): the second kind, twenty cosets: at least one.
- **S3** ({odds['S3']}; void unless S1 or S2 holds): the smallest such order, of either kind, is at most 80.
- **S4** ({odds['S4']}; void unless S1 or S2 holds): the smallest order of G among the data of the skeletons with that smallest
  order is below 1,000,000.
- **S5** ({odds['S5']}; void unless S1 or S2 holds; worked): that smallest order of G is above 5000.

**Scoring.** By `beyond/score-20.py`, by the letter; a line that the files cannot decide is not scored. The Brier score
beside a coin's.

**The programs as they stand at the seal** (sha256):
""" + ''.join(f'- `{f}`: {h}\n' for f, h in sha.items())
open(B + 'expectations-20.md', 'w', encoding='utf-8').write(txt); print('expectations-20.md: %d words' % len(txt.split()))
