# Checks of the REVISED result.md: every quotation on the list is looked up in its source (white space normalised) and in
# result.md; then every number with a decimal point or four digits is listed with the files that hold it.
import re, glob
E = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s)
def rd(p): return norm(open(p, encoding='utf-8', errors='replace').read())
src = {
 'limits': rd(E + 'limit/limits.md'), 'three': rd(E + 'root/three/result.md'), 'comb': rd(E + 'kpairs/combination-pairs.final.md'),
 't24': rd(E + 'round24e/t24/result.final.md'), 'plan': rd(E + 'below/plan/plan-below.md'), 'q2': rd(E + 'quarter/two/result.md'),
 'p2': rd(E + 'kpairs/p2/result.final.md'), 'n24': rd(E + 'round-n24/n24/result.final.md'), 'common': rd(E + 'kpairs/brief-kpairs-COMMON.md'),
 'q3': rd(E + 'quarter/three/result.md'), 'k1': rd(E + 'kconst/one/result.md'), 'p3': rd(E + 'kpairs/p3/result.final.md'),
 'sums': rd(E + 'kpairs/p2/sums_joint2.out'), 'ja': rd(E + 'below/report-referee-ja.md'), 'jb': rd(E + 'below/report-referee-jb.md'),
 'msg': rd(E + 'below/message-j-after-referees.txt'),
}
quotes = [
 # the list of checktext.py, as far as the strings still stand
 ('limits', 'P(bad at 1 or at some d ∈ 𝓗) ≤ c_h · E #{v ∈ V_ε(D′) : v ≡ h (mod 2)} = c_h·K_π(D′), π ≡ h = m − r (mod 2)'),
 ('limits', 'S_ε(ζ) = ζ^x·(T + Q_ε(ζ)), so ε is bad at d iff T = −Q_ε(ζ)'),
 ('limits', 'put h copies of 0 beside D on Z_L'),
 ('limits', 'it is bad iff T ∈ V_ε(D); T has the parity of h, and m = h + r is even iff h ≡ r (mod 2)'),
 ('three', 'a signing is bad iff the signed sum of the copies lies in V, so P(bad) ≤ c_h·E|V|'),
 ('three', 'P(bad) ≤ 2.192·c_h for every multiset with an element of multiplicity h'),
 ('comb', 'K_same(E) < 1.009271 for every decoration E on every modulus prime to 3'),
 ('comb', 'K_same(D) − 1 ≤ 0.182174603146 for every decoration D on every odd modulus'),
 ('comb', 'so K_even < 1.182175'),
 ('comb', 'Given the statements listed in §2'),
 ('comb', 'the quantity is the same in the three roles, with v_1 counted'),
 ('comb', 'with repetitions and multiples of q as they come'),
 ('comb', 'the sum is 0.009270180645…'),
 ('comb', 'P2\'s `sums_joint2.out` prints 0.009270181'),
 ('comb', 'K′ ≥ 1.0088354247'),
 ('t24', 'for even r: NU(r) = Z(r) + NP(r) with |N′| ≤ NP(r)'),
 ('t24', 'the signs add up to 0'),
 ('plan', 'h ≡ m − r gives the parity "same"'),
 ('plan', 'D′ the other elements'),
 ('plan', 'my remark, not checked by anyone'),
 ('plan', '0.009271·c_3 cut after seven places'),
 ('plan', 'every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000'),
 ('plan', '2.2 to 2.6'),
 ('plan', 'share ≤ 1.182175·c_h for multiplicity h'),
 ('plan', 'must be one of the values of V other than the value at 1'),
 ('q2', 'Suppose no cell of d is p-full. Then'),
 ('q2', 'ε is bad at d/p'),
 ('p2', '#{v ∈ V_ε, v ≡ r} ≤ 1 + Σ_d [M_d]'),
 ('n24', 'on Z_385, one full group (6,6,4,4,4) at 5, (4,4,4,4,4,2,2) at 7, (4,2^10) at 11'),
 # added after the reports
 ('ja', 'In my part the text stands.'),
 ('ja', 'I found no step that fails, no statement taken in a form its source lacks, and no constant or table entry that differs from my exact arithmetic, except one printed digit string (λ).'),
 ('jb', 'In my part the text stands.'),
 ('jb', 'Lemma J1 (iii) held as an exact equality in every one of my 57535 checks; no bound of (J2), (J3), (J4) or Remark R was exceeded in 7133 multiset checks of ten to eighteen elements or in my counts by values at 26 to 38; and every number I formed again is as the text has it.'),
 ('jb', 'in every one of my 57535 checks'),
 ('comb', 'Of role P1, Theorem V needs Lemma X and Theorem 1 only'),
 ('comb', 'P2\'s Theorem 2 under these four hypotheses (the last line of its statement, which has no relation sign; by its referee\'s second look it "means K′ < 1.009271 under H(5, 1/120), H(7, 1/2016), H(11, κ_11) and H(13, κ_13) together"): the sum is 0.009270180645… (P2\'s `sums_joint2.out` prints 0.009270181; its referee\'s copy recomputed 0.009270180645), so K_same < 1.009271 for every decoration on every modulus prime to 3'),
 ('comb', 'P3\'s Theorem 6 is stated for every s with K′ ≤ 1 + s. Take s = 0.009271, by (a). Its conditions (C1) to (C3) hold for the pair κ = 0.182174603146, κ_3 = 0.176773:'),
 ('comb', 'by P3\'s program, run by me at this s'),
 ('comb', 'by the program of P3\'s referee'),
 ('comb', 'the four values that P3\'s text does not have'),
 ('comb', 'Numbers that differ: none.'),
 ('comb', 'The program, the five lines and the comparison are its copy\'s and are carried on that copy\'s report'),
 ('comb', 'Each of the three was written in the night of 29 November by a fresh instance and refereed by a fresh instance of its own in two looks; the replacements asked at the second looks are made and, by the three texts\' own words, not read again by their referees.'),
 ('comb', 'Refereed on 29 November by a fresh instance of its own, briefed to assume that the text is wrong'),
 ('comb', 'its ten replacements, four of which correct words that it had itself suggested, are made, and it has not read them as made. Not in Lean; read by no person.'),
 ('comb', 'The three texts\' proofs were not refereed again.'),
 ('comb', 'which has no relation sign'),
 ('sums', 'hypothesis c_q = kappa_q for q = 5, 7, 11, 13: sum = 0.009270181, K\' < 1.009271'),
 ('p2', 'For every decoration D on a modulus prime to 3'),
 ('p2', 'N_d := { v_d is new at d and v_d ≡ r (mod 2) }'),
 ('t24', 'Words as T22 uses them (its part 1, "Setting and words")'),
 ('t24', 'sets of bad signings, and N(A), are closed under negating all signs'),
 ('t24', 't_X = NP(x+y)·NP(x+z)/2'),
 ('t24', '2·(NU(a+1)/2)·(NU(c+1)/2)'),
 ('t24', 'M(z) + NP(y+z)/2'),
 ('t24', '(8.2): a bad signing of two elements has opposite signs'),
 ('t24', '(8.4): a bad signing of four elements has sum 0'),
 ('n24', 'at most 30928 signings that do not have sum 0 and are bad at some divisor prime to 3'),
 ('n24', 'single elements, not pairs, except the brief\'s two multisets'),
 ('q2', 'A bad signing is bad at 1 or at some fully live d > 1'),
 ('q3', 'A bad signing of four elements on an odd modulus has signs adding up to 0'),
 ('q3', '*Four elements.* A bad signing of four elements on an odd modulus has signs adding up to 0 (Theorem 6 for m = 4:'),
 ('plan', 'The descent stays inside the divisors of e: `quarter/two`\'s Lemma 2 (lines 99 to 107, read by me after the runs) shows "bad at d and no cell of d is p-full ⟹ bad at d/p", so the least divisor of e at which a signing is bad is 1 or fully live'),
 ('plan', 'for every multiset B of an even number m of elements'),
 ('k1', 'K_same(D) = 1 + Σ_(d > 1) P(v_d exists, v_d ≡ r, v_d met at no smaller divisor)'),
 ('p3', 'K′ is ANY number with K_same(E) ≤ K′ for every decoration E on every modulus prime to 3; s := K′ − 1'),
 ('common', 's := K′ − 1 as a parameter'),
 ('common', 'K_same(D) := E #{ v ∈ V_ε(D) : v ≡ r (mod 2) }'),
 ('msg', 'search the texts on few elements that T24\'s "Given" names'),
]
res = rd('result.md')
bad = 0
notin = 0
for k, q in quotes:
    ok = norm(q) in src[k]
    here = norm(q) in res
    bad += not ok
    notin += not here
    print('%s | %s | %s | %s' % ('found' if ok else 'NOT FOUND', 'stands in result.md' if here else 'NOT IN result.md', k, q[:80]))
print('quotations on the list: %d ; not found in their source: %d ; not standing in result.md word for word: %d' % (len(quotes), bad, notin))
outs = {p: rd(p) for p in sorted(glob.glob('*.out'))}
allsrc = dict(outs)
allsrc.update({'SRC:' + k: v for k, v in src.items()})
old = rd('result.as-returned.md')
nums = sorted(set(re.findall(r'\d+\.\d+|\d{4,}', res)))
print('numbers in result.md with a point or four digits: %d' % len(nums))
for x in nums:
    where = [p for p, t in allsrc.items() if x in t and p != 'checkrev.out' and p != 'checktext.out']
    print('%s | %s | %s' % (x, 'in the text as returned' if x in old else 'NEW', ', '.join(where[:5]) if where else 'IN NO FILE'))
