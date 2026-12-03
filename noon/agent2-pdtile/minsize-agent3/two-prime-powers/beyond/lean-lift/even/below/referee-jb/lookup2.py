# second look: the quoted sentences of the revised text, each looked up in the one file named for it
# (white space normalised, line breaks taken out); prints found / NOT FOUND and some surroundings
import re
E = "/home/agent3/lean/lift-check/even/"
def norm(s):
    return re.sub(r"\s+", " ", s)
checks = [
 ("kpairs/combination-pairs.final.md", "Of role P1, Theorem V needs Lemma X and Theorem 1 only", 0),
 ("kpairs/combination-pairs.final.md", "P2's Theorem 2 under these four hypotheses (the last line of its statement, which has no relation sign; by its referee's second look it \"means K′ < 1.009271 under H(5, 1/120), H(7, 1/2016), H(11, κ_11) and H(13, κ_13) together\"): the sum is 0.009270180645… (P2's `sums_joint2.out` prints 0.009270181; its referee's copy recomputed 0.009270180645), so K_same < 1.009271 for every decoration on every modulus prime to 3", 0),
 ("kpairs/combination-pairs.final.md", "P3's Theorem 6 is stated for every s with K′ ≤ 1 + s. Take s = 0.009271, by (a). Its conditions (C1) to (C3) hold for the pair κ = 0.182174603146, κ_3 = 0.176773:", 900),
 ("kpairs/combination-pairs.final.md", "by P3's program, run by me at this s", 300),
 ("kpairs/combination-pairs.final.md", "by the program of P3's referee", 300),
 ("kpairs/combination-pairs.final.md", "the four values that P3's text does not have", 0),
 ("kpairs/combination-pairs.final.md", "Numbers that differ: none.", 500),
 ("kpairs/combination-pairs.final.md", "The program, the five lines and the comparison are its copy's and are carried on that copy's report", 400),
 ("kpairs/combination-pairs.final.md", "Each of the three was written in the night of 29 November by a fresh instance and refereed by a fresh instance of its own in two looks; the replacements asked at the second looks are made and, by the three texts' own words, not read again by their referees.", 0),
 ("kpairs/combination-pairs.final.md", "Refereed on 29 November by a fresh instance of its own, briefed to assume that the text is wrong", 0),
 ("kpairs/combination-pairs.final.md", "its ten replacements, four of which correct words that it had itself suggested, are made, and it has not read them as made. Not in Lean; read by no person.", 0),
 ("kpairs/combination-pairs.final.md", "The three texts' proofs were not refereed again.", 200),
 ("kpairs/combination-pairs.final.md", "the quantity is the same in the three roles, with v_1 counted", 0),
 ("kpairs/combination-pairs.final.md", "K_even < 1.186869", 0),
 ("kpairs/p2/sums_joint2.out", "hypothesis c_q = kappa_q for q = 5, 7, 11, 13: sum = 0.009270181, K' < 1.009271", 0),
 ("kconst/one/result.md", "K_same(D) = 1 + Σ_(d > 1) P(v_d exists, v_d ≡ r, v_d met at no smaller divisor)", 250),
 ("kpairs/p3/result.final.md", "K′ is ANY number with K_same(E) ≤ K′ for every decoration E on every modulus prime to 3; s := K′ − 1", 150),
 ("kpairs/brief-kpairs-COMMON.md", "s := K′ − 1 as a parameter", 150),
 ("kpairs/brief-kpairs-COMMON.md", "K_same(D) := E #{ v ∈ V_ε(D) : v ≡ r (mod 2) }", 0),
 ("kpairs/p2/result.final.md", "For every decoration D on a modulus prime to 3", 200),
 ("kpairs/p2/result.final.md", "N_d := { v_d is new at d and v_d ≡ r (mod 2) }", 150),
 ("quarter/three/result.md", "A bad signing of four elements on an odd modulus has signs adding up to 0", 250),
 ("quarter/two/result.md", "A bad signing is bad at 1 or at some fully live d > 1", 0),
 ("round-n24/n24/result.final.md", "single elements, not pairs, except the brief's two multisets", 0),
 ("round-n24/n24/result.final.md", "at most 30928 signings that do not have sum 0 and are bad at some divisor prime to 3", 0),
 ("round-n24/n24/result.final.md", "on Z_385, one full group (6,6,4,4,4) at 5, (4,4,4,4,4,2,2) at 7, (4,2^10) at 11", 0),
 ("round24e/t24/result.final.md", "(8.2): a bad signing of two elements has opposite signs", 0),
 ("round24e/t24/result.final.md", "(8.4): a bad signing of four elements has sum 0", 0),
 ("round24e/t24/result.final.md", "sets of bad signings, and N(A), are closed under negating all signs", 0),
 ("round24e/t24/result.final.md", "t_X = NP(x+y)·NP(x+z)/2", 0),
 ("round24e/t24/result.final.md", "2·(NU(a+1)/2)·(NU(c+1)/2)", 0),
 ("round24e/t24/result.final.md", "M(z) + NP(y+z)/2", 0),
 ("round24e/t24/result.final.md", "Words as T22 uses them (its part 1, \"Setting and words\")", 0),
 ("below/plan/plan-below.md", "The descent stays inside the divisors of e: `quarter/two`'s Lemma 2 (lines 99 to 107, read by me after the runs) shows \"bad at d and no cell of d is p-full ⟹ bad at d/p\", so the least divisor of e at which a signing is bad is 1 or fully live", 0),
 ("below/plan/plan-below.md", "for every multiset B of an even number m of elements", 0),
 ("below/plan/plan-below.md", "h ≡ m − r gives the parity \"same\"", 0),
 ("below/plan/plan-below.md", "my remark, not checked by anyone", 0),
 ("below/plan/plan-below.md", "every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000)", 0),
 ("below/report-referee-ja.md", "I found no step that fails, no statement taken in a form its source lacks, and no constant or table entry that differs from my exact arithmetic, except one printed digit string (λ).", 0),
]
nf = 0
for path, s, ctx in checks:
    t = norm(open(E + path, encoding="utf-8").read())
    k = t.count(norm(s))
    if k == 0:
        nf += 1
    print("%s  [%d hit(s)]  %s : %s" % ("found    " if k else "NOT FOUND", k, path, s[:90]))
    if k and ctx:
        j = t.find(norm(s))
        print("      ...%s..." % t[max(0, j - ctx): j + len(norm(s)) + ctx])
print("strings:", len(checks), " not found:", nf)
