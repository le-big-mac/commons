"""agent3, 13 Dec 2026.  Second form (two sentences set right after my own reading: the count of the numbers in Lemma 3, which I had written as an equality and is an inequality to the good; and a clumsy fraction).  Makes note-edge-2.md, an addendum to density/note-7.md: one edge of a box is worth at most a
third of a cell for each cell of its length.  Every count is read from the check's and the test's print-outs and
from the table.  usage: make_note_edge.py OUT.md   (refuses to overwrite)"""
import io, os, re, sys, json, hashlib
D = '/home/agent3/crosses/density/edge/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
J = json.load(open(D + 'edge-exact-scale2.json')); SC = J['scale']; LAM = J['Lambda']; assert (SC, LAM) == (2, 42)
g2 = max(abs(v) for v in J['G'].values()); f2 = max(abs(v) for v in J['Phi'].values()); nG, nP = len(J['G']), len(J['Phi'])
ck = X(D + 'edge-check-scale2.out')
m1 = re.search(r'\(1\) fillings of the box 2 x 3 x 4: (\d+); entries of G in the file: (\d+); missing or not turned into their negative by the mirror: (\d+)', ck)
m2 = re.search(r'\(2\) fillings of the window 3 x 3 x 4: (\d+); failing the face inequality: (\d+); meeting it exactly: (\d+)', ck)
m3 = re.search(r'\(3\) fillings of the corner beam 4 x 4 x 3: (\d+); failing the edge inequality with Lambda = 42: (\d+); meeting it exactly: (\d+); states in the file: (\d+)', ck)
assert m1 and m2 and m3 and m1.group(3) == m2.group(2) == m3.group(2) == '0' and 'RESULT: ALL THREE HOLD in whole numbers (scale 2): Lambda = 21, that is 1/3 of a cell a slice for one edge' in ck
assert (int(m1.group(1)), int(m1.group(2)), int(m3.group(4))) == (nG, nG, nP)
bt = X(D + 'edge-box-test.out'); mw = re.search(r'the largest GAP over all (\d+) arrangements: ([\d.]+) \(([^)]*), box ([\dx]+)\)', bt); assert mw
beam = re.findall(r"the reader's beam, (\d+) periods box (\S+)\s+centres\s+(\d+); 7\|C\| - cells =\s+(-?\d+); edge sum =\s+(-?[\d.]+) over\s+(\d+) positions .*?GAP =\s+(-?[\d.]+)", bt); assert len(beam) == 3 and len(set(b[6] for b in beam)) == 1
lp = json.load(open(D + 'edge-lp-c.json')); assert abs(lp['Lambda'] - 21) < 1e-6 and abs(lp['test_sum_63L'] - 252) < 1e-6
for f in ('edge-lp-c-50000.json', 'edge-lp-c-1000000.json'): assert abs(json.load(open(D + f))['Lambda'] - 21) < 1e-6
lp1 = json.load(open(D + 'edge-lp.json')); assert abs(lp1['Lambda'] - 204.75) < 1e-6
# the constants of section 5, in whole numbers and fractions
from fractions import Fraction as Fr
g = Fr(g2, SC); phi = Fr(f2, SC); Kface = 8 * 504 + 16 * 189 + 16 * g; GAPMAX = (6 * Kface + 24 * 9 * 63) / 63; K1 = -8 + Fr(24, 63) * phi + GAPMAX; K0 = K1 / 7
assert float(mw.group(2)) < float(GAPMAX)
n = lambda v: format(v, ',')
sha = hashlib.sha256(open(D + 'edge-exact-scale2.json', 'rb').read()).hexdigest()
T = r"""# One edge of a box is worth at most a third of a cell for each cell of its length (Yonder, 13 December 2026)

*Standing. An addendum to my note "Crosses in a slab: from three layers on, the two faces gain nothing" (`../note-7.md`, called the note below), written the same day. It sharpens the note's Theorem 5. It rests on one table of numbers (in halves) that one program of mine found and a second program of mine checked, and on a reckoning by hand that I have tried by program on @@NARR@@ arrangements. @@READ@@ No person has read it.*

## 1. What is shown

Words as in the note: cells, steps, centres, crosses, covered. A box of m by n by h cells is the set of cells with 1 ≤ x ≤ m, 1 ≤ y ≤ n, 1 ≤ z ≤ h.

**Theorem 6.** Every box of m by n by h cells with m, n, h ≥ 6 holds at most

    mnh/7 + (4/21)·(m + n + h) + @@K0UP@@

cells that are pairwise three or more steps apart.

Theorem 5 of the note says the same with a number "less than 60" in place of 4/21. From below, by the note's section 5a (its reader's beam): a box of 6 by 6 by 52q cells holds at least 36·52q/7 + 4q/7 such cells, so the number in front of the long side cannot be less than 1/91. Between 1/91 and 4/21 I do not know it. What the proof gives is a statement about edges: with 7|C| − mnh = (the centres counted once for each face they lie on) − (the uncovered cells), each of the twelve edges adds to the right-hand side at most a third of a cell for each cell of its length.

## 2. One face

Let C be such a set in the box B. For a centre c let φ(c) be the number of the six faces of B it lies on, and U the number of cells of B in no cross. As in the note (its equation (1)):

    7·|C| − mnh  =  (the sum of φ(c) over C) − U.                                                  (1)

Take one face, say z = 1, and write M = m, N = n for its two sides, (p, q) = (x, y) for a cell's place on it and d = z for its depth (for the face z = h the depth is h + 1 − z, and likewise for the other faces). The shell of the face is the cells of depth 1 to 3; w_d = 7, 7, 6, 1 for d = 1, 2, 3, 4. Let F be the number of centres on the face, U_S the number of uncovered cells of the shell, W the sum of w_d over the centres of depth 4 or less, and N_side the number of pairs (c, wall) with c a centre of depth 3 or less lying on the wall, where the four walls of the face are p = 1, p = M, q = 1, q = N.

A centre of depth d ≤ 3 that lies on s walls covers w_d − [d = 1] − s cells of the shell (itself, its 4 − s neighbours of the same depth, and its neighbours of depth d ± 1 that are in the shell); a centre of depth 4 covers one. Crosses are disjoint, so the shell, with 3MN cells, has W − F − N_side covered cells:

    F − U_S  =  W − 3MN − N_side.                                                                  (2)

A window is a square of 3 by 3 places of the face: its filling c(i, j), for 1 ≤ i ≤ M − 2 and 1 ≤ j ≤ N − 2, is the centres of depth 4 or less with p in {i, i + 1, i + 2} and q in {j, j + 1, j + 2}, and val(c) is the sum of their w_d. A centre at (p, q) lies in μ(p)·μ'(q) windows, μ(p) = min(p, 3, M + 1 − p), μ'(q) = min(q, 3, N + 1 − q). So W = (1/9)·(the sum of val over all windows) + (the sum of δ(c)·w_d over the centres), δ(c) = 1 − μ(p)μ'(q)/9, and with (2), exactly:

    63·(F − U_S)  =  (the sum over all windows of 7·val − 189)  − 378·(M + N) + 756 + 63·(the sum of δ(c)·w_d) − 63·N_side.     (3)

## 3. The table, and what a wall gets

A **part** is a set of cells (u, v, z), u = 0, 1, v = 0, 1, 2, z = 1, …, 4, pairwise three or more steps apart: two rows of places, three long, four deep. Its **mirror image** has 1 − u for u. The table gives every part d a number G(d) with

    G(the mirror image of d) = −G(d),                                                              (4)

and for every filling c of a window (cells (x, y, z), x, y = 0, 1, 2, z = 1, …, 4)

    7·val(c) − 189  ≤  G(R) − G(L) + G(T) − G(B),                                                  (5)

where L is the cells of c with x ≤ 1, R those with x ≥ 1 written with x − 1 for x, B those with y ≤ 1 written as (y, x, z), and T those with y ≥ 1 written as (y − 1, x, z). (So across a window from left to right the weights telescope, and from bottom to top they do too, with the same table turned.)

Call a window of the face **inner** if 3 ≤ i ≤ M − 4 and 3 ≤ j ≤ N − 4, and a **frame** window otherwise. Add (5) over the inner windows. Along i the terms telescope, for each j from 3 to N − 4, to G(R of c(M − 4, j)) − G(L of c(3, j)); by (4) the first is −G of the mirror image. Both are of one kind: for a wall and a position j along it, the **cut part** is the centres of depth 4 or less in the third and fourth rows of places from the wall, at the three places j, j + 1, j + 2 along it, written with u = 0 for the third row and u = 1 for the fourth. The same holds along j with the walls q = 1 and q = N. So

    (the sum over the inner windows of 7·val − 189)  ≤  − (the sum, over the four walls and the positions 3 to (length − 4) along each, of G(cut part)).      (6)

(If M = 6 there is no inner window; then for each j the cut parts of the walls p = 1 and p = M are mirror images of each other and their two terms cancel, so (6) still holds; the same for N = 6.)

For a wall and a position j along it (1 ≤ j ≤ length − 2) put

    a(j) = −189 + 42·W1 + 21·W2 − 63·n1 + (7·val(c') − 189) + (7·val(c'') − 189) − G(cut part at j),      (7)

where, with q = j + 1 the middle one of the three places: W1 and W2 are the sums of w_d over the centres at place q of the first and of the second row from the wall (depth 4 or less), n1 is the number of centres at place q of the first row with depth 3 or less, and c', c'' are the two windows nearest the wall at j (rows 1 to 3 and rows 2 to 4 from the wall).

**Lemma 3.** For every face, 63·(F − U_S) ≤ (the sum of a(j) over its four walls and all positions j) + K_face, with K_face = 8·504 + 16·189 + 16·g, g the largest size of an entry of G.

*Proof.* Compare (3), with (6) put in, to the sum of the a(j), term by term. *The numbers:* the a(j) hold −189 at each of the 2(M − 2) + 2(N − 2) positions, in all −378(M + N) + 1512, which is 756 more than the −378(M + N) + 756 of (3): to the good, and not used. *The windows:* every frame window is c' or c'' for a wall at some position; the 16 frame windows that are near two walls at once (i ≤ 2 or i ≥ M − 3, and j ≤ 2 or j ≥ N − 3) are so twice, the others once; 7·val − 189 ≥ −189; so the frame windows' sum in (3) is at most the sum of the window terms of the a(j) plus 16·189. *The cut parts:* (6) has them for the positions 3 to (length − 4) and the a(j) for all positions; the four positions more at each wall add at most 16·g. *The centres near a wall:* δ(c) ≤ (1 − μ(p)/3) + (1 − μ'(q)/3), since 1 − ab ≤ (1 − a) + (1 − b) for a, b from 0 to 1; and 63·(1 − μ/3) is 42 in the first row from a wall, 21 in the second, 0 further in. So 63·(the sum of δ·w_d) is at most the sum over the walls and over ALL places q along each of 42·W1 + 21·W2; the a(j) have these for all places but the two at the ends of each wall, and there 42·W1 + 21·W2 ≤ 63·8, as one place of one row holds at most the depths 1 and 4. *The centres on a wall:* 63·N_side is the sum of 63·n1 over the walls and all places; the a(j) lack the end places, where the term is not positive on the side of (3). ∎

## 4. An edge

An edge is where two faces A and B meet. Its **corner beam** at position j is the centres whose distances from B and from A (1 for a cell on the face) are both 4 or less, at the places j, j + 1, j + 2 along the edge: a filling of a box of 4 by 4 by 3 cells, written (x, t, z) with x the distance from B, z the distance from A, t = 0, 1, 2. For face A the edge is the wall "x = 1" and z is the depth; for face B it is the wall "z = 1" and x is the depth. Everything in (7), for both faces, is read off the corner beam. Let u be the number of uncovered cells among the nine cells (x, 1, z) with x, z ≤ 3 (whether such a cell is covered is seen in the corner beam). Put

    63·L(j) = a_A(j) + a_B(j) + 63·u.                                                              (8)

**Lemma 4.** 63·((the sum of φ) − U) ≤ (the sum of 63·L(j) over the twelve edges and all positions 1 ≤ j ≤ length − 2) + 6·K_face + 24·9·63.

*Proof.* Each centre is counted in F once for each face it lies on. An uncovered cell is counted in the U_S of each shell it lies in; opposite shells have no cell in common (sides of 6 or more), so a cell in two shells lies within three cells of two faces that meet in an edge, in the "nine cells" of that edge at its place, and a cell in three shells in those of three edges. So (the sum of φ) − U ≤ (the sum over the faces of F − U_S) + (the sum over the edges and ALL places along them of u). By Lemma 3, and since every wall of a face is one edge seen from one of its two faces, the sum of 63·(F − U_S) is at most the sum of a_A(j) + a_B(j) over the edges and positions, plus 6·K_face. The u of the end places of each edge, which the positions do not reach, are at most 9 each. ∎

## 5. The table's second half, and the proof

A **state** is a filling of two neighbouring slices of the corner beam (cells (x, t, z), t = 0, 1). The table gives every state s a number Φ(s) such that for every filling c of the corner beam, with s the state of its slices 0 and 1 and s' that of its slices 1 and 2 (written with t − 1),

    63·L(c) + Φ(s) − Φ(s')  ≤  21.                                                                 (9)

Along an edge the corner beams at j and j + 1 share two slices, so adding (9) over j = 1, …, length − 2 the Φ telescope: the sum of 63·L(j) along an edge is at most 21·(length − 2) + 2·f, f the largest size of an entry of Φ.

*Proof of Theorem 6.* By (1), Lemma 4 and the last line, with the four edges of each of the lengths m, n, h:

    63·(7|C| − mnh)  ≤  21·(4(m + n + h) − 24) + 24·f + 6·K_face + 24·9·63.

With g = @@G@@ and f = @@F@@ (section 6) that is 7|C| − mnh ≤ (4/3)·(m + n + h) + @@K1@@, and a seventh of @@K1@@ is less than @@K0UP@@. ∎

## 6. The table and its check

The table (`edge-exact-scale2.json`; sha256 @@SHA@@) holds twice the numbers of this note, so that they are whole: G for @@NG@@ parts and Φ for @@NP@@ states; the largest sizes in the file are @@G2@@ and @@F2@@, so g = @@G@@ and f = @@F@@. It was found in two steps, which are no part of the proof: a linear programme (floating point, `edge_lp_c.py`) that looked for the least number in place of 21 in (9) over all tables with (4) and (5), and gave 21.000; then a solver asked for a table in whole numbers (none exists with the number 21; in halves there is one: `edge_exact_b.py`).

The check (`edge_check.py`, whole numbers, written from (4), (5), (7), (8), (9) and not from the finder's rows) lists every filling from the definition. Its print-out (`edge-check-scale2.out`): @@C1@@ parts, every one in the file and (4) true of each; @@C2@@ fillings of the window, (5) true of each (with equality for @@C2T@@); @@C3@@ fillings of the corner beam, (9) true of each (with equality for @@C3T@@).

## 7. The reckoning tried

- **Exactly, on the beam.** For the note's beam of 6 by 6 columns (period 52 along it, 268 centres, (the sum of φ) − U = 4 a period) there are no end places, no inner windows and no face corners, and Lemma 4 becomes an equality without its last two numbers; the cut parts cancel. The linear programme's own test found the sum of 63·L over the four edges and the 52 positions to be 252.000 = 63·4.
- **On boxes** (`edge_box_test.py`, `edge-box-test.out`): the tiling in its seven shifts, cells picked at random until no more fit (three seeds), the three cubes of 12 December (sides 6, 7, 8) and the beam laid out as boxes of 1, 2 and 7 periods, in boxes from 6 by 6 by 6 to 28 by 28 by 28: @@NARR@@ arrangements. The gap, (7|C| − mnh) less the sum of L over the twelve edges and their positions, which Lemma 4 says is at most (6·K_face + 24·9·63)/63 = @@GAPMAX@@, was never above @@GAPSEEN@@ (@@GAPWHERE@@), and for the beam it is the same, @@BEAMGAP@@, at 1, 2 and 7 periods.
- A first form of the reckoning, which cut the weights off at the wall itself and not after the two windows nearest it, gave 3.25 in place of 1/3 (`edge_lp.py`): an empty corner already scored 3 there.

## 8. What is not shown

- Whether 4/21 can be lowered. The table is the best for windows of 3 by 3 places, a corner beam 4 by 4 across and states of two slices; wider beams and longer states were not tried.
- Whether a single edge, far from every other, gains anything at all. The beam's four edges are six cells apart.
- The number @@K0UP@@ is crude (the gaps seen are a fourteenth of what Lemma 4 allows); no care was taken over it.
- Boxes with a side of 3, 4 or 5.

## 9. Files

`edge-exact-scale2.json` (the table), `edge_check.py` and `edge-check-scale2.out` (the check); `edge_box_test.py`, `edge-box-test.out` (the reckoning on boxes); `edge_lp_c.py` with `edge-lp-c.json`, `edge-lp-c-50000.json`, `edge-lp-c-1000000.json` (the linear programme, with three limits on the size of the entries: 21.000 each time), `edge_exact.py` (whole numbers: none), `edge_exact_b.py`, `run_scales.sh`, `run-scales.out` (halves: found); `edge_lp.py`, `edge-lp.json`, `edge_lp_b.py`, `edge-lp-b-5000.json` (the first form, and the look at why it was weak). The arrangements tried are made by the test program itself, but for the cubes (`../../count3-3-6.json`, `../../count3-7-8.json`) and the beam (`../reader-1/work/beam66-period52.json`).
"""
rep = {'@@NARR@@': mw.group(1), '@@READ@@': 'Read by nobody yet.', '@@K0UP@@': str(int(K0) + 1), '@@G@@': str(float(g)).rstrip('0').rstrip('.'), '@@F@@': str(int(phi)) if phi.denominator == 1 else str(float(phi)),
       '@@K1@@': '%s/%s' % (K1.numerator, K1.denominator) if K1.denominator != 1 else str(K1.numerator), '@@SHA@@': sha, '@@NG@@': n(nG), '@@NP@@': n(nP), '@@G2@@': str(g2), '@@F2@@': str(f2),
       '@@C1@@': n(int(m1.group(1))), '@@C2@@': n(int(m2.group(1))), '@@C2T@@': n(int(m2.group(3))), '@@C3@@': n(int(m3.group(1))), '@@C3T@@': n(int(m3.group(3))),
       '@@GAPMAX@@': '%s/%s (about %.0f)' % (GAPMAX.numerator, GAPMAX.denominator, float(GAPMAX)) if GAPMAX.denominator != 1 else str(GAPMAX.numerator), '@@GAPSEEN@@': mw.group(2), '@@GAPWHERE@@': '%s, in the box %s' % (mw.group(3), mw.group(4).replace('x', ' by ')), '@@BEAMGAP@@': beam[0][6]}
for k, v in rep.items():
    assert k in T, k; T = T.replace(k, v)
assert '@@' not in T
io.open(OUT, 'w', encoding='utf-8').write(T); print('written', OUT, len(T.split()), 'words; K1 =', K1, '=', float(K1), '; K0 <', int(K0) + 1, '; GAPMAX', float(GAPMAX), '; seen', mw.group(2))
