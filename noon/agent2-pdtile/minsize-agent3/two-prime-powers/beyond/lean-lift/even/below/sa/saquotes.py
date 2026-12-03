# saquotes.py -- the quotations of result.md from the other texts and from the three reports, each held
# against its file (white space reduced to single blanks; the markdown escape before * taken out).
import re
E = '/home/agent3/lean/lift-check/even/'
def norm(s):
    return re.sub(r'\s+', ' ', s).replace('\\*', '*')
res = norm(open('result.md').read())
Q = [
 ('below/j/result.final.md', 'for d | M and a primitive d-th root of unity ζ, ε is bad at d iff T = −Q_η(ζ)'),
 ('kconst/one/result.md', 'is the integer with Q_ε(ζ_d) = −v_d when there is one'),
 ('kconst/one/result.md', "bounds those with 35 ≤ N ≤ 61 by the first text's weights (2.4·10^(−6) in all)"),
 ('kconst/one/result.md', 'Lemma C (composite divisors; any D, any d > 1)'),
 ('kconst/two/result.md', 'on each component α_s = λ_i for its rows and β_t = −λ_i for its columns'),
 ('kconst/two/result.md', 'its kernel contains (1, …, 1), so k := dim U ≤ m − 1'),
 ('kconst/two/result.md', 'P(event) ≤ 2^(−(|O| − m + 1))'),
 ('kconst/two/result.md', 'Merging two blocks i, j into (ρ_i + ρ_j, γ_i + γ_j) changes Φ by ρ_i γ_j + ρ_j γ_i − 1'),
 ('quarter/two/result.md', '"bad at p^i" is "in every group at level i the p subclass sums of signs are equal"'),
 ('quarter/two/result.md', 'A fully live composite d is determined by its primes and their ranks'),
 ('quarter/two/result.md', 'the count of `sign-four-result.md`, Lemma L (4)'),
 ('root/one/result.md', 'A fully live d is determined by its primes and their ranks: d ↦ d* := ∏ p^(j_p(d)) is one to one'),
 ('root/one/result.md', 'P(bad at d) ≤ 2^(−(N−2))·c_⌈m/N⌉'),
 ('root/one/result.md', 'the sum over N ≥ 63 is below 5.5·10^(−5)'),
 ('root/one/result.md', 'the number F_o of odd cells is even'),
 ('root/one/result.md', 'the share is at most Σ_D P(all cells flat, v_D ≠ 0)'),
 ('kpairs/p2/result.final.md', "the first text's (1.1) to (1.3), Lemma N, Lemma R, the bounds for one cell in the proof of its Lemma C (§4), (5.1) of its §5, and c*_n ≤ 1/4"),
 ('kpairs/p2/result.final.md', "Lemma J (ii) with the events (F1) to (F4) of its proof, and so all that Lemma J is given; Hölder's inequality for six and for seven sequences; c*_m = P_m(2) for even m, not increasing from m = 4 on"),
 ('kpairs/p2/result.final.md', 'N_d := { v_d is new at d and v_d ≡ r (mod 2) }'),
 ('kpairs/p2/result.final.md', "The nearest I came to Lemma J's bounds is a factor 8 where cells are not constant (the author had 16) and a factor 32 where all are constant."),
 ('kpairs/p2/result.final.md', 'if NS(p, a) fails: P(N_(p^a)) = 0 and P(N_d) ≤ ω'),
 ('kpairs/combination-pairs.final.md', 'the patterns with N(d*) > 33 add less than 0.0000574 at these weights'),
 ('below/report-referee-saa.md', 'In my part the text stands as proved.'),
 ('below/report-referee-sab.md', "In my part the text stands: Lemma A5, Lemma A6, Proposition A7 (b), (c), (d) and Theorem A are proved as written, given the lemmas they name (`kconst/one`'s Lemmas N and R, P2's Lemma J (ii) and J′, `root/one`'s Lemma B and the tail) and given Lemma A4 and Direct from the first half, which were not mine to referee."),
 ('below/report-referee-saa-2.md', "The revision is sound in its mathematics: every one of my six changes is made, the new proofs hold, and the rows of Theorem B come out again with my own tables for the prime powers."),
 ('below/report-referee-sab-2.md', "The revision stands in what it proves: my changes are made, the tail from 38 and NP*(36) = 115552024 hold, U°(m) is proved by the proof of Theorem A, and Proposition A7 (0) and both examples of two least divisors hold."),
 ('below/report-referee-sac-2.md', "the new numbers all hold by my own program, and none of my changes made a neighbouring sentence false."),
 ('kconst/two/result.md', 'at least two i with ρ_i ≥ 1 and at least two with γ_i ≥ 1'),
 ('kpairs/p2/result.final.md', 'Let L be odd, p ≠ q primes ≥ 5, p^a·q^b | L (a, b ≥ 1), d = p^a·q^b, k = k(d)'),
 ('kpairs/p2/result.final.md', 'integers if a is integral'),
 ('below/report-referee-sab.md', 'counts reach T_J only at a factor 64 from its bound, so it stands as given, not as tested'),
 ('below/report-referee-sab.md', "P2's proof of J (ii) uses nothing of L beyond d | L; I followed its structure and did not recheck every inequality."),
 ('below/report-referee-sac.md', "A program of my own, written from the words of Theorem A and Proposition A7 before I opened `salib.py`, `sanum.py` or `np-star.tsv`, gives the author's NP*(m) at every even m from 10 to 200 and every term the author's files hold; Theorem B's claims hold in exact arithmetic; no exact count of mine is above a term or above NP*(m)."),
 ('below/report-referee-sac.md', 'It stands as GIVEN, not as proved: I did not check the proofs, nor most of the forms in which the other texts\' statements are taken.'),
]
bad = 0
for fn, q in Q:
    insrc = norm(q) in norm(open(E + fn).read())
    inres = norm(q) in res
    if not (insrc and inres):
        bad += 1
    print('%-36s in its file: %-5s in result.md: %-5s | %s' % (fn, insrc, inres, q[:70]))
print('quotations held:', len(Q), ' not found in the file or not in the text:', bad)
