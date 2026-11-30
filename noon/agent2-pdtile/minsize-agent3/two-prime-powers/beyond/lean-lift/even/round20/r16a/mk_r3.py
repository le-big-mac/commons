"""assembles the compact part 3 of the text from the output files (no number of a run is typed by hand); the long form, with a
description of every program and its builders, is written by mk_r3_long.py into part3-long.md"""
import ast
def L(fn): return open(fn).read().rstrip('\n').split('\n')
def cut(x, k): return x if len(x) <= k else x[:k] + ' …'
def block(*parts): return '```\n' + '\n'.join(parts) + '\n```\n'
def pick(fn, starts, k): return [cut(x, k) for x in L(fn) if x.startswith(starts)]
KEYS = ["(7) Exc not empty for A or A'", "(7) eta or eta' not injective on S", '(9) C meets all five classes: multisets', "(9) largest N'(A) met there", 'under (4,4,4,4,4), C meets all five: largest S',
        'under (4,4,4,4,4): multisets', 'under (4,4,4,4,4): largest BAD', 'outside the five lists (Hypothesis H): multisets', 'outside the five lists (Hypothesis H): largest NP',
        'outside the five lists (Hypothesis H): largest 4 sC + S + NP', 'sC > 0', 'split level 2']
def rowrun(fn):
    l = L(fn); head, d = l[2].split(': {', 1); d = ast.literal_eval('{' + d)
    return [l[0], l[1], '   of its third line: ' + str({k: d[k] for k in KEYS if k in d})]
out = [open('r3-head.md').read(), open('r3-t.md').read()]
out.append("**The brief's multiset** (`rows1622.py`: the pieces by T18's counter; `recount20.py`: the count again by a program that shares no code with it). So 34434 = 22880 + 544 + 8832 + 2178 with the four sets pairwise disjoint (BAD is the size of the union), |S| = |N′(A)| = |N′(A′)|, X_W = 1872 + 336 with s_C = 0 and N′ of the class of sixteen empty; the count by the least divisor is the brief's:\n\n"
           + block(cut(L('rows1622-brief.out')[0], 640), L('recount20.out')[0]))
out.append("**`tables20.py`** (no counting; every line ASSERTED: the sums of T16's and T12's columns; the size lists of the kinds 7, 11, 13, 17, 19 for twenty elements and of the kinds 11, 13 for eighteen, where it finds T18's numbers 6, 6, 4, 4 and 2 again; five equal sums; the arithmetic of Theorem R20). Four of its lines:\n\n"
           + block(*pick('tables20.out', ('Lemma W20', 'Fact E20, kind 7', 'Lemma N20h', 'Theorem R20'), 420)))
out.append("**`cex18.py`** (Lemma U18 (IV), Lemma I20 (c)): A_X by the residues of the proof, the divisors of every signing of N′(A_X), and B_X (`injS`: the numbers of different restrictions of S to C ∪ P and to C ∪ P′):\n\n" + block(*[cut(x, 430) for x in L('cex18.out')[1:4]]))
out.append("**`u18.py`, eighteen elements on moduli prime to 3** (Fact E18⁺, Lemma U18 (I), (II), (III), |Exc| ≤ 34, |N′| ≤ 544 asserted for every signing of N′ and every multiset). Three builders: `plan` (a signing first, then two or three \"plans\" on different primes that make it bad there; this one makes the signings without a least divisor), `tmpl` (one full group with single elements at 7, 11, 13, 17 or 5 and matching residues at other primes), `blocks` (R14a's block builder, on 33 moduli made of 5, 25, 125, 7, 49, 11, 121, 13, 169, 17). \"Failures\" is the program's word for \"no least divisor\", which the assertion allows only with 11 or 13 in a minimal divisor; two kinds were met, and no other:\n\n"
           + block(*[x for fn in ('u18-plan-11.out', 'u18-tmpl-12.out', 'u18-blocks-13.out') for x in pick(fn, ('seed ', 'assertions:', 'failures by'), 400)]))
out.append("**`u18.py`, twenty elements on moduli prime to 15** (Fact E20 (ii): |E(B)| ≤ 128 asserted; in the run with seed 24 also \"the kinds 11, 13 exclude the kind 7\" and \"at most 28 of the kinds 11, 13\"), **and `two7.py`** (Fact E20 (i): both levels of 7 live, no signing bad at a divisor with 49; a weak test, as its second line shows: the builder rarely makes such a signing even where it can). Seed 21: block and structure builders on 18 moduli made of 7, 49, 343, 11, 121, 13, 169, 17, 19; seeds 23 and 24: the signing-first builder. NOT built: two full groups of odd sizes at one level of 7 with a bad signing; signings of the kinds 17, 19 (the lemma says there are none):\n\n"
           + block(cut(L('e20-21.out')[0], 300), cut(L('e20-21.out')[1], 300), cut(L('e20plan-23.out')[0], 300), cut(L('e20plan-24.out')[0], 300), *pick('e20plan-24.out', ('numbers of signings', 'primes of the bad', 'the kinds'), 420), *[cut(x, 330) for x in L('two7-2.out')[:2]]))
RUNS = ('rowtest-usual-2.out', 'rowtest-rec-3.out', 'rowtest-p11-4.out', 'rowtest-usual-5.out'); bx = {}
for fn in RUNS:
    for sp, (xw, bad, sc) in ast.literal_eval('[' + L(fn)[3].split(': [', 1)[1]):
        bx[sp] = max(bx.get(sp, 0), xw)
BOUND = {(12, 2, 2): 2202, (10, 4, 2): 2208, (8, 6, 2): 2168, (8, 4, 4): 2168, (6, 6, 4): 2226}
assert all(bx.get(sp, 0) <= b for sp, b in BOUND.items()) and all(v <= 2092 for sp, v in bx.items() if sp not in BOUND)
xline = 'the largest X_W met in the four runs, by the 3-split of C (from their fourth lines; the bounds of Lemma W20 are 2202, 2208, 2168, 2168 and 2208 + s_C; checked by the program that assembles this part): ' + ', '.join('%s: %d' % (sp, bx.get(sp, 0)) for sp in BOUND)
out.append(open('r3-row.md').read() + '\n' + block(*[x for fn in RUNS for x in rowrun(fn)], xline))
out.append("**`fam20.py`** (the family of the record: its ten pairs keep their residues modulo 81 and are dealt at random to the classes modulo 5, two pairs each, and modulo 7 with sizes (4,4,4,2,2,2,2); (1) to (6) ASSERTED for every placement, and for a placement with 34434: P ∪ P′ a class modulo 5, |S| = 544, X_W = 2208, |N′(B)| = 2178, s_C = 0). On its lines with X_W above 2208 (which needs s_C > 0) the two pairs lie in two classes modulo 5 and |S| is small: the trade of Lemma H20, in counts:\n\n" + block(*[cut(x, 200) for x in L('fam20-41.out')]))
out.append("**`v18.py`** (Lemma V18: eighteen elements with classes (4,4,4,3,3) at level 1 or 2 of 5 and the residues of the proof, or others, at 7; |N′| ≤ 34 ASSERTED), **`u18.py` with twenty elements on moduli prime to 3** (Lemma N20h ASSERTED for the five lists, and |N′| ≤ 2106 for every other multiset: Hypothesis H as a test) **and `hcand.py`** (Hypothesis H on eleven named structures outside the five lists on Z_175, thirty placements modulo 7 each; these are the largest |N′| outside the five lists that I know: counts, not a bound):\n\n"
           + block(*[cut(x, 330) for x in L('v18-1.out')], *[cut(x, 330) for x in (L('n20-tmpl-31.out')[0], L('n20-tmpl-31.out')[2], L('n20-blocks-33.out')[0], L('n20-blocks-33.out')[2])], *[cut(x, 200) for x in L('hcand-7.out')]))
out.append(open('r3-g.md').read())
open('r3.md', 'w').write('\n'.join(out))
print('r3.md written:', sum(len(x) for x in out), 'characters')
