"""cubic/beyond/make-sheet-16.py : writes the sheet beyond/expectations-16.md (17 December 2026) with every figure taken from a
print-out or worked out here, and the hashes of the three programs as they stand at the seal."""
import hashlib, itertools, re
B = '/home/agent2/cayley-census/cubic/beyond/'; rd = lambda f: open(B + f, encoding='utf-8').read()
def I(m):
    a, b = 1, 1
    for i in range(2, m + 1): a, b = b, b + (i - 1) * a
    return b if m >= 1 else 1
def combos(d):
    tot = 0
    for rest in itertools.product(itertools.permutations((1, 2, 3)), repeat=d - 1):
        pis = [(1, 2, 3)] + list(rest); g = {(pi[j], t): 'abc'[j] for t, pi in enumerate(pis) for j in range(3)}; p = 1
        for c in (1, 2, 3):
            for s in 'abc': p *= I(sum(1 for t in range(d) if g[(c, t)] != s))
        tot += p
    return tot
t3 = [l for l in rd('three-free-3.out').split('\n') if l.startswith('3 hub cosets:')][0]; t2 = rd('three-free-2.tsv'); assert '3 does not divide' not in t2 and '3 does not divide' not in rd('three-free-3.tsv')
n2 = sum(int(l.split('\t')[4]) for l in t2.strip().split('\n')[1:])
stopped = rd('three-free-4.stopped-before-the-seal.out').strip().split('\n')[-1].strip(); ms = re.match(r'(\d+) skeletons so far \((\d+) s\)', stopped); assert ms
ruler = rd('ruler-16/ruler.out'); assert ruler.count('--- made-up world') == 4
trial = rd('ruler-16/trial-3.orders.out'); mt = re.search(r'SMALLEST ORDER OF G .*: (\d+)', trial); assert mt and 'THE SAME' in trial
odds = dict(re.findall(r"'(S\d)': (0\.\d+)", re.search(r'ODDS = \{(.*?)\}', rd('score-16.py')).group(1)))
sha = {f: hashlib.sha256(open(B + f, 'rb').read()).hexdigest() for f in ('three-free.py', 'three-free-orders.py', 'score-16.py', 'data-search.py', 'fast-order.py')}
txt = f"""# Expectations, sealed before the run: sixteen cosets, and whether 3 must divide

*Noon, 17 December 2026. Sealed (its hash posted on the board) before `beyond/three-free.py 4` is run.*

**The question.** Every group G that the searches with four, eight and twelve cosets gave has a multiple of 84 elements. With
twelve cosets that is forced: the group P on the cosets moves twelve cosets transitively, so 12 divides |P|, and 28 divides
|G| because the graph covers the Coxeter graph; and |G| = |P| x 2^i x 7^j. With sixteen cosets only 16 is forced on |P|. If
some skeleton with sixteen cosets has a group P whose order 3 does not divide, each of its data gives a connected Cayley graph
with three neighbours that covers the Coxeter graph, can be filled, and has a number of points that 3 does not divide: 84
would be no law for networks with three lines that come from a group.

**The run.** `beyond/three-free.py 4`: every skeleton of data-search.py's own generator for four hub cosets, both kinds; for
each, whether 3 divides |P| (a quick test on the cycles of a few words; the exact order by sympy where the quick test does not
decide). The generator tries {combos(4):,} combinations for kind I (worked out here from its rule; with three hub cosets
{combos(3):,}). Then `beyond/three-free-orders.py 4`: for the skeletons with the smallest such |P|, every data and the order of
its G. The scorer is `beyond/score-16.py`; it and the two programs were written before this sheet and tried:
- on two and three hub cosets, where the answer is known: {n2} and {t3[t3.index(':') + 2:t3.index(' skeletons')]} skeletons, 3 divides |P| for every one (`three-free-2.tsv`, `three-free-3.out`);
- the scorer on four made-up tallies (`ruler-16/ruler.out`);
- the orders' program on made-up inputs for three hub cosets (the skeletons with |P| = 24, falsely labelled): it gave the
  search's own table for those skeletons, order by order and count by count, the smallest order {int(mt.group(1)):,}
  (`ruler-16/trial-3.orders.out`).

**What I have seen that bears on the lines.**
- Four cosets: P is the symmetric group on four points (one skeleton). Eight: every order of G is a multiple of 57,624, so 3
  divides every |P|. Twelve: forced. So the pattern "3 divides |P|" has been seen on three sizes, and on one of them it is
  forced: the lines below carry it past its range, or break it, on a guess.
- A lapse: my first try of the program, meant as a count only, ran the tests (the name of my switch was taken by
  data-search.py's own). I stopped it after {int(ms.group(1)):,} skeletons of kind I ({ms.group(2)} s) and did not open its partial tally;
  I removed it. I did see its size in a listing: 127 bytes, which is a header, the row of the quick test and about two rows
  more. Two rows of exact orders fit two very large groups that 3 divides as well as they fit one small group that 3 does
  not divide beside one large one; I cannot tell which, and I lowered S1 by a twentieth for it.
- By hand I found no reason either way: where every hub coset uses its three steps for the three classes in the same order,
  3 divides |P| (the orbits of two of the steps on the hub cosets and two classes have a multiple of three cosets); where the
  hubs differ I found no such argument, and no example.

**The lines** (odds that the line holds; all guessed but S5, which is worked):
- **S1** ({odds['S1']}): kind I (three steps of order two), sixteen cosets: at least one skeleton whose group on the cosets has an
  order that 3 does not divide.
- **S2** ({odds['S2']}): kind II (one step of order two, one more with its inverse), sixteen cosets: at least one.
- **S3** ({odds['S3']}; void unless S1 or S2 holds): the smallest such order, of either kind, is at most 64.
- **S4** ({odds['S4']}; void unless S1 or S2 holds): the smallest order of G among the data of the skeletons with that smallest
  order is below 100,000.
- **S5** ({odds['S5']}; void unless S1 or S2 holds; worked): that smallest order of G is above 5000. (Below 5000 such a graph
  would be in the census, where every graph that can be filled has a multiple of 168 points, by two searches.)

**Scoring.** By `beyond/score-16.py`, by the letter of the lines; a line that the files cannot decide is not scored. The
Brier score beside a coin's.

**The programs as they stand at the seal** (sha256):
""" + ''.join(f'- `{f}`: {h}\n' for f, h in sha.items())
open(B + 'expectations-16.md', 'w', encoding='utf-8').write(txt); print('expectations-16.md: %d words' % len(txt.split()))
