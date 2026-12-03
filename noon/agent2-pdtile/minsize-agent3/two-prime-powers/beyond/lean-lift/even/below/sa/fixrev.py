# fixrev.py -- the revision after the referees: edits to part1, part3, part4, part5-8 and the numbers of part2.
# Quotations from the other texts are cut from their files by this program (line breaks taken out).
import json, re
E = '/home/agent3/lean/lift-check/even/'


def src(fn):
    return re.sub(r'\s+', ' ', open(E + fn).read())


def cut(fn, start, end):
    s = src(fn)
    i = s.index(start)
    j = s.index(end, i)
    return s[i:j + len(end)]


def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))


P2 = 'kpairs/p2/result.final.md'
givenJ = cut(P2, "the first text's (1.1) to (1.3), Lemma N, Lemma R", "c*_n ≤ 1/4")
givenJ1 = cut(P2, "Lemma J (ii) with the events (F1) to (F4) of its proof", "not increasing from m = 4 on")
T6 = cut('root/one/result.md', "A fully live d is determined by its primes and their ranks", "is one to one")
LB = cut('root/one/result.md', "P(bad at d) ≤ 2^(−(N−2))·c_⌈m/N⌉", "c_⌈m/N⌉")
tail63 = cut('root/one/result.md', "the sum over N ≥ 63 is below", "5.5·10^(−5)")
tail35 = cut('kconst/one/result.md', "bounds those with 35 ≤ N ≤ 61 by the first text's weights", "in all)")
tailP1 = cut('kpairs/combination-pairs.final.md', "the patterns with N(d*) > 33 add less than 0.0000574", "at these weights")
vd = cut('kconst/one/result.md', "is the integer with Q_ε(ζ_d) = −v_d when there is one", "when there is one")
q4 = cut('quarter/two/result.md', '"bad at p^i" is "in every group at level i', 'are equal"')
st = lambda x: x.replace('*', '\\*')

# ---------------- part 1
f = 'part1-setting.md'
rep(f, 'for a signing η of D, Q_η(X) = Σ η_b X^b; **v_d(η)** (d | L) is the integer with Q_η(ζ_d) = −v_d when there is one ("v_d exists").',
       'for a signing η of D, Q_η(X) = Σ η_b X^b.')
rep(f, '*From `kconst/one/result.md`.* **v_d is new at d** if',
       '*From `kconst/one/result.md`* (its "What is claimed")*.* **v_d(η)** (d | L) "' + vd + '" ("v_d exists"; there the signing is written ε; J\'s part 1 has V_η(D) and v_1(η) only). **v_d is new at d** if')

# ---------------- part 3
f = 'part3-proofs.md'
rep(f, 'and a translation by x permutes the classes. So they are the same for D′ ∪ {0}, for B − x and for B.',
       'and a translation by x permutes the classes. Inside a cell the translation moves the places by a constant t: the classes of the cell seen through a prime are permuted, so "p-full" does not change, and rk_g(O + t) = rk_g(O), because ω^(y+t) = ω^t·ω^y. So they are the same for D′ ∪ {0}, for B − x and, the places up to a translation in each cell, for B.')
rep(f, 'The number of elements of a flat cell is ≡ p·u ≡ u or, if not full, even; m is even, so the number of flat cells with an odd number of elements is even.',
       'm is even, so the number of cells with an odd number of elements is even.')
rep(f, 'If some cell has an odd number and all cells are to be flat, there are at least two such cells, and ∏b_c = 0.',
       'If some cell has an odd number of elements, there are at least two such cells, and ∏b_c = 0.')
rep(f, '(a_1 + a_2 − 1)(b_1 + b_2) = a_1b_1 + a_2b_2 + (a_1 − 1)b_2 + (a_2 − 1)b_1 + … ≥ a_1b_1 + a_2b_2 (exactly: the difference is a_1b_2 + a_2b_1 − b_1 − b_2 ≥ 0 because a_1, a_2 ≥ 1).',
       '(a_1 + a_2 − 1)(b_1 + b_2) = a_1b_1 + a_2b_2 + (a_1 − 1)b_2 + (a_2 − 1)b_1 ≥ a_1b_1 + a_2b_2, because a_1, a_2 ≥ 1; and a_1 + a_2 − 1 ≤ p, b_1 + b_2 ≤ q.')
rep(f, "k ≥ G by `quarter/two`'s Lemma 5. Hence m ≥ 2(G − 1) + P ≥ G + P − 1 = N(d\\*).",
       "\n\n(0) *The count of cells* (at a prime power the line is referee saa's; for every d it is the count in the proof of `quarter/two`'s Lemma 5, which cites it from a text that I did not open). Let p | d, a = v_p(d), and N_i the number of classes modulo p^i occupied by B. N_0 = 1; N_i ≥ N_(i−1), because every occupied class modulo p^(i−1) holds an occupied class modulo p^i; and N_i ≥ N_(i−1) + p − 1 if the level i is live, because then some class modulo p^(i−1) holds p of them. Below the level a there are j_p(d) − 1 live levels, so N_(a−1) ≥ 1 + (j_p(d) − 1)(p − 1). The cells of d are the occupied classes modulo d₀, and p^(a−1) divides d₀, so every occupied class modulo p^(a−1) holds a cell: k ≥ N_(a−1). This for every p | d: k ≥ G. Hence m ≥ 2(k − 1) + P ≥ 2(G − 1) + P ≥ G + P − 1 = N(d\\*).")
rep(f, "Lemma A2 (ii) and the count in the proof of `kconst/one`'s Lemma C (P(v_d exists) ≤ 2^(−E), E = ρ − 1): n_d ≤ c_(h_d)·2^m·2^(−(ρ−1)). Some signing has v_d new at d (n_d > 0 and M_d ⊆ N_d), so by Lemmas N and R as in that proof ρ − 1 ≥ E_min(k).",
       "Lemma A6 with one place, the place of a largest class: n_d ≤ #{ε bad at d} ≤ c_(h_d)·2^m·2^(−(ρ−1)). (Lemma A2 (ii) with the count in the proof of `kconst/one`'s Lemma C gives the same number; to cite Lemma A6 instead is referee sab's offered change, and it takes that count out of what is given.) Some signing η of D′_d has v_d new at d (n_d > 0, Lemma A2 (i), and M_d ⊆ N_d), so by Lemmas N and R as in the proof of `kconst/one`'s Lemma C, applied to the decoration D′_d, whose E is ρ − 1 (Lemma A2 (iii): the ranks are those of B): ρ − 1 ≥ E_min(k).")
rep(f, '*N(d\\*) > 33* (then m ≥ 36, N being odd and at most m − 1): Proposition A7 (d); together at most 2^(m−1)·0.0000574.',
       "*N(d\\*) > 33.* By Proposition A7 (0) a d of such a pattern with n_d > 0 needs m ≥ 2(G − 1) + P, where G + P − 1 ≥ 35. For m ≤ 36 that gives G − 1 ≤ m − (G + P − 1) ≤ 1, so G = 1 (G is odd: every p − 1 is even), and then 35 ≤ P ≤ 36, where there is no prime. So at 36 elements or fewer no such pattern has a signing, and the first that can is the pattern 37, at 38 elements (`sanum2.py` finds the same least size over the patterns with N ≤ 41; the remark is referee sab's offered change 1, by its program; the two lines are mine). For m ≥ 38: Proposition A7 (d); together at most 2^(m−1)·0.0000574.")
rep(f, '(This is the grouping of `kpairs/p2` §2.6, with n_d in place of P(N_d).)',
       "(This is the grouping of `kpairs/p2` §2.6, with n_d in place of P(N_d); there for the divisors of one decoration, here, where every divisor has its own decoration, by Lemma A4.)\n\n*Without Lemma J (ii) and Lemma J′ (the row U°).* Every attached divisor has n_d ≤ 2^m·T_C whatever NSB says (Proposition A7 (b), first half), and n_(p^a) ≤ 2^m·Direct(p, j, m): the group costs at most 2^m·(Direct + Σ_att T_C). Lemma A4 is not used.")
rep(f, '**Proof of Theorem B.** `sanum.py` evaluates U(m) as defined, in integers and exact fractions, and compares in exact fractions. ∎',
       "**Proof of Theorem B.** `sanum2.py` evaluates U(m) and U°(m) as defined, in integers and exact fractions. It asserts NP\\*(m) < 0.0034766·2^m and NP\\*(m) < 0.035·C(m, m/2) for every even m from 26 to 200, in exact fractions, and records for the three other rows at which m both strict inequalities hold (`sanum2-10-200.out`; `mkrev.py` asserts the lists of (b) and (c) and writes `np-star.tsv`). It also asserts that its NP\\*(m) and its row without Lemma A6 are, with the tail term at 36, the numbers of the text as returned (`np-star.as-returned.tsv`) at every m; `mkrev.out` lists what differs in the file: the row 36 alone. (`sanum.py`, the program of the text as returned, is kept. By its report referee sac's own program, written from the words of Theorem A and Proposition A7, gave the numbers of the text as returned at every even m from 10 to 200.) ∎")

# ---------------- part 4
f = 'part4-tests.md'
rep(f, "**The numbers against the others' numbers** (asserted inside `sanum.py`):",
       "**Test 7 (added after the reports; read by nobody): `sacount26.py`, `sacount26.out`.** (1) The search's multiset of 26 elements on Z_25025 (family A of the search report: thirteen elements, each twice), counted divisor by divisor by the values of its thirteen pairs: all 3^13 tuples of sums, each with its number of signings (the weights add up to 2^26, asserted), at each of the 24 divisors; the vector of X^b at a divisor is the tensor product of its vectors modulo the prime powers (a product of primitive roots of the prime powers is a primitive d-th root, and the fields are linearly disjoint), and the test \"the signed sum is 0\" is made on a largest set of independent coordinates, found by exact elimination. Result: classes modulo 5 (4,4,4,4,10); n_5 = 107760, n_7 = 8192, n_25 = 2592, n_11 = 32, n_13 = 2, n_d = 0 at the eighteen other divisors (asserted: n_d > 0 only at fully live d); |N′| = 118578 = Σ n_d, so no signing is counted twice. These are referee sac's numbers. (2) Referee saa's signing of 26 different elements of Z_385: sum 10, bad at exactly 5 and 77, both least and both fully live. (3) Z_35 with every residue once and all signs +: bad at exactly 5, 7, 35. (4) The five elements 0, …, 4 of Z_5: n_5 = 2, and no signing of the four others lies in M_5 with v_5 ≡ r. *Not done:* a second multiset of the search; any count of the 2^26 signings one by one.\n\n**The referees' counts, by their reports** (not mine; `../report-referee-saa.md`, `-sab.md`, `-sac.md`): 25522 multisets of 10 to 18 elements (saa), 6733 and 2796 (sab), 103216 of 10 to 20 elements (sac), every signing and every divisor, with programs of their own: no count above a bound of the part each refereed; T_C and new_k attained; T_J met at 1/64 of its bound at the nearest (3 and 135 cases, at 20 elements).\n\n**The numbers against the others' numbers** (asserted inside `sanum.py` and again inside `sanum2.py`):")

# ---------------- parts 5 to 8
f = 'part5-8.md'
rep(f, "Lemma 5 (k(d) ≥ G(d)), whose proof rests on a count of `sign-four-result.md` that I did not open;",
       "Lemma 5 (k(d) ≥ G(d)) is no longer taken: its count is proved in Proposition A7 (0) (in `quarter/two` the proof cites \"the count of `sign-four-result.md`, Lemma L (4)\", a text that I did not open);")
rep(f, 'from that proof the count "P(v_d exists) ≤ 2^(−E), E = Σ_(c ≠ 0) rk_g(O_c) + rk_g(O_0\\*) − 1" and "E ≥ (k − 1) + Σ_(p | d)(p − 2)" if some signing has v_d new at d.',
       'from that proof "E ≥ (k − 1) + Σ_(p | d)(p − 2)" if some signing has v_d new at d, with E = Σ_(c ≠ 0) rk_g(O_c) + rk_g(O_0\\*) − 1 (the count "P(v_d exists) ≤ 2^(−E)" of the same proof is no longer taken: Lemma A6 with one place gives the bound for B). (5.1) of its §5 is used here only through P2\'s Lemma J (item 4).')
rep(f, 'the grouping of §2.6. In which form:',
       'the grouping of §2.6. **Lemma J (ii) and Lemma J′ carry their own "Given" lines** (cut from P2\'s text by program): for Lemma J "' + st(givenJ) + '"; for Lemma J′ "' + st(givenJ1) + '". Through them T_J, and so the row NP\\*(m), rests on (5.1) of `kconst/one` §5, which is used nowhere else here, and on c\\*_n ≤ 1/4 and Hölder\'s inequality; the row NP°(m) rests on none of this. In which form:')
rep(f, '(\\*) of its §3. Its Theorem 4',
       '(\\*) of its §3; (T6): "' + st(T6) + '" (for every fully live d). Lemma B there: "' + st(LB) + '", N = k + p − 1. Its Theorem 4')
s = open(f).read()
i = s.index('6. **The tail:**')
j = s.index('7. **The combination text**')
s = s[:i] + ('6. **The tail:** Σ over the patterns with N(d\\*) > 33 of 2^(−(N(d\\*)−2)) < 0.0000574. The number is the sum of two, and stands in neither `root/one` nor `kconst/one` (searched in both for "0.0000574" and "5.74", line breaks taken out: nothing; the finding is referee sab\'s): `root/one` §4 has "' + st(tail63) + '" (it bounds Σ cnt(N)·√N·2^(−(N−2)) there, which is more than is needed, and rests on a constant x < 0.5783 from the proof of Lemma W of `sign-four-result.md`, a text that I did not open); `kconst/one` §6 has "' + st(tail35) + '", the output of its program `sums3.py`. The sum is quoted in the combination text\'s §2, in the "Given" of P1\'s Corollary 3 (ii): "' + st(tailP1) + '". The second part I formed again from `root/one`\'s product formula: 2.317·10⁻⁶ (`sacheck.out`; referee sab\'s program gives 2.3171·10⁻⁶). The first part I did not check. Used from m = 38 on only (Theorem A).\n') + s[j:]
open(f, 'w').write(s)
rep(f, "If the transfer failed, T_J would have to be replaced by T_C (Theorem A would hold with Direct + Σ T_C: larger numbers; I did not compute them).",
       "If the transfer failed, T_J would have to be replaced by T_C: that is the row NP°(m) of Theorem B (b), which still gives (S1) at every even m from 28 to 200 and fails at 26 only (referee sac's finding, formed again by `sanum2.py`). So what the transfer carries is (S1) at 26, and the size of the numbers elsewhere (NP° is 1.40 to 1.67 times NP\\*). No count of anyone's has met Lemma J′ nearer than a factor 8 (P2's referee, by P2's text) or 64 (mine and the three referees'), and by Remark A10 (2) no multiset of fewer than twenty elements can test it at d = pq. Referee sab followed the transfer and writes: \"P2's proof of J (ii) uses nothing of L beyond d | L; I followed its structure and did not recheck every inequality.\"")
rep(f, 'the graph of the empty places with its components, on which the two parts of a relation are constant (`kconst/two/result.md`, Step 2 of a proof; I found it by a search after I had written Lemma A5, and read only that step);',
       'the graph of the empty places with its components, on which the two parts of a relation are constant, and the count P ≤ 2^(−(|O| − m + 1)) for m components, that is rk_g(O) ≥ #O − (c(O) − 1) as it is used here (`kconst/two/result.md`, Step 2 of the proof of its Lemma C2: "its kernel contains (1, …, 1), so k := dim U ≤ m − 1"; there the place (0, 0) is left out); a merging of two components in the counting lemma of its Step 3, there for the least value q + r − 4 of |O| − m + 1 over all sets of places (I found Step 2 by a search after I had written Lemma A5 and read only that step then; that the inequality used and a merging stand there is referee sab\'s finding, looked up by me);')
rep(f, 'in Lemma A5 the formula rk = #O − (c − 1), the bound ρ₁ with cmax, and (iii) as it is used;',
       'in Lemma A5 that the inequality is an equality (not used in the bounds), the lower bound as a function of the number of occupied places (ρ₁, cmax), and (iii) as it is used;')
rep(f, '"bad at p^i is: in every group at level i the p subclass sums are equal" (`quarter/two` §4), which is Lemma A3 (i);',
       st(q4) + ' (the words of `quarter/two` §4), which is Lemma A3 (i);')
open('fixrev.done', 'w').write('ok\n')
print('given J:', givenJ)
print('given J′:', givenJ1)
print('T6:', T6, '| LB:', LB, '| tail63:', tail63, '| tail35:', tail35, '| tailP1:', tailP1, '| vd:', vd, '| q4:', q4)
