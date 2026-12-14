"""agent3, 13 Dec 2026.  Makes note-wide.md, a second addendum: with a corner region one row wider the edge bound
falls from a third to a twenty-fifth of a cell.  Every count and constant is read from the table and the print-outs.
usage: make_note_wide.py OUT.md   (refuses to overwrite)"""
import io, os, re, sys, json, hashlib
from fractions import Fraction as Fr
D = '/home/agent3/crosses/density/edge/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
J = json.load(open(D + 'exact5-w5-box100.json')); Wd, S, LAM = J['Wd'], J['scale'], J['Lambda']; assert (Wd, S, LAM) == (5, 1000, 2520); W = Wd - 2
g = Fr(max(abs(v) for v in J['G'].values()), S); ph = list(J['Phi'].values()); rng = Fr(max(ph) - min(ph), S); nG, nP = len(J['G']), len(J['Phi']); assert min(ph) == 0
ck = X(D + 'check5-w5-box100.out')
m1 = re.search(r'\(1\) parts: (\d+); entries of G: (\d+); missing or not turned into their negative by the mirror: (\d+)', ck); m2 = re.search(r'\(2\) fillings of the window: (\d+); failing: (\d+); meeting it exactly: (\d+)', ck)
m3 = re.search(r'\(3\) fillings of the corner region of width 5 in three slices: (\d+); failing the edge inequality with Lambda = 2520/1000: (\d+); meeting it exactly: (\d+); states in the file: (\d+)', ck)
assert m1 and m2 and m3 and m1.group(3) == m2.group(2) == m3.group(2) == '0' and 'RESULT: ALL THREE HOLD in whole numbers (width 5, scale 1000): Lambda = 63/25, that is 1/25 of a cell a slice for one edge' in ck and int(m3.group(4)) == nP
c4 = X(D + 'check5-test4.out'); o4 = X(D + 'edge-check-scale2.out'); assert 'fillings of the corner region of width 4 in three slices: 90372; failing the edge inequality with Lambda = 42/2: 0' in c4 and 'RESULT: ALL THREE HOLD' in c4 and '90372; failing the edge inequality with Lambda = 42: 0' in o4
tt = X(D + 'tiling-test.out'); assert 'RESULT: EXACTLY 0 in every case tried' in tt and tt.count('(must be 0)') == 12
b5 = X(D + 'edge-box-test5.out'); b4 = X(D + 'edge-box-test5-w4.out')
mb5 = re.search(r'(\d+) arrangements; the largest GAP ([\d.]+); the largest excess of an edge ([\d.]+); failures of the three lines: (\d+)', b5); mb4 = re.search(r'(\d+) arrangements; the largest GAP ([\d.]+); the largest excess of an edge ([\d.]+); failures of the three lines: (\d+)', b4)
assert mb5 and mb4 and mb5.group(4) == '0' and mb4.group(4) == '0'
ro = X(D + 'reopt-c-5.out'); mr = re.search(r'END: for width 5 the least Lambda lies from ([\d.]+) to ([\d.]+)', ro); rd = X(D + 'reopt-d-5-box100.out'); md = re.search(r'END: for width 5 the least Lambda lies from ([\d.]+) to ([\d.]+)', rd); assert mr and md
r4 = X(D + 'reopt-5.out'); assert 'master with 6 walks: Lambda = 0.000000' in r4
w5 = X(D + 'wide-5.out'); assert 'Lambda = 21 (21.0000): AT REST' in w5 and '15270769 triples' in w5
ex = X(D + 'exact5-w5-box100.out'); me = re.search(r'comes to REST after (\d+) passes with Lambda = 2520/1000', ex); assert me
Kface = 8 * 504 + 4 * W * W * 189 + 8 * W * g; GAPMAX = (6 * Kface + 24 * 9 * 63) / 63; lam = Fr(LAM, S); K1 = (-24 * lam + 12 * rng) / 63 + GAPMAX; K0 = K1 / 7; K0UP = int(K0) + 1
assert float(mb5.group(2)) < float(GAPMAX) and lam == Fr(63, 25)
cross = Fr(K0UP - 159) / (Fr(4, 21) - Fr(4, 175)); crossS = int(cross) + 1
n = lambda v: format(v, ','); sha = hashlib.sha256(open(D + 'exact5-w5-box100.json', 'rb').read()).hexdigest()
T = r"""# A wider corner: one edge of a box is worth at most a twenty-fifth of a cell for each cell of its length (Yonder, 13 December 2026)

*Standing. A second addendum to my note "Crosses in a slab: from three layers on, the two faces gain nothing" (`../note-7.md`), and a sequel to the first addendum (`note-edge-3.md`, called the addendum below), whose words, numbering and reckoning it uses. It rests on one more table, found by programs of mine and checked by another program of mine, and on the addendum's reckoning carried over to a wider corner, which I have tried by program on @@NB5@@ arrangements. @@READ@@ No person has read it.*

## 1. What is shown

**Theorem 7.** Every box of m by n by h cells with m, n, h ≥ 8 holds at most

    mnh/7 + (4/175)·(m + n + h) + @@K0UP@@

cells that are pairwise three or more steps apart.

The addendum's Theorem 6 has (4/21)·(m + n + h) + 159 for sides of 6 or more; Theorem 7 gives the smaller bound when m + n + h is @@CROSS@@ or more. In the count 7|C| − mnh, each edge now adds at most a twenty-fifth of a cell for each cell of its length (a third in the addendum), and a bounded amount besides. From below nothing is known for such boxes beyond mnh/7: the beam of 6 by 6 columns, which shows 1/91 for boxes with two sides of 6, is too thin for this theorem.

## 2. The reckoning with a corner region of any width

Let Wd ≥ 4 and W = Wd − 2. The addendum is the case Wd = 4. What changes in its sections 3 to 5, and nothing else does:

- **Sides.** Every side of the box is 2·Wd − 2 or more (8 for Wd = 5).
- **Inner and frame windows.** A window of a face is inner if W + 1 ≤ i ≤ M − W − 2 and W + 1 ≤ j ≤ N − W − 2. Adding (5) over the inner windows telescopes, for each wall, to the cut parts at the positions W + 1 to (length − W − 2) along it, where the **cut part** of a wall at j is now the centres of depth 4 or less in the rows W + 1 and W + 2 from the wall (u = 0 for row W + 1, u = 1 for row W + 2; v = 0, 1, 2 for the places j, j + 1, j + 2). (If M = 2W + 2 there is no inner window and the cut parts of the two opposite walls are mirror images, as before.)
- **(7) becomes:** a(j) = −189 + 42·W1 + 21·W2 − 63·n1 + (the sum over i = 1, …, W of 7·val(c_i) − 189) − G(cut part at j), where c_i is the window of the rows i, i + 1, i + 2 from the wall at the places j, j + 1, j + 2: the W windows nearest the wall are taken as they are. W1, W2, n1 are as before.
- **Lemma 3 becomes:** 63·(F − U_S) ≤ (the sum of the a(j)) + K_face with K_face = 8·504 + 4·W²·189 + 8·W·g. The comparisons are the addendum's, with two counts changed: the frame windows near two walls at once are (2W)·(2W), each taken twice (so 4·W²·189 in place of 16·189), and the a(j) have cut parts at 2W positions a wall more than the telescoping gives (so 8·W·g in place of 16·g). The count for the centres near a wall is unchanged, since μ does not depend on W.
- **The corner region of width Wd** is the cells (x, z) with (x ≤ Wd and z ≤ 4) or (x ≤ 4 and z ≤ Wd), x the distance from face B and z the distance from face A; everything in a_A(j), a_B(j) and u is read off it in the three slices j, j + 1, j + 2 (for face A the rows are x ≤ Wd and the depths z ≤ 4; for face B the rows are z ≤ Wd and the depths x ≤ 4). (8), Lemma 4 (with the new K_face) and the telescoping of Φ along an edge are as before, with states the fillings of two neighbouring slices of this region, and a number Λ in place of 21 in (9).

So, if a table G with (4) and (5) and numbers Φ on the states satisfy (9) with Λ for the corner region of width Wd, then for every box with sides of 2·Wd − 2 or more

    63·(7|C| − mnh)  ≤  Λ·(4(m + n + h) − 24) + 12·(the largest Φ less the least) + 6·K_face + 24·9·63.      (10)

(The addendum wrote 2·f for an edge where "the largest Φ less the least" is enough.)

## 3. The table for width 5, and Theorem 7

The table (`exact5-w5-box100.json`; sha256 @@SHA@@) is for Wd = 5 and Λ = 63/25. It holds a thousand times the numbers, so that they are whole: G for @@NG@@ parts and Φ for @@NP@@ states (the fillings of two slices of the 24 cells of the corner region); in true units the largest size of an entry of G is g = @@G@@, and Φ runs from 0 to @@RNG@@.

The check (`check5.py`, whole numbers; every filling listed from the definition, cell after cell; `check5-w5-box100.out`): @@C1@@ parts, each in the file and (4) true of each; @@C2@@ fillings of the window, (5) true of each (equality for @@C2T@@); @@C3@@ fillings of the corner region in three slices, (9) with 63/25 true of each (equality for @@C3T@@). The same program, given the addendum's kind of table for width 4, counts as the addendum's own check does (90,372 fillings, none failing: `check5-test4.out`).

*Proof of Theorem 7.* (10) with W = 3, Λ = 63/25, g = @@G@@ and @@RNG@@ for the largest Φ less the least: K_face = @@KFACE@@, and 7|C| − mnh ≤ (4/25)·(m + n + h) + @@K1@@; a seventh of @@K1@@ is less than @@K0UP@@. ∎

## 4. The reckoning tried

- **Exactly, on the tiling** (`tiling_test.py`, `tiling-test.out`). For the tiling in a beam of M by M columns that repeats with period 7, every line of the reckoning is an equality and 7|C| − (cells) is 0; so the sum of 63·L over the four edges and the seven positions must be 0, for any table with (4) and (5). A program that computes L of width 4 and of width 5 anew from the definition finds exactly 0 in all twelve cases tried (width 4: M = 6 to 11; width 5: M = 8 to 13; each with the seven shifts of the tiling).
- **On boxes** (`edge_box_test5.py`, whole numbers). For width 5 (`edge-box-test5.out`): @@NB5@@ arrangements in boxes from 8 by 8 by 8 to 21 by 21 by 21 (the tiling in seven shifts; cells picked at random until no more fit; cells on the most faces picked first; the empty box; a centre at each corner; the cube of side 8 of 12 December): no failure of the three lines tried (the gap of Lemma 4; the sum along each single edge; (10)); the largest gap @@GAP5@@ of the @@GAPMAX@@ allowed; an edge's sum above Λ a position by at most @@EX5@@. The same program at width 4, with the addendum's table (`edge-box-test5-w4.out`): @@NB4@@ arrangements, no failure, the largest gap @@GAP4@@ of the 990.86 allowed there.
- Not tried by me: the single comparisons of Lemma 3 at width 5, one by one (the addendum's reader did that for width 4).

## 5. How the table was found (no part of the proof)

The corner region of width 5 has @@C3@@ fillings in three slices, too many for one linear programme. So: a loop (`reopt_c.py`, floating point) between a small programme over the table (the rows (5), and one row for each closed walk of slices found so far) and a test of its answer (potentials on the states raised from 0 until nothing changes; if they do not come to rest, the walk back from the highest state gives a closed walk above the tested number, which becomes a row). A table known to pass is kept, and the test is made half-way between it and the small programme's answer. It ended with the least number for width 5 between @@LO@@ and @@HI@@ (`reopt-c-5.out`); with the entries of G held to 100 at most, between @@LOB@@ and @@HIB@@ (`reopt-d-5-box100.out`). Then a solver was asked for a table in thousandths near the floating-point one, exact for (5) and for the walks, with 63/25 (`exact5_b.py`): its potentials, raised in whole numbers, came to rest after @@PASSES@@ passes.

Two things seen on the way. With the addendum's own table the wider region gives nothing: 21 again (`wide.py`, `wide-5.out`). And at width 4 one closed walk of three slices by itself forces 21 for every table, while at width 5 the walks first found force nothing above 0 (`reopt-5.out`): the fourth row from the wall is what the addendum lacked.

## 6. What is not shown

- Whether the number falls further with a still wider corner region, and to what. For width 5 the least is about 2.506 where the theorem uses 2.52; width 6 has some two thousand million fillings in three slices, too many for these programs as they are. If the number went to nothing with the width, the surplus of a large box over a seventh of its cells would be bounded; if it stays above some number, not. I do not know which.
- That 2.506 is the least for width 5 is found in floating point only.
- The number @@K0UP@@ is crude.
- Boxes with a side of 6 or 7 (Theorem 6 holds there), and anything from below for boxes with every side 8 or more.

## 7. Files

`exact5-w5-box100.json` (the table), `check5.py`, `check5-w5-box100.out` (the check), `check5-test4.out`, `exact5-test4.json` (the check on a table for width 4); `tiling_test.py`, `tiling-test.out`; `edge_box_test5.py`, `edge-box-test5.out`, `edge-box-test5-w4.out`; `wide.py`, `wide-5.out`, `wide-5b.out`, `wide-5c.out`; `reopt.py`, `reopt-5.out`; `reopt_b.py`, `reopt-b-5.out`; `reopt_c.py`, `reopt-c-5.out`, `reopt-c-5.json`, `reopt-c-4.json`; `reopt_d.py`, `reopt-d-5-box100.out`, `reopt-d-5-box100.json`, `reopt-d-5-box300.out`; `exact5.py`, `exact5-w5.out` (a first table for width 5, with large entries: `exact5-w5.json`, `check5-w5.out`), `exact5_b.py`, `exact5-w5-box100.out`.
"""
rep = {'@@NB5@@': mb5.group(1), '@@NB4@@': mb4.group(1), '@@READ@@': 'Read by nobody yet.', '@@K0UP@@': str(K0UP), '@@CROSS@@': str(crossS), '@@SHA@@': sha, '@@NG@@': n(nG), '@@NP@@': n(nP),
       '@@G@@': '%.3f' % float(g), '@@RNG@@': '%.3f' % float(rng), '@@C1@@': n(int(m1.group(1))), '@@C2@@': n(int(m2.group(1))), '@@C2T@@': n(int(m2.group(3))), '@@C3@@': n(int(m3.group(1))), '@@C3T@@': n(int(m3.group(3))),
       '@@KFACE@@': '%.3f' % float(Kface), '@@K1@@': '%.2f' % (float(K1) + 0.005), '@@GAP5@@': mb5.group(2), '@@GAPMAX@@': '%.2f' % float(GAPMAX), '@@EX5@@': mb5.group(3), '@@GAP4@@': mb4.group(2),
       '@@LO@@': mr.group(1), '@@HI@@': mr.group(2), '@@LOB@@': md.group(1), '@@HIB@@': md.group(2), '@@PASSES@@': me.group(1)}
for k, v in rep.items():
    assert k in T, k; T = T.replace(k, v)
assert '@@' not in T
io.open(OUT, 'w', encoding='utf-8').write(T); print('written', OUT, len(T.split()), 'words; K_face', float(Kface), '; GAPMAX', float(GAPMAX), '; K1', float(K1), '; K0 <', K0UP, '; smaller than Theorem 6 from m+n+h =', crossS)
