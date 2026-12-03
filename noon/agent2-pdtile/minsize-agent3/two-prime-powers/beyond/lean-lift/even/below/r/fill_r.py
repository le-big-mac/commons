# puts result.md together: fills the marks @@PART0@@, @@UVALS@@, @@PART4@@ of the draft with text whose numbers
# are read from the output files (the table of the tests, U(m), times); quotations are cut from their files by search.
import re, os, datetime

R = '/home/agent3/lean/lift-check/even/'
def src(p): return open(R + p, encoding='utf-8').read()
def must(text, q, name):
    assert q in text, (name, q[:60])
    return q

o21 = src('round21/o21/result.final.md'); o23 = src('round23/o23/result.final.md')
t21 = src('round21/t21/result.final.md'); t23 = src('round23/t23/result.final.md'); t24 = src('round24e/t24/result.final.md')
q_o21 = [must(o21, s, 'O21') for s in [
    "(a,b), a ≥ b ≥ 2: both slices are 0 (the third class is empty), so the whole sum is 0 at y, and ε is bad at e: II ⊂ N(B).",
    "(a,b,1) with the single element u: (ε|C_a, −ε(u)) ∈ N(C_a ∪ {u}) and the same for C_b (Lemma G (i)); these sets are closed under negation (H): |II| ≤ 2·⌊ν(a+1)/2⌋·⌊ν(b+1)/2⌋; III = ∅.",
    "(a,b,c), all at least 2, exactly one odd (c, say; the sum is odd, so one or three sizes are odd): (ε|C_a, −ε|C_c) ∈ N(C_a ∪ C_c): |II| ≤ ν(a+c)·2^b, and likewise ≤ ν(b+c)·2^a; the smaller is taken.",
    "(a,b,c) all odd and at least 3: for each pair of classes (ε|C_s, −ε|C_t) is in N of an even number of elements, so σ(C_s) = σ(C_t) or it is in N′(C_s ∪ C_t). So either the three sums are equal (M = Σ_s ∏_t C(c_t, (c_t + s)/2) signings, s odd) or some pair gives a signing of N′: |II| ≤ M + Σ over the pairs of ν′(c_s + c_t)·2^(c_u).",
    "the five rules do not use the number of elements",
    "III(B) lies in \"ε|C_t ∈ Bad(C_t) for every nonempty class\" (Lemma T): |III| ≤ ∏ b(c_t), which is 0 if a class has one element."]]
q_t23 = must(t23, "of the number of elements their arguments use only that the total is odd", 'T23')
q_rules = "(a,b), a ≥ b ≥ 2: II ⊂ N(B), |III| ≤ b(a)·b(b). (a,b,1): |II| ≤ 2·(ν(a+1)/2)·(ν(b+1)/2), III = ∅. (a,b,c), all at least 2, one odd (c): |II| ≤ the smaller of ν(a+c)·2^b and ν(b+c)·2^a. All odd and at least 3: |II| ≤ M + Σ over the pairs of ν′(c_s + c_t)·2^(c_u), M = Σ_s ∏ C(c_t, (c_t + s)/2)"
must(t23, q_rules, 'T23 rules'); must(t21, q_rules, 'T21 rules')
q_o23 = must(o23, "which fixes ε on C_17 ∪ C_3, and then ε|C_3′ has the sum of ε|C_3: at most 3 patterns", 'O23')
q_t24a = must(t24, "(c) is also the rule for a pair of odd classes in the proof of T15's Lemma S (again in T17, T19, O21, O23)", 'T24')
q_t24b = must(t24, "and if all three sums differ the signing is counted in every t: at most min(t_X, t_Y, t_Z)", 'T24')
q_t24c = must(t24, "The proofs do not use the number of elements, except in the names of the splits in (R1) and in this sentence", 'T24')

# U(m)
uv = []
for l in open('psi3_r.out', encoding='utf-8'):
    mm = re.match(r'm=\s*(\d+): patterns\s+(\d+); U\(m\) =\s+(\d+);', l)
    if mm: uv.append((int(mm.group(1)), int(mm.group(2)), int(mm.group(3))))
assert [u[0] for u in uv] == list(range(5, 40, 2))
UVALS = ", ".join(str(u[2]) for u in uv) + " (from " + ", ".join(str(u[1]) for u in uv) + " patterns)"
cnt_lines = [l for l in open('psi3_r.out', encoding='utf-8') if l.startswith('m=') and 'largest |N(B)| counted' in l]
ncount = re.search(r'exact counts of \|N\(B\)\| on moduli prime to 3: (\d+) multisets', open('psi3_r.out', encoding='utf-8').read()).group(1)
cnt_txt = "; ".join(re.sub(r'm=\s*(\d+): largest \|N\(B\)\| counted\s+(\d+) \(.*\); U\(m\) = (\d+); count <= U: True; NU\(m\) of the texts (\d+)\s*', r'm = \1: \2 of \3', l) for l in cnt_lines)
assert 'False' not in "".join(cnt_lines)

lv = {}
for l in open('live_r.out', encoding='utf-8'):
    mm = re.match(r'  (.+): (\d+)$', l.rstrip('\n'))
    if mm: lv[mm.group(1)] = mm.group(2)
assert lv['viol'] == '0' and lv['need: m < need and a signing'] == '0' and 'VIOLATIONS: 0' in open('live_r.out', encoding='utf-8').read()
wl = [l for l in open('which_r.out', encoding='utf-8') if l.startswith('m=')]
assert len(wl) == 22 and all('T1 smaller in 0,' in l and 'equal in 0;' in l for l in wl)
for l in wl:
    a = re.search(r'sum of T3\) = (\d+), floor\(2\^m \* sum of min\) = (\d+)', l); assert a.group(1) == a.group(2)
# the table of the tests
summ = open('count-summary.out', encoding='utf-8').read().split('\n')
nms = re.search(r'multisets in all: (\d+)', summ[1]).group(1)
rows = {}
for l in summ[3:]:
    if ' | ' in l:
        p = l.split(' | '); rows[p[0]] = p[1:]
assert all(r[3] == '0' for r in rows.values())
def row(name, label=None):
    r = rows[name]
    return f"| {label or name} | {r[0]} | {r[1]} | {r[2]} |"
sel = [
 ("Lemma T: Bad = N + II + III", "(T): Bad = N ∪ II ∪ III"),
 ("(T<) bad at d iff bad at its part prime to 3", "(T<), as an equality of sets, per divisor"),
 ("(T>) bad at d iff every part is bad at d", "(T>), as an equality of sets, per divisor"),
 ("three classes: bad at 3^j0 iff the three class sums are equal", "(T=) at e = 1: bad at 3^(j_0) iff equal sums"),
 ("(G)(i): for every signing of II the pair signing lies in N of the two classes", "(P4): the pair signing lies in N, per pair of classes"),
 ("pair with different sums: the pair signing lies in N' of the two classes", "(P4): in N′ when the sums differ, per pair"),
 ("rule D (own numbers), all rows of three classes", "**rule D** (D2), every row of three classes, with the multiset's own numbers for N′ of the pairs"),
 ("rule D (table numbers), all rows of three classes", "**rule D** (D2), every row of three classes, δ with the numbers of T24's \"Given\""),
 ("rule D (table), three even classes", "rule D, three even classes (δ)"),
 ("rule D (table), three odd classes", "rule D, three odd classes (δ)"),
 ("rule D (own), three even classes", "rule D, three even classes (own numbers)"),
 ("rule D (own), three odd classes", "rule D, three odd classes (own numbers)"),
 ("S_X against u_X (table), three even classes", "S_X against u_X, three even classes"),
 ("S_Y against u_Y (table), three even classes", "S_Y against u_Y, three even classes"),
 ("S_Z against u_Z (table), three even classes", "S_Z against u_Z, three even classes"),
 ("S_X + D against t_X (table), three even classes", "S_X ∪ D against t_X, three even classes"),
 ("S' against (R4), (R4') with rule D (table), three even classes", "S′ against (D3), three even classes"),
 ("S_X against u_X (table), three odd classes", "(O3): S_X against u_X, three odd classes"),
 ("S_Y against u_Y (table), three odd classes", "(O3): S_Y against u_Y"),
 ("S_Z against u_Z (table), three odd classes", "(O3): S_Z against u_Z"),
 ("S_X + D against t_X (table), three odd classes", "(O3): S_X ∪ D against t_X"),
 ("S' against (R4), (R4') with rule D (table), three odd classes", "(O3): S′ against its bound"),
 ("S' against (R4), (R4') with rule D (own), three odd classes", "(O3): S′ against its bound, own numbers"),
 ("|E| is the sum over s of the products of binomials", "the number of E equals the sum of the products (both parities)"),
 ("II against the row's number for II (three odd)", "(O3): II against the row's number for II"),
 ("mixed row (X odd; Y, Z even): no signing of II is bad at 3^j0", "(O4) (a)"),
 ("(b): II_= (table), X odd; Y, Z even", "(O4) (b)"),
 ("(c): II_≠ (table), X odd; Y, Z even", "(O4) (c)"),
 ("(R6'') (table), X odd; Y, Z even", "(O4) (R6″)"),
 ("(R6) (table), X odd; Y, Z even", "(O4) (R6)"),
 ("(R6) (own), X odd; Y, Z even", "(O4) (R6), own numbers"),
 ("(R6) (table), X even; Y, Z odd", "T24's (R6) itself (even m)"),
 ("(R6'') (table), X even; Y, Z odd", "T24's (R6″) itself (even m)"),
 ("(c): II_≠ (table), X even; Y, Z odd", "T24's L996 (c) itself (even m)"),
 ("(R5) table numbers", "(O5) / (R5), both parities of m"),
 ("(R5): III empty", "(R5): III = ∅"),
 ("(m-1,1): II and III empty", "(O1): (m − 1, 1): II = III = ∅"),
 ("two classes: II inside N(B)", "(O2): II ⊂ N(B)"),
 ("III against the product of the b(c_t)", "III against ∏ b(c_t)"),
 ("III against the product of the classes' own numbers of bad signings", "III against the product of the classes' own numbers of bad signings"),
 ("row (odd m)", "the whole row, odd m: Bad(B) against NU(m) + II + III"),
 ("os: row (m)", "(O6) os, row (m)"),
 ("os: row (m-1,1)", "(O6) os, row (m − 1, 1)"),
 ("os: two classes", "(O6) os, two classes"),
 ("os: three odd classes", "(O6) os, three odd classes, each at least 3"),
 ("os: three odd classes, a class of one", "(O6) os, (a, c, 1) with a, c odd"),
 ("os, a class of one: II with a sum other than +-3 against (R5) without E (table)", "(O6): II with a sum other than ±3 against (R5) without E, (a, c, 1), a, c odd"),
 ("os: one odd, two even", "(O6) os, one odd and two even classes"),
 ("os: two even and a class of one", "(O6) os, (a, c, 1) with a, c even"),
 ("os remark: (a,c), c in {2,4}: III with a sum other than +-3 against (bad of c) x (own os of a)", "Remark O7 (own numbers)"),
]
TABLE = "| check | cases | cases with a signing | largest count / bound |\n|---|---|---|---|\n" + "\n".join(row(a, b) for a, b in sel)

orow = open('oddrows_r.out', encoding='utf-8').read()
mine = re.findall(r'm=\s*(\d+): rows\s+\d+; largest row\s+(\d+) at (\([^)]*\)); exact b\(m\)\s+(\d+); not below: (\w+); os by the rule\s+(\d+) at (\([^)]*\)); os in the texts\' lists: (\w+)', orow)
assert len(mine) == 11 and all(x[4] == 'True' for x in mine)
ROWS = ", ".join(x[1] for x in mine[1:]); EXACT = ", ".join(x[3] for x in mine[1:]); OSR = ", ".join(x[5] for x in mine)
o7 = re.findall(r'm=\s*(\d+): os with O7\s+(\d+) at (\([^)]*\)); row \(m-2,1,1\): os number (\d+); os in the texts\' lists: (\w+)', orow)
assert len(o7) == 11
OS7 = ", ".join(x[1] for x in o7); OSM2 = ", ".join(x[3] for x in o7); OST = ", ".join(x[4] for x in o7 if x[4] != 'None')
dch = re.search(r'rows: (\d+); rows where rule D makes the bound for S\' smaller: (\d+)', orow)
plan_nums = "8, 28, 96, 346, 1262, 4668, 17454, 65832, 249772, 953916"
assert plan_nums in src('below/plan/plan-below.md') and ROWS == plan_nums

first = datetime.datetime.fromtimestamp(os.path.getmtime('heads.py'), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')

PART0 = f"""## 0. In short

*What is proved* (part 2 has the statements, part 3 the proofs; each is for every number of elements of the kind named).
1. **Rule D** (Statement 1): the signings of II whose three class sums are pairwise different number at most δ = min(P(x+y)·2^z, P(x+z)·2^y, P(y+z)·2^x), for every row of three classes and every parity; beside (R4): |S′| ≤ u_X + u_Y + u_Z + min(t_X, t_Y, t_Z, δ). The plan's sketch is right. Its step is not new: it is the rule for a pair of classes that the odd tables have for three odd classes (O21, T21, T23, O23: "Σ over the pairs of ν′(c_s + c_t)·2^(c_u)") and T24's Lemma L996 (c); rule D takes the smallest of the three pairs where those tables add them, and only for the signings with three different sums. In a row of mixed parity D is T24's II_≠. For the rows of three classes of one parity with at most 24 elements rule D makes no number smaller ({dch.group(2)} of {dch.group(1)} rows change, `oddrows_r.out`): it matters only where the pairs of classes have 26 elements or more.
2. **The rules for an odd number of elements** (Statement 2, (O1) to (O6)): every case of the first split, each with what it counts and what it takes of the classes, and the rule for os. The plan's statement 4 holds clause for clause; I found no false clause in it. (O1), (O2), (O5) and |III| ≤ ∏ b are the rules that O21, T21, T23 and O23 state (quoted in part 5); (O3) and (O4) are T24's (R4), (R4′), (R6), (R6″) with the parities exchanged, and are never larger than the two rules that the odd tables have in their place. With the numbers of T24's "Given" for the classes the largest rows for m = 5, …, 23 are {ROWS}, never below the exact {EXACT}; they are the plan's numbers.
3. **Odd sizes at divisors prime to 3** (Statement 3): |N(B)| ≤ U(m), the sum over the patterns prime to 3 of R3's Lemma B / B⁺ term; the descent stays inside the divisors of e, and (T6), which the plan had not read, is proved in three lines. **The plan's "smaller of R3's term and R1's Lemma C term" is always R3's term** (proved in three lines for every pattern and every m ≥ 3; `which_r.out`: strictly smaller for every pattern prime to 3 at every odd m from 5 to 41 and at 51, 61, 81): R1's Lemma C adds nothing to this bound, and no number changes. U(25) = {uv[10][2]}, U(27) = {uv[11][2]}, …, U(39) = {uv[17][2]} (all in Statement 3); U(m) ≥ NU(m) of the texts for m ≤ 23.
4. *Added, not in the plan:* in the rule for os, the rows (a, c, 1) with a, c odd may take the (R5) number without E (the plan's program takes the smaller of S′ and the whole (R5) number there; both are right); Remark O7 (a second class of two or four elements: b(c)·os(a)); the remark that Statement 3 holds for N′ of an even number of elements with the same terms.

*Where I departed from the plan* (part 5): no statement of the plan failed; the one detail of its sketches that does not do what it says is the second term of statement 5 (item 3 above). The plan asks to re-read "that (G) (i) is used at an e > 1": that is true and not needed. The plan calls rule D "one more one-line rule"; the line stands in the odd tables. The plan's sentence for os is proved as it stands; for m = 15, 17, 19 it gives numbers below the os(r) of the texts' lists ({mine[6][5]}, {mine[7][5]}, {mine[8][5]} against 4384, 15344, 57346), which is no contradiction: those three are the texts' table numbers for all bad signings of the splits other than (m − 2, 1, 1); in the row (m − 2, 1, 1) the rule gives exactly the numbers that T24 quotes from T18, T20, T22 and proves for twenty-one (1236, 4584, 17212, 65016).

*Tests* (part 4): {nms} multisets of 9 to 23 elements on Z_9, …, Z_315, every signing and every divisor, in exact integer arithmetic; no bound exceeded, no inclusion false. Unlike the plan's random test, the designed families have signings of II outside E: S′ in {rows["S' against (R4), (R4') with rule D (table), three even classes"][1]} multisets of three even classes and {rows["S' against (R4), (R4') with rule D (table), three odd classes"][1]} of three odd classes, (R6) for odd m in {rows["(R6) (table), X odd; Y, Z even"][1]}, T24's own (R6) for even m in {rows["(R6) (table), X even; Y, Z odd"][1]}, D in {rows["rule D (table numbers), all rows of three classes"][1]} (of which only {rows["rule D (table), three even classes"][1]} with three even and {rows["rule D (table), three odd classes"][1]} with three odd classes). Statement 3: {ncount} multisets of 5 to 19 elements on moduli prime to 3 for the sum, and {lv['multisets']} multisets of 5 to 16 elements for its clauses one by one ({lv['fully live d']} fully live divisors, {lv['with a bad signing']} of them with a bad signing).

*Not proved:* any bound for β(m), m ≥ 25; any number NP(r) for r ≥ 26 (the other role's); that any bound here is attained beyond the equalities that the tests met; (8.4), R3's and R1's lemmas and Q2's Lemmas 1, 3, 5 are quoted, not proved again. *Numbered hypotheses:* none.

*Times* (by command): my first file is stamped {first}; this text was put together at {now}."""

PART4 = f"""## 4. The tests

Programs (all in this folder, each run through `cap2g.sh`, one at a time): `rules_r.py` (the rules as formulas, integers), `count_r.py` (exact counts), `agg_r.py` (puts the tables of the runs together: `count-summary.out`), `oddrows_r.py` (the odd rules as a table for m ≤ 23), `psi3_r.py`, `live_r.py`, `which_r.py` (Statement 3). **Exactness:** "bad at d" is decided in Z[x]/(Φ_d): the elements are the integer vectors x^b mod Φ_d, packed in base K = 2·m·(largest entry) + 1 into 64-bit words, so that a signed sum is 0 exactly if every word is 0; every one of the 2^m signings and every divisor of n is taken; N, II, III are formed from the definitions (II = bad at some d with v_3(d) = j_0, and so on), not from Lemma T.

**Families** (seven runs, {nms} multisets): *random* (two runs, sizes 9 to 15 and 9 to 17: elements drawn from 3 to 9 residues of Z_n, n ∈ {{9, 15, 27, 45, 75, 105, 135, 225, 315}}); *planted* (sizes 10 to 16 and 17 to 20: three classes with signed residue counts a, a − k, a − l modulo 5 or 7, so that a signing of II with class sums differing by 5k, 5l (or 7k, 7l) exists, on Z_15, Z_21, Z_45, Z_63, Z_75, Z_105, Z_147, with random cancelling pairs and lifts); *plantedD* (sizes 12 to 20 and 21 to 23: the same with k, l, k − l all different from 0); *big* (twelve multisets of 20 to 23 elements on Z_15 written by hand: (10,10,2), (12,8,2), (10,8,4), (8,8,6); (11,9,1), (11,9,3), (9,7,5), (9,9,3); (5,8,8), (5,10,6); (6,7,7), (10,5,5)). The random runs met no signing of II outside E in a row of three classes of one parity and none in II of a mixed row (as the plan's test); the planted ones did.

For each check: the number of multisets (or pairs of classes, or divisors) to which it applied, the number in which the counted set was not empty ("with a signing"; for an equality or inclusion: the number of checks), and the largest count/bound as a ratio. "Own numbers" means the bound formed with the multiset's own |N(A ∪ A′)|, |N′(A ∪ A′)|, |Bad(C)|; otherwise with the numbers b(r), NP(r), NU(r) of T24's "Given". No check failed in any run (every file ends with "VIOLATIONS: 0"; `agg_r.py` asserts it).

{TABLE}

(The full table, with the forms "own" and "table" of every check and the checks of T24's (R4′) without rule D, is `count-summary.out`; the runs are `count-*.out`.)

*What the counts exercised and what not.*
- **Rule D:** {rows["rule D (table numbers), all rows of three classes"][1]} multisets have a signing with three different class sums; almost all of them are rows of mixed parity, where D = II_≠ and the count reaches half of the bound (largest ratio {rows["rule D (own numbers), all rows of three classes"][2]}). In these families a row of three classes of one parity with such a signing needs 21 elements or more (the class sums differ by multiples of 10 or 14; my arithmetic, not a search): {rows["rule D (table), three even classes"][1]} multisets with three even classes (largest {rows["rule D (table), three even classes"][2]}) and {rows["rule D (table), three odd classes"][1]} with three odd classes (largest {rows["rule D (table), three odd classes"][2]}; with own numbers {rows["rule D (own), three odd classes"][2]}). The inclusion (D1) was checked signing by signing in all of them. **Not exercised:** a row where δ is the smallest term of (D3); there is none below 26 elements in a pair ({dch.group(2)} of {dch.group(1)} rows).
- **(O3), S′ for three odd classes:** {rows["S' against (R4), (R4') with rule D (table), three odd classes"][1]} multisets with a signing of S′; each of u_X, u_Y, u_Z and t_X is met as an equality in small cases. Among the multisets of 20 to 23 elements the largest ratios are |S′| = 232 of 1940 (`count-big.out`) and, for the rule for os in a row of three odd classes, 56148 of 369882 (`count-plantedD-21-23.out`); I did not look up which first splits these are.
- **(O4):** {rows["(R6) (table), X odd; Y, Z even"][1]} multisets with a signing of II; (R6) is met as an equality with own numbers ({rows["(R6) (own), X odd; Y, Z even"][2]}); (c) reaches half of its bound. (R6) and (R6″) were counted only in the rows without a class of one element ({rows["(R6) (table), X odd; Y, Z even"][0]} multisets); (a), (b), (c) in every row of mixed parity ({rows["(b): II_= (table), X odd; Y, Z even"][0]}).
- **(O5), (R5):** met as an equality with the table numbers ({rows["(R5) table numbers"][2]}; in `count-big.out` 116656 of 118364 for (11,9,1)).
- **(O6):** the rule for os had a bad signing with a sum other than ±3 to count in every row kind but (m) and (m − 1, 1) (in the rows of these two kinds no multiset of my families had a bad signing with a sum other than ±3: **not exercised**). The clause "(R5) without E" is met as an equality (2 of 2), on {rows["os, a class of one: II with a sum other than +-3 against (R5) without E (table)"][1]} multisets. **Remark O7:** {rows["os remark: (a,c), c in {2,4}: III with a sum other than +-3 against (bad of c) x (own os of a)"][1]} multisets with a signing, equality met; how many of them have c = 4 I did not count.
- **III:** {rows["III against the product of the b(c_t)"][1]} multisets with a signing of III (both parities of m); ∏ b(c_t) is met as an equality.
- T24's own (R6), (R6″), L996 (c) for even m, which the plan's test had not exercised: {rows["(R6) (table), X even; Y, Z odd"][1]} multisets with a signing of II.

**The odd rules against the exact values** (`oddrows_r.out`; the classes take b(r), NP(r), NU(r) of T24's "Given"): for m = 5, 7, …, 23 the largest row is (m − 2, 1, 1) every time, with {ROWS}, against the exact {EXACT}: never below, equal for m = 5, 7, 9. These are the numbers of the plan's `check24.out` (asserted by `fill_r.py`). The rule for os gives, for m = 3, 5, …, 23: {OSR} (the largest row is (m − 2, 2) from m = 5 on); with Remark O7, formed recursively: {OS7}; the texts' lists have {OST} for m = 3, …, 19. In the row (m − 2, 1, 1) the rule gives {OSM2} for m = 3, …, 23: for fifteen to twenty-one these are the numbers of T18's Lemma 15s (1236), T20's Lemma L173 (i) (4584), T22's Lemma L193 (i) (17212) as T24 quotes them, and of T24's Lemma L213 (i) (65016).

**Statement 3** (`psi3_r.out`): U(m) in exact fractions with my own listing of the patterns; for m = 5, …, 23 it equals the plan's `chk_p3.out` (2, 10, 36, 130, 494, 1780, 6370, 23750, 88876, 330946: read there by me, not asserted by program) and is not below NU(m) of the texts; U(m)/M(m) falls from 0.2879 at m = 13 to 0.2156 at m = 39. Exact counts of |N(B)| on moduli prime to 3 ({ncount} multisets on Z_5, Z_7, Z_25, Z_35, Z_55, Z_175, Z_385, 5 to 19 elements, designed heavy structures and random ones): the largest counts against U(m): {cnt_txt}. *Clause by clause* (`live_r.py`, `live_r.out`; exact counts and exact fractions): {lv['multisets']} multisets of 5 to 16 elements on Z_5, Z_25, Z_35, Z_49, Z_55, Z_65, Z_125, Z_175, Z_245, Z_385 and on Z_15, Z_45, Z_75, Z_105, Z_225 (there (ii) and (iii) were checked also for the fully live divisors divisible by 3; random ones, heavy classes with single elements, full sets of residues, and unions of signed full sets of residues of two primes, which have a bad signing at a fully live divisor with two primes). (i): every signing of N′(B) (of N(B) for odd m) is bad at a fully live divisor prime to 3: no exception. (ii): the level v_p(d) is live for every prime of every fully live d, and the patterns of one multiset are different: no exception. (iii): {lv['fully live d']} fully live divisors ({lv['fully live d prime to 3']} prime to 3), {lv['with a bad signing']} with a bad signing ({lv['with a bad signing, prime to 3']} prime to 3; {lv['two primes or more, with a signing']} with two primes or more): none with m < need, none above 2^m·T3 or above 2^m·T1; Q2's Lemma 5 (at least 1 + s(e) cells) in all. T3 is met as an equality (for instance five elements, one in each class modulo 5); T3 was the smaller term in all {lv['T3 smaller']} cases, T1 in {lv['T1 smaller']}. `which_r.out` goes, for odd m = 5, …, 41 and 51, 61, 81, through every pattern prime to 3 with need ≤ m (1679 patterns at 39, 1932393 at 81): T3 < T1 in every one, and the two sums are equal. **Not exercised:** any m above 19 by count; patterns of rank 2 or more with a bad signing were not counted apart.

## 5. Where I departed from the plan, and what the odd tables state

**The plan's statement 3 (rule D).** Proved as sketched. Changes: (i) stated for every row of three classes, any parities ((D2)), and put beside (R4) as (D3); (ii) the plan's "(G) (i) is used at an e > 1, which holds because the three sums are not equal" is true ((T=) at e = 1) and is not used: the pair signing lies in N and has a sum other than 0, which is the definition of N′; (iii) the plan gives T24's Lemma L996 (c) as the argument; T24 itself says of that step: "{q_t24a}", and I read it in O21, O23 (their fifth rule, quoted below) and in T21 and T23. T24's proof of (R4) counts the same signings by "{q_t24b}".

**The plan's statement 4 (odd m).** Every clause holds. What the proofs of T24's part 2 need changed is said at each rule in part 3 ("What changes"); T24's own sentence is "{q_t24c}", and that sentence is about its rules for an even total. *What the odd tables state.* O21 (proof of its Lemma S21: "{q_o21[4]}"), in its words: "{q_o21[5]}"; "{q_o21[0]}"; "{q_o21[1]}"; "{q_o21[2]}"; "{q_o21[3]}". O23 has the same five rules (read; its fifth is "other than (17,3,3)", with an argument of its own for that row), and T21 and T23 state them in one sentence each, the same in both: "{q_rules}" (T23 adds: "{q_t23}"). Compared with mine:
- (O1), (O2), (O5) and |III| ≤ ∏ b(c_t): **the same** as their rules for (m), (m − 1, 1), (a, b), (a, b, 1) and III.
- (O4): theirs is |II| ≤ min(ν(a+c)·2^b, ν(b+c)·2^a) with c the odd class. **Mine is finer and never larger:** the two orders of (R6) are at most NU(x+y)·2^z and NU(x+z)·2^y by their third option.
- (O3): theirs is |II| ≤ M + Σ over the pairs of ν′·2^(third). **Mine is finer and never larger:** |E| = M, and u_X + u_Y + u_Z + min(t_X, t_Y, t_Z, δ) ≤ (1/2 + 1/3)·Σ over the pairs of P·2^(third), because u_X ≤ P(x+y)·M(z) ≤ P(x+y)·2^z/2 (and u_Y, u_Z with the two other pairs) and δ is at most a third of the sum. O23's argument for its row (17,3,3) ("{q_o23}") is the step |S_X| ≤ P·M(z) of (R4).
- (O6): none of the four odd tables states a rule for os for every m in the lines that I read; the texts' numbers os(r) are per size (T24's "Given"). The rule is the plan's; the clause for (a, c, 1) and Remark O7 are additions of mine in this text, and I did not search T12 to T22 for them (they are not among the texts I was given); T24's Lemma L213 (i) is the clause for (19, 1, 1).

**The plan's statement 5.** Proved as sketched, with (ii) written out, and with one change: the plan takes "the smaller of `root/three`'s Lemma B or B⁺ term and `root/one`'s Lemma C term"; the second is never smaller than the first ((iii′), proved; the plan's program computes both and its numbers are those of the first alone), so Statement 3 has R3's term only and does not rest on R1. (The inequality does not use the parity of m: where the plan's program takes the smaller of R3's term and R1's plain Lemma C term for even m, the second is idle there too; what its function PPE does with R1's Lemmas E and F is not touched here.) I found the inequality by the count of `live_r.py` and then proved it; I searched R3 for the stems \"root/one\", \"γ(\" and R1 for \"root/three\", \"merged\", \"keeps all\" and found no comparison of the two terms; no other text was searched. The plan's "the least divisor of e at which a signing is bad is 1 or fully live": for odd m it is never 1; for even m the statement is about N′(B) only (part 3, end).

## 6. What I did not read

Read: the brief; the plan whole and its `rulesrun9.py` whole; of its outputs `check24.out` (the lines "check odd"), `chk_p3.out`, three lines of `run-best-200.out`. T24: lines 1 to 46 (parts 0 and 1 down to Theorem A24's head) and 111 to 140 (Statements 10 to 13, part 2 down to the proof of Remark R1842′). R3: lines 63 to 250 (§1 to §3). R1: lines 72 to 186 (§1 to §4). Q2: lines 75 to 111 (§1 with Lemma 1, (1), Lemma 2) and 167 to 180 (Lemma 5). T23: the heads of its statements, Lemma S23 and its proof (the rules; not the table). O23: lines 198 to 214 (the proof of its Lemma S23). O21: lines 169 to 175. T21: the one sentence with the rules, found by search.

Not read: N24; `limit/limits.md`; everything in `kpairs/`; `root/two`; `quarter/three` (Lemma G is proved again here); R1 from §5 on and R3 from §3a on (Lemmas E, F, Theorem 1′, Theorem H); Q2's §2 and §4 to §9 (its Lemma 3 is quoted through R1's (T3)); the tables and tests of T24, O21, T21, T23, O23 and their parts on the divisors prime to 3; the note `beyond-up-sets.md` and `signs-where-it-stands.md` (not opened); N1, T12 to T22 and every other text not named in the brief (not opened; what I say of T15, T18, T20, T22 is T24's quotation); the plan's test programs; any referee's report; the other role's folder.

Resting on a search and not on a reading: T21's sentence with the rules; that T23's and T21's sentences are equal (asserted by `fill_r.py` on one string); the quotations of this part (cut by `fill_r.py`, each asserted to stand in its file).

## 7. Whose is what

- The Rules, (R4′), Lemma L996, the names E, S′, S_X, D: T24 and the texts it names. Lemma T, (G), (H): N1 and Q3 as T24 quotes them; the proofs in part 3 are written by me from the definitions.
- Rule D, the rules for odd m as a list, the rule for os, the route of Statement 3 with "the smaller of the two terms": **the planner's** (plan, statements 3, 4, 5). The step of rule D stands in the odd tables and in T24 (part 5).
- The five rules for an odd total: T17, T19 (by O21's and T23's heads; not opened), O21, T21, T23, O23.
- The terms of Statement 3: R3's Lemmas B, B⁺ (with its Lemmas A, P, C) and R1's Lemma C; the descent: Q2's Lemma 2; (T5), (T6): Q2 §1, Lemma 5.
- Made in this text: the statement of rule D for every row of three classes with (D3), (D4); the written proofs of (O1) to (O6) with what changes against T24's part 2; the comparison with the odd tables' rules ("never larger"); in (O6) the clause "(R5) without E"; Remark O7; the proof of (ii) in Statement 3, the inequality T3 ≤ T1 of (iii′), and the remark for even m; the programs and counts. I searched for none of these in texts other than those listed in part 6.

## 8. Files

`rules_r.py`, `count_r.py` (with `patch_d.py`, which added the family plantedD), `agg_r.py`, `oddrows_r.py`, `psi3_r.py`, `live_r.py` (with `patch_live.py`), `which_r.py`, `edit_s3.py`, `edit_last.py`, `edit_last2.py`, `edit_last3.py`, `fix_fill.py`, `fix_fill2.py` (changed the draft and the fill program), `fill_r.py` (put this text together from `result.draft.md`; it reads the numbers of parts 0 and 4 from the outputs); outputs `count-big.out`, `count-planted-10-16.out`, `count-planted-17-20.out`, `count-plantedD-12-20.out`, `count-plantedD-21-23.out`, `count-random-9-15.out`, `count-random-9-17.out`, `count-summary.out`, `oddrows_r.out`, `psi3_r.out`, `live_r.out`, `which_r.out` (the `.err` files are empty); `heads.py`, `findw.py`, `showl.py` (reading aids). One run stopped: the first run of `agg_r.py` read its own output file and stopped at its assertion; the list of files was corrected and the run repeated."""

draft = open('result.draft.md', encoding='utf-8').read()
for mark, txt in (('@@PART0@@', PART0), ('@@UVALS@@', UVALS), ('@@PART4@@', PART4)):
    assert draft.count(mark) == 1, mark
    draft = draft.replace(mark, txt)
assert '@@' not in draft
open('result.md', 'w', encoding='utf-8').write(draft)
print("result.md written:", len(draft), "characters;", now)
