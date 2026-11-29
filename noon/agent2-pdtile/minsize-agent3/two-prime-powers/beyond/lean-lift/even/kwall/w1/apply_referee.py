"""Applies the referee's nine required changes to result.md and writes the last section from the same list
(place, old wording, new wording).  Run once; it asserts that every old wording occurs exactly once."""
import re, subprocess, math
from fractions import Fraction as Fr
p = '/home/agent3/lean/lift-check/even/kwall/w1/result.md'
s = open(p).read()
log = []   # (number, place, old, new)
def rep(num, place, old, new):
    global s
    assert s.count(old) == 1, (num, place, s.count(old), old[:80])
    s = s.replace(old, new)
    log.append((num, place, old, new))
def up6(fr):
    return '%.6f' % (math.ceil(fr * 10 ** 6) / 10 ** 6)

# ---- 1. credits in section 5, and section 4
rep(1, '§5, the item on `quarter/three` and "Mine in Theorem 6"',
    "*`quarter/one`'s:* the congruence modulo 3 of rule (M3) (its Lemma R). Mine in Theorem 6: the whole outside O is a bad multiset (bb(R) for its 1/2); t3 for q = 5; (M3) and (E2) used together with σ ≠ 0 when R = 0; the bound for deeper levels; the induction on n; the table.",
    "From `quarter/three`: also the bound on powers of 3 for the subclasses at q = 5 (its proof of β(8), case (a) of L_5), the induction on the number of elements (its Theorem 6), and for q = 5 the case of five pairs with R = 0. (My addition from the record: Proposition 5's statement leaves out \"bad at 1\" in two cases, sizes (2,2,2,2,2) and (4,2,2,2,2) with R = 0; so the use of σ ≠ 0 when R = 0 is its idea in those two shapes.) *`quarter/one`'s:* the congruence modulo 3 of rule (M3) (its Lemma R). Mine: the outside as one bad multiset; t3 made a rule for every shape at q = 5; (M3) with σ ≠ 0; (E2) for every q; the bound for deeper levels; the induction carried to thirty elements for the event σ ≠ 0; the table. (Neither the referee nor I searched the other texts for \"the outside is a bad multiset\".)")
rep(1, '§4, the item on `quarter/three`',
    "Remark 6.1 (read). β(8) = 39/128: used; proof NOT read. Its Theorem 7 and §7 on: not read.",
    "Remark 6.1 (read). β(8) = 39/128: used; its proof was NOT read when this text was written, and neither was its proof of β(6). So I did not know the two places the referee names: in the proof of β(6), \"x has order 3^j (3 is the only prime below 5)\"; in the proof of β(8), case (a) of L_5, \"Given v the share of such ε|T is at most c(5) + E3(5) = 3/16 (bad at a power of 3; Proposition 3)\", which is rule (S) with t3. I HAD read Proposition 5 with its exception for five pairs and the proof line of its Theorem 6 (\"Induction on m; the hypothesis BB(r) ≤ 1/2 for r < m of Proposition 5 holds by the table\"), and still listed the induction on n and the use of σ ≠ 0 for five pairs as mine: wrong, corrected in §5. After the referee's report I read these places (the proof of β(6); the proof of β(8) as far as case (a) of L_5; Theorem 6's proof line; Proposition 5's statement and its case of five pairs again). The rest of the proof of β(8), its Theorem 7 and §7 on: not read.")
# ---- 2. Lemma C's Given, and section 4
rep(2, 'statement 3 (Lemma C), "Given"',
    "*Given:* nothing for the inequality; the texts' values and bounds of β for the numbers.",
    "*Given:* nothing for the inequality; for the table, the texts' values of β(r) for r ≤ 8 and bounds for odd r, and Theorem 6 of this text for even 10 ≤ r ≤ 30 (without it the equality holds for n ≤ 20 only). (By the referee's recomputation, which I did not repeat: with the texts' bounds alone the table equals c_(n−2)/2 for n ≤ 20 and not for 22 ≤ n ≤ 36, and beyond 36 it depends on which of the texts' bounds is taken for 28 and 30; with 47/128 for every even r ≥ 10 it is equal only for n ≤ 14.)")
rep(2, '§4, the item on `quarter/one` (a sentence added after it)',
    "I read the whole text, its proofs once, and did not rerun its recursion.",
    "I read the whole text, its proofs once, and did not rerun its recursion. (Of this text itself: Lemma C's table h*(n) uses Theorem 6, through bb(r) for even 10 ≤ r ≤ 30, and not only the texts' bounds; the \"Given\" of statement 3 as returned did not say so.)")
# ---- 3. the table at 26, 28, 30
x26, x28, x30 = Fr(3232973, 33554432), Fr(12892379, 134217728), Fr(53795249, 536870912)
vals = [Fr(17, 256), Fr(63, 1024), Fr(289, 4096), Fr(631, 8192), Fr(10659, 131072), Fr(24421, 262144), Fr(96611, 1048576), Fr(812941, 8388608), x26, x28, x30]
rep(3, 'statement 6, table, row of exact values',
    "| x̄*(n) | 17/256 | 63/1024 | 289/4096 | 631/8192 | 10659/131072 | 24421/262144 | 96611/1048576 | 812941/8388608 | | | |",
    "| x̄*(n) | 17/256 | 63/1024 | 289/4096 | 631/8192 | 10659/131072 | 24421/262144 | 96611/1048576 | 812941/8388608 | 3232973/33554432 | 12892379/134217728 | 53795249/536870912 |")
rep(3, 'statement 6, table, row of decimals',
    "| decimal | 0.066406 | 0.061523 | 0.070557 | 0.077026 | 0.081322 | 0.093159 | 0.092135 | 0.096910 | 0.096350 | 0.096056 | 0.100201 |",
    "| decimal, rounded up | " + " | ".join(up6(v) for v in vals) + " |")
rep(3, 'statement 6, the sentence after the table',
    " (26, 28, 30: decimals rounded up, because ξ*(m) for m ≥ 26 is read as a decimal from `quarter/one/rec3-240.out`.)",
    " (The decimals of the second row are now rounded up in the sixth place, all eleven. As returned, the text gave for 26, 28, 30 only the decimals 0.096350, 0.096056, 0.100201 and called them \"rounded up\"; they were rounded to the nearest, and the first and the third lie below what is proved. What my program had done: `w1_bounds.py` read ξ*(m) for m ≥ 25 as decimals from the lines \"xi =\" of `quarter/one/rec3-240.out` and added 10⁻⁸, so its own values were above the exact ones by about 10⁻⁸, and `bounds-30.out` prints them to six places, to the nearest. The same file has t_m = c_m + ξ*(m) as exact fractions in its lines \"t_m <=\": ξ*(26) = 65153/2097152, ξ*(28) = 995547/33554432, ξ*(30) = 7715581/268435456. With them the three values are the exact fractions of the table: the referee's, and recomputed by me (`after_referee.py` → `after_referee-U0183225.out`, `after_referee-U0422.out`). No number of statement 7 changes: with the exact values `wall_check.py 30 100 U` prints the same 27 lines as before for both values of U; no other output of mine uses these three values except `bounds-30.out`, which stands as it ran.)")
# ---- 4. the paragraph on the brief's error
rep(4, 'head, the paragraph "An error in the brief"',
    "With these numbers lead (b) does not fail at three pairs only: of the 1275 pairs n_1 ≤ n_2 ≤ 100 it fails at 93 (crude product) and still at 63 with the depth lemma below (`wall_check-30-U0183225.out`, lines C, D; worst −0.035 at (16, 16)). So the wall needs",
    "With these numbers, by `quarter/one`'s chain, lead (b) does not fail at three pairs only: of the 1275 pairs n_1 ≤ n_2 ≤ 100 it fails at 93 (crude product; worst −0.035 at (16, 16)) and still at 63 with the depth lemma below (Lemma D; worst −0.024 at (2, 16)) (`wall_check-30-U0183225.out`, lines C, D). For ten and twelve elements the texts have better bounds: Remark 6.1 of `quarter/three` (83/256 and 615/2048, which this text itself quotes in Theorem 6) gives x ≤ 5/64 and 153/2048. With these the failing pairs are 78 (crude product) and 45 (Lemma D), not 93 and 63 (the referee's counts; recounted by `after_referee.py`: the same, with the same two worst pairs). So the wall needs")
# ---- 5. Lemma D
old4 = s[s.index("**4. Lemma D (two classes at a common d;"):s.index("**5. Theorem 5 (six and eight elements).**")]
new4 = ("**4. Lemma D (two classes at a common divisor; the analogue of the third text's Lemma 5).** Let B_1, B_2 be on Z_M with disjoint signs, n_1, n_2 even, and name them s, e so that δ(B_s) ≤ δ(B_e) (as returned the second was called d, a letter that also names a divisor; it is e now, here and in the proof). Then\n"
        " P(G) ≤ h_s·x_e + x_s·(z_e + x_e) + [δ(B_s) ≥ 1]·(c_(n_s) − h_s)·y_e,\n"
        "with h, x, y, z the numbers of §0 of each multiset. P(Z) ≤ z_1·z_2 ≤ c_(n_1)c_(n_2); P(Z) = c_(n_1)c_(n_2) if both depths are ≥ 1 (and 3 | M), and P(Z) ≤ h_s·c_(n_e) if δ(B_s) = 0. So with bounds x ≤ x*, h ≤ h*, y ≤ y*, where h*_s ≤ c_s (true for Lemma C's h*: checked by the referee for every even n ≤ 100; in general take min(h*, c_n)):\n"
        " **P(G) ≤ max over the two ways to name s, e of x*_s·c_e + x*_s·x*_e + h*_s·x*_e + (c_s − h*_s)·y*_e**,\n"
        "against the crude x_1c_2 + c_1x_2 + x_1x_2 of the brief; the gain is (c_s − h*_s)(x*_e − y*_e), about half of one of the two main terms. The case δ(B_s) = 0 has no last term in the true bound; the form with bounds covers it only because (c_s − h*_s)·y*_e ≥ 0 is added. The maximum over the two ways to name cannot become a minimum: under the wrong naming the inequality fails. Example (found by the referee's second instance; evaluated by me, `after_referee-U0183225.out`: the same three numbers): on Z_45, {39, 10, 37, 38, 42, 35} (depth 0) and {27, 24, 33, 15, 12, 6} (depth 1) have P(G) = 40/4096; the bound is 60/4096 with the first as s and 20/4096 with the second. *Given:* for the inequality with the true h, x, y, z: Lemma A only; for the form with bounds also Lemma C (h*), Lemma B (y*) and Theorems 5, 6 (x*).\n\n")
rep(5, 'statement 4 (Lemma D), whole', old4, new4)
i0 = s.index("**Lemma D.** Let δ_s ≤ δ_d"); i1 = s.index("**Theorem 5.** x ≤ x̄ ≤ β(n) − c_n")
oldp = s[i0:i1]
newp = re.sub(r'(?<=[δNFσzxy])_d\b', '_e', oldp)
tail_old = "For the form with bounds: the right side is h_s(x_e − y_e) + c_s·y_e + x_s(z_e + x_e), increasing in each of h_s, x_s, x_e, y_e, z_e because y_e ≤ x_e (when δ_e ≥ 1) and h*_s ≤ c_s. ∎"
assert newp.count(tail_old) == 1
newp = newp.replace(tail_old,
    "For the form with bounds, in this order. If δ_s ≥ 1 (then δ_e ≥ 1 and the true y_e ≤ x_e, because N_e ⊆ F_e): the right side is h_s(x_e − y_e) + c_s·y_e + x_s(z_e + x_e); first replace h_s by h*_s (the true x_e − y_e is ≥ 0); then, because h*_s ≤ c_s, the expression h*_s·x_e + (c_s − h*_s)·y_e + x_s(z_e + x_e) is increasing in each of x_s, x_e, y_e, z_e, which are replaced by x*_s, x*_e, y*_e, c_e. The hypothesis \"y* ≤ x*\" of the text as returned is not needed. If δ_s = 0: the true bound h_s·x_e + x_s(z_e + x_e) has no last term and is at most h*_s·x*_e + x*_s(c_e + x*_e); the form with bounds adds (c_s − h*_s)·y*_e ≥ 0 to it. ∎")
rep(5, '§2, proof of Lemma D, whole (the deeper multiset is e; the last sentences rewritten)', oldp, newp)
# ---- 6. Theorem 5's wording
rep(6, 'statement 5 (Theorem 5), first sentence',
    "sup x(B) = sup x̄(B) = 1/32 for n = 6 and for n = 8, on every odd modulus; y = 0 and x = x̄ for n ≤ 8.",
    "x(B) ≤ x̄(B) ≤ 1/32 for n = 6 and for n = 8 on every odd modulus, and 1/32 is attained only when 3 | M (for 3 ∤ M, x = 0); so sup x(B) = sup x̄(B) = 1/32 over the odd moduli; y = 0 and x = x̄ for n ≤ 8.")
rep(6, 'statement 5, the three shapes',
    "(α) for some i ≥ 1 all six elements in one class modulo 3^(i−1), two in each class modulo 3^i; (β) two classes modulo 3^(i−1) with three elements each, one in each class modulo 3^i; (γ) for some j ≥ 1 the six elements in one class modulo 5^(j−1) with sizes (2, 1, 1, 1, 1) modulo 5^j, the four single elements congruent modulo some 3^i, i ≥ 1, and the pair",
    "(α) for some i ≥ 1 with 3^i | M all six elements in one class modulo 3^(i−1), two in each class modulo 3^i; (β) for some i ≥ 1 with 3^i | M two classes modulo 3^(i−1) with three elements each, one in each class modulo 3^i; (γ) for some j ≥ 1 with 5^j | M the six elements in one class modulo 5^(j−1) with sizes (2, 1, 1, 1, 1) modulo 5^j, the four single elements congruent modulo some 3^i, i ≥ 1, 3^i | M, and the pair")
rep(6, '§2, proof of Theorem 5, the parenthesis on the test',
    "and on 20,000 random ones on each of Z_45, Z_135, Z_315.)",
    "and on 20,000 structured ones (the kinds of `test_w1.py`'s generator; about a quarter of them have x > 0) on each of Z_45, Z_135, Z_315.)")
rep(6, '§3, the item on `values68.py`',
    "(Z_15, Z_27 exhaustive; 20,000 random on Z_45, Z_135, Z_315: only (0,0,0) and (1/32,1/32,0))",
    "(Z_15, Z_27 exhaustive; 20,000 structured ones, as said in the proof of Theorem 5, on Z_45, Z_135, Z_315: only (0,0,0) and (1/32,1/32,0))")
# ---- 7. wording in the proof of Theorem 6
rep(7, '§2, Theorem 6, rule (S)',
    "(ε|T, −v) is a bad signing of T ∪ {b_0}, bad at d″; given v its share is at most bq(r + 1)",
    "(ε|T, −v) is a bad signing of T ∪ {b_0}, bad at d″ (for q = 5: bad at a power of 3, 1 included); given v its share is at most bq(r + 1)")
rep(7, '§2, Theorem 6, rule (M3)',
    "x has order 3^k, and X ↦ 1 is a ring homomorphism ℤ[x] → F_3 (Φ_(3^k)(1) = 3); it maps s_T to σ_T mod 3.",
    "x has order 3^k. For k ≥ 1, X ↦ 1 is a ring homomorphism ℤ[x] → F_3 (Φ_(3^k)(1) = 3 holds for k ≥ 1); it maps s_T to σ_T mod 3. For k = 0, x = 1 and the slices are the sums themselves.")
rep(7, '§2, Theorem 6, a deeper live level, the classes C_s',
    "so ε|C_s is a bad signing of C_s: |C_s| ≥ 2 and probability ≤ 1/2, for each s.",
    "so ε|C_s is a bad signing of C_s, for each s: if some C_s has one element the event is empty (Remark 6.1 of `quarter/three`), and otherwise the share is at most β(|C_s|) ≤ 1/2.")
rep(7, '§2, Theorem 6, a deeper live level, λ and Top',
    "the signs of C_t give at most λ_q(sizes of G′; |C_t| − |G′|) with |C_t| ≤ n − 2(q − 1). If G′ lies outside the C_s: 2^(−q)·Top_q(n − 2q). So P(L_(q,i′))",
    "the signs of C_t give at most λ_q(sizes of G′; |C_t| − |G′|), taken without the use of σ ≠ 0, with |C_t| ≤ n − 2(q − 1). If G′ lies outside the C_s: 2^(−q)·Top_q(n − 2q). Top_q(k) is non-decreasing in k by its definition; this is used twice (for |C_t| ≤ n − 2(q − 1) and for n − 2q ≤ n − 2(q − 1)). So P(L_(q,i′))")
rep(7, '§2, Theorem 6, "The numbers"',
    "min(c_r + x̄*(r), 47/128) for even r ≥ 10, by induction on n (every bb used for n has an argument < n).",
    "min(c_r + x̄*(r), 47/128) for even r ≥ 10, by induction on n (every bb used for n has an argument < n). Up to thirty elements the bound 47/128 is never the smaller one: c_r + x̄*(r) ≤ 5/16 for every even 10 ≤ r ≤ 30 (the referee's remark; `after_referee.py` finds the same, with equality at r = 10).")
# ---- 8. status line and the row "largest seen"
rep(8, 'head, the status paragraph of the text as returned',
    "**Status.** One instance, begun 22:03 UTC by the clock of the machine, closed 22:57 UTC. Not refereed, not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; Theorem 6 is a computed maximum over finitely many shapes (one program, no second implementation; the values for ten and twelve elements also by hand).",
    "**Status (of the text as returned).** One instance, begun 22:03 UTC by the clock of the machine, closed 22:57 UTC. Not refereed when it was returned (since then by one fresh instance: the paragraph above), not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; Theorem 6 is a computed maximum over finitely many shapes (as returned: one program of mine, no second implementation, the values for ten and twelve elements also by hand; since then a second program, written from the text's rules by the referee, gives the same eleven values).")
rep(8, 'statement 6, table, the row "largest x̄ seen"',
    "| largest x̄ seen in my tests | 5/128 | 77/2048 | 9/256 | 137/4096 | 243/8192 | 3809/131072 | | | | | |",
    "| largest x̄ seen in my tests | 5/128 | 77/2048 | 9/256 | 137/4096 | 243/8192 | 3809/131072 | | | | | |\n| largest x̄ seen in the referee's tests (its report) | | | | 277/8192 | 4123/131072 | 16167/524288 | 27669/1048576 | | | | |")
rep(8, 'statement 6, the sentence "Not proved"',
    "and more beyond, where my tests are few.",
    "and more beyond, where my tests are few. The referee's aimed tests met larger values of x̄ than mine for sixteen, eighteen and twenty elements, and one for twenty-two (the table's last row); in its words: \"These are all below 0.44·x̄*(n).\"")
# ---- 9. Lemma B and the smaller credits
rep(9, 'statement 2 (Lemma B)',
    "For n = 10 the value 1/512 is attained (five pairs in the five classes modulo 5). *Given:* for the number 0.014671, Theorem 2 (0) of `kconst/one/result.md` (K_same < 1.014671 on a modulus prime to 3); for n ≤ 8, Lemma 3a of `keven/e1/result.md`.",
    "For n = 10 the value y = 1/512 occurs (five pairs in the five classes modulo 5). *Given:* for the number 0.014671, Theorem 2 (0) of `kconst/one/result.md` (K_same < 1.014671 on a modulus prime to 3); for n ≤ 8, Lemma 3a of `keven/e1/result.md` (the refereed text is `keven/e1/result.final.md`; the two files are identical by `cmp`).")
rep(9, '§5, the item on the third text',
    "- *The third text's:* the depth, and Lemmas 4, 5 on powers of 3. Lemma D's proof follows its Lemma 5;",
    "- *The third text's:* the depth, with its (D1) and (D2), and Lemmas 4, 5 on powers of 3. Lemma A extends its (D1) and the step \"H(B) = U(B′)\" of its (D2) to every odd modulus. Lemma D's proof follows its Lemma 5;")
rep(9, '§5, "Mine"',
    "- *Mine:* Lemmas A, B, C, D as stated;",
    "- *Mine:* Lemma A as stated for every odd modulus (an extension of the third text's (D1) and (D2), as said above; not looked for in `e2`, which the brief names and I did not open); Lemmas B, C, D as stated (in Lemma B the step for n ≤ 8, \"Lemma 3a, then Σ a_y is odd, but it is ≡ n\", is the argument of `e1`'s proof of its Lemma 3, \"The layer event\", applied to one multiset: the second instance's finding; I looked the place up after the report);")
open(p, 'w').write(s)
import pickle
pickle.dump(log, open('/home/agent3/lean/lift-check/even/kwall/w1/apply_referee.log.pickle', 'wb'))
print('applied', len(log), 'replacements; by number:', {k: sum(1 for l in log if l[0] == k) for k in range(1, 10)})
print('decimals rounded up:', [up6(v) for v in vals])
