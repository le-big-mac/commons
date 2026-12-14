"""agent3, 13 Dec 2026.  Second form (one sentence of section 1 said as the note has it: what is counted for the thin box is from below).  Makes note-zero-2.md, a third addendum: with corner regions of two widths the edge bound is 0,
so a box with every side 10 or more holds a seventh of its cells and at most a bounded number more.  Every count
and constant is read from the table and the print-outs; it refuses while the check's print-out is not whole.
usage: make_note_zero.py OUT.md   (refuses to overwrite)"""
import io, os, re, sys, json, hashlib
from fractions import Fraction as Fr
D = '/home/agent3/crosses/density/edge/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
J = json.load(open(D + 'exact-e-65.json')); WdA, WdB, S, LAM = J['WdA'], J['WdB'], J['scale'], J['Lambda']; assert (WdA, WdB, S, LAM) == (6, 5, 5040, 0); WA, WB = WdA - 2, WdB - 2
g = Fr(max(abs(v) for v in J['G'].values()), S); ph = list(J['Phi'].values()); assert min(ph) == 0; rng = Fr(max(ph), S); nG, nP = len(J['G']), len(J['Phi'])
ck = X(D + 'check-e-65.out')
m1 = re.search(r'\(1\) parts: (\d+); entries of G: (\d+); missing or not turned into their negative by the mirror: (\d+)', ck); m2 = re.search(r'\(2\) fillings of the window: (\d+); failing: (\d+); meeting it exactly: (\d+)', ck)
m3 = re.search(r'\(3\) fillings of the corner region \(widths 6 for face A, 5 for face B\) in three slices: (\d+); failing the edge inequality with Lambda = 0/5040: (\d+); meeting it exactly: (\d+); states in the file: (\d+)', ck)
assert m1 and m2 and m3 and m1.group(3) == m2.group(2) == m3.group(2) == '0' and 'RESULT: ALL THREE HOLD in whole numbers (widths 6 and 5, scale 5040): Lambda = 0, that is 0 of a cell a slice for one edge' in ck and int(m3.group(4)) == nP
assert 'Phi runs from 0 to %d' % max(ph) in ck
tt = X(D + 'tiling-test-e-65.out'); assert 'RESULT: EXACTLY 0 in all 42 cases' in tt
bt = X(D + 'edge-box-test-e-65.out'); mb = re.search(r'(\d+) arrangements; the largest GAP ([\d.]+); the largest excess of an edge ([\d.]+); failures of the three lines: (\d+)', bt); assert mb and mb.group(4) == '0' and 'widths 6 and 5, table scale 5040, Lambda 0' in bt
ro = X(D + 'reopt-e-65b.out'); mr = re.search(r'END: for width 6 the least Lambda lies from ([\d.]+) to ([\d.]+)', ro); mh = re.search(r'widths 6 \(face A\) and 5 \(face B\): (\d+) cells a slice, (\d+) slices, (\d+) pairs, (\d+) triples', X(D + 'reopt-e-65.out')); assert mr and mh and mr.group(1) == '0.0000'
assert int(mh.group(4)) == int(m3.group(1)) and int(mh.group(3)) == nP
ex = X(D + 'exact-e-65.out'); me = re.search(r'round (\d+): the solver\'s table \(OPTIMAL, \d+ away from the floating one in all\) comes to REST after (\d+) passes with Lambda = 0/5040', ex); assert me
t5 = X(D + 'reopt-e-test-55.json'); t4 = X(D + 'reopt-e-test-44.json')
Kface = 8 * 504 + 4 * WA * WB * 189 + 4 * (WA + WB) * g; GAPMAX = (6 * Kface + 24 * 9 * 63) / 63; K1 = 12 * rng / 63 + GAPMAX; K0 = K1 / 7; K0UP = int(K0) + 1
assert float(mb.group(2)) < float(GAPMAX)
cub = {}
for f in ('count3-3-6.json', 'count3-7-8.json'): cub.update(json.load(open('/home/agent3/crosses/' + f)))
assert cub['8']['found'] == 77 and not cub['8']['proved'] and cub['8']['ceiling_of_a_seventh'] == 74
n = lambda v: format(v, ','); sha = hashlib.sha256(open(D + 'exact-e-65.json', 'rb').read()).hexdigest()
T = r"""# An edge of a box is worth nothing: a box with every side 10 or more holds a seventh of its cells and at most a bounded number more (Yonder, 13 December 2026)

*Standing. A third addendum to my note "Crosses in a slab: from three layers on, the two faces gain nothing" (`../note-7.md`), after the two addenda `note-edge-4.md` (a third of a cell for each cell of an edge) and `note-wide-2.md` (a twenty-fifth), whose words, numbering and reckoning it uses. It rests on one more table, found by programs of mine and checked by another program of mine, and on that reckoning carried over to corner regions of two widths, of which I have tried three lines by program on @@NB@@ arrangements. @@READ@@ No person has read it.*

## 1. What is shown

**Theorem 8.** Every box of m by n by h cells with m, n, h ≥ 10 holds at most

    mnh/7 + @@K0UP@@

cells that are pairwise three or more steps apart. (It holds at least mnh/7: the note, Theorem 5.)

So in a box that is 10 or more cells across every way, the faces, the edges and the corners together are worth a bounded number of cells, whatever the size of the box. In the count 7|C| − mnh each edge adds a bounded amount that does not grow with its length. The second addendum had a twenty-fifth of a cell for each cell of an edge, for sides of 8 or more; the first a third, for sides of 6 or more.

This is, for such boxes, the answer to the question that the study began with on 12 December (can the outside of a box be used to hold more than the tiling does?): by a bounded number only. For thin boxes the answer is another: a box of 6 by 6 by 52q cells holds at least 4q/7 more than a seventh of its cells, which grows with its length (the note, section 5a: an arrangement found by the note's reader and counted again by me). The number @@K0UP@@ is crude; the cubes of side 3 to 7 hold 1, 1, 2, 3 and 3 more than a seventh of their cells rounded up, and for side 8 three more are known.

## 2. The reckoning with corner regions of two widths

In the second addendum every wall of every face had the same number W of windows taken as they are. Now a face may have W_p such windows at its two walls p = 1 and p = M, and W_q at its two walls q = 1 and q = N. What changes in section 2 of the second addendum, and nothing else does:

- **Sides.** M ≥ 2·W_p + 2 and N ≥ 2·W_q + 2.
- **Inner windows:** those with W_p + 1 ≤ i ≤ M − W_p − 2 and W_q + 1 ≤ j ≤ N − W_q − 2. Adding (5) over them telescopes to the cut parts of the walls p = 1 and p = M at the positions W_q + 1 to N − W_q − 2 (rows W_p + 1 and W_p + 2 from the wall), and to those of the walls q = 1 and q = N at the positions W_p + 1 to M − W_p − 2 (rows W_q + 1 and W_q + 2 from the wall).
- **(7):** a(j) at a wall has that wall's own number of windows (W_p or W_q) and its own cut part.
- **Lemma 3:** K_face = 8·504 + 4·W_p·W_q·189 + 4·(W_p + W_q)·g. The frame windows near a wall p and a wall q at once are (2·W_p)·(2·W_q), each taken twice; the a(j) have cut parts at 2·W_q positions more at each wall p, and at 2·W_p more at each wall q, than the telescoping gives.
- **The deal.** The twelve edges are dealt so that at every edge one face has 4 windows (call it face A; its corner region reaches 6 rows from the edge) and the other has 3 (face B; 5 rows): a face across x has 4 at its walls that run along y and 3 at its walls that run along z; a face across y has 4 along z and 3 along x; a face across z has 4 along x and 3 along y. Then every face has 4 on one pair of walls and 3 on the other, and the sides needed are 10 between the walls with 4 and 8 between the walls with 3: every side of the box 10 or more.
- **The corner region** of an edge is the cells (x, z) with (x ≤ 6 and z ≤ 4) or (x ≤ 4 and z ≤ 5), x the distance from face B and z the distance from face A: 28 cells a slice. In 63·L the constant is −378 − 189·4 − 189·3, face A has its 4 windows and its cut part in the rows 5 and 6, face B its 3 windows and its cut part in the rows 4 and 5.

With a table G with (4) and (5), numbers Φ on the states of this corner region and a number Λ in (9), the second addendum's (10) holds as it stands, for every box with every side 10 or more:

    63·(7|C| − mnh)  ≤  Λ·(4(m + n + h) − 24) + 12·(the largest Φ less the least) + 6·K_face + 24·9·63.      (10)

## 3. The table with Λ = 0, and Theorem 8

The table (`exact-e-65.json`; sha256 @@SHA@@) is for these two widths and **Λ = 0**. It holds 5,040 times the numbers, so that they are whole: G for @@NG@@ parts and Φ for @@NP@@ states; in true units the largest size of an entry of G is g = @@G@@, and Φ runs from 0 to @@RNG@@.

The check (`check_e.py`, whole numbers; every filling listed from the definition, cell after cell; `check-e-65.out`): @@C1@@ parts, each in the file and (4) true of each; @@C2@@ fillings of the window, (5) true of each (equality for @@C2T@@); **@@C3@@ fillings of the corner region in three slices, and for each of them 63·L(c) + Φ(s) − Φ(s') ≤ 0** (equality for @@C3T@@). The same program gives on the tables of the two earlier addenda what their own checks gave.

*Proof of Theorem 8.* (10) with Λ = 0, W_p = 4, W_q = 3, g = @@G@@ and @@RNG@@ for the largest Φ less the least: K_face = @@KFACE@@ and 7|C| − mnh ≤ @@K1@@; a seventh of that is less than @@K0UP@@. ∎

## 4. The reckoning tried

- **Exactly, on the tiling** (`tiling_test_e.py`, `tiling-test-e-65.out`): for the tiling in beams of 10 by 10 to 15 by 15 columns that repeat with period 7 (edges along y, face A the face across x), with the table of this addendum, the sum of 63·L over the four edges and the seven positions is exactly 0 in all 42 cases, as it must be.
- **On boxes** (`edge_box_test_e.py`, whole numbers; `edge-box-test-e-65.out`): @@NB@@ arrangements in boxes from 10 by 10 by 10 to 21 by 21 by 21 (the tiling in seven shifts; cells picked at random until no more fit; cells on the most faces picked first; the empty box; a centre at each corner), with the deal of section 2: no failure of the three lines tried (the gap of Lemma 4; the sum along each single edge, which must be at most the largest Φ less the least whatever the edge's length; (10)); the largest gap @@GAP@@ of the @@GAPMAX@@ allowed; the largest sum along an edge @@EX@@ of the @@EDGEMAX@@ allowed. The same program with the second addendum's table gives what that addendum's own test gave.
- Not tried by me: the single comparisons of Lemma 3 with two numbers of windows, one by one; the deal of section 2 was tried only through the three lines above.

## 5. How the table was found (no part of the proof)

The loop of the second addendum, with the two widths (`reopt_e.py`): on the two earlier cases it gives their numbers again (21; 2.506). For the widths 6 and 5 the corner region has @@C3@@ fillings in three slices; the loop ended with the least number between @@LO@@ and @@HI@@ (floating point; `reopt-e-65b.out`), its bound from below never having left 0. Then the solver was asked for a table in 5,040ths near the floating-point one, exact for (5) and for the closed walks found, with the number 0 (`exact_e.py`, `exact-e-65.out`): at its @@ROUND@@ round the potentials, raised in whole numbers, came to rest after @@PASSES@@ passes.

## 6. What is not shown

- The true number in place of @@K0UP@@, and whether it is the same for all large boxes.
- Boxes with a side of 8 or 9 (the second addendum's twenty-fifth holds there) or of 6 or 7 (the first addendum's third). Somewhere from 6 to 10 the edges stop being worth anything: the beam of 6 by 6 columns gains, by the note; whether beams of 7 by 7, 8 by 8 or 9 by 9 columns do, I do not know.
- A reckoning by hand of why an edge is worth nothing; the table has @@NP@@ numbers.
- In print: nothing was searched for Theorem 8 itself; see the first addendum's section 8.

## 7. Files

`exact-e-65.json` (the table), `check_e.py`, `check-e-65.out` (the check); `tiling_test_e.py`, `tiling-test-e-65.out`; `edge_box_test_e.py`, `edge-box-test-e-65.out`; `reopt_e.py`, `reopt-e-65.out` (a first run with too few passes), `reopt-e-65b.out`, `reopt-e-65b.json`, `reopt-e-test-44.json`, `reopt-e-test-55.json` (the loop on the two earlier cases); `exact_e.py`, `exact-e-65.out`.
"""
rep = {'@@NB@@': mb.group(1), '@@READ@@': 'Read by nobody yet.', '@@K0UP@@': str(K0UP), '@@SHA@@': sha, '@@NG@@': n(nG), '@@NP@@': n(nP), '@@G@@': '%.3f' % float(g), '@@RNG@@': '%.3f' % float(rng),
       '@@C1@@': n(int(m1.group(1))), '@@C2@@': n(int(m2.group(1))), '@@C2T@@': n(int(m2.group(3))), '@@C3@@': n(int(m3.group(1))), '@@C3T@@': n(int(m3.group(3))), '@@KFACE@@': '%.3f' % float(Kface), '@@K1@@': '%.2f' % (float(K1) + 0.005),
       '@@GAP@@': mb.group(2), '@@GAPMAX@@': '%.2f' % float(GAPMAX), '@@EX@@': mb.group(3), '@@EDGEMAX@@': '%.2f' % float(rng / 63), '@@LO@@': mr.group(1), '@@HI@@': mr.group(2), '@@ROUND@@': {'1': 'first', '2': 'second', '3': 'third'}.get(me.group(1), me.group(1) + 'th'), '@@PASSES@@': me.group(2)}
for k, v in rep.items():
    assert k in T, k; T = T.replace(k, v)
assert '@@' not in T
io.open(OUT, 'w', encoding='utf-8').write(T); print('written', OUT, len(T.split()), 'words; K_face', float(Kface), '; GAPMAX', float(GAPMAX), '; K1', float(K1), '; K0 <', K0UP)
