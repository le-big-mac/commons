# edit_after_referee.py: makes result.md from the text as returned (result.as-returned.md, the coordinator's copy,
# which is only read) and writes the last section from the same strings.
import re, subprocess, hashlib
src = open('result.as-returned.md').read()
assert hashlib.sha256(src.encode()).hexdigest().startswith('cbf6fbf88ffbfaa0')
rep = open('../report-referee-t.md').read()
def between(a, b=None):
    i = rep.index(a); j = rep.index(b, i) if b else len(rep)
    return rep[i:j].rstrip('\n')
def quote(t): return '\n'.join(('> ' + l) if l.strip() else '>' for l in t.split('\n'))
def rd(f): return open(f).read().rstrip('\n')

MAP = {'Propositions 9 and 10': 'Propositions 10 and 11', 'Propositions 9, 10': 'Propositions 10, 11',
       'Proposition 10': 'Proposition 11', 'Proposition 9': 'Proposition 10', 'Theorem 7': 'Theorem 9'}
def renum(t):
    return re.sub('Propositions 9 and 10|Propositions 9, 10|Proposition 10|Proposition 9|Theorem 7', lambda m: MAP[m.group(0)], t)

pre = []   # (number, place, from, old, new): applied to the text as returned; new wordings are written in the OLD numbering
def P(num, place, frm, old, new): pre.append((num, place, frm, old, new))

# ---- 1. credit
P('1a', '§5 "Whose is what", the bullet "The texts\'", its end', 'required change 1 (the sentence in bold is the referee\'s wording)',
  "(Road C; my NC_∞ agrees with its enclosure [0.66088729513545659026, 0.66088729513545659141]).",
  "(Road C; my NC_∞ agrees with its enclosure [0.66088729513545659026, 0.66088729513545659141]). **Theorem 5 and Corollary 6 prove the remark at the end of Road A's §6 (unproved there), which I had not read; the argument is the same in its first step.** What I had and had not read when I proved them: I had read Road A's §1 and §2 and the common brief, which names \"the unproved remark at the end of its §6 on how coincidences might be forced\" and gives its own structure statement (i); I had not opened Road A's §6, and read the remark only after the referee's report. It says (marked there \"NOT proved and NOT tested\"), for two primes p, q with the single structure and a value at a divisor e where both sit at their first live level: the p − 1 singles of p have equal signs and are congruent modulo the part of e prime to p, and if their common residue modulo q^(j_q+1) were not 0 they would be p − 1 ≥ 4 elements in a class that holds one. That is the first step of 2.5. So the idea of that step is Road A's; what Theorem 5 and Corollary 6 add is the proof, the converse, the value v_1 + Σ e_p·p, and D*.")
P('1b', '§5, the bullet "Mine, as far as I can see"', 'required change 1',
  "Corollaries 3, 4; Theorem 5; Corollary 6; Proposition 7; Lemma 8; Theorem 7; Propositions 9 and 10; the programs and tests.",
  "Corollaries 3, 4; the proofs of Theorem 5 and Corollary 6 (their first step is Road A's unproved remark: the credit is in the bullet above); Proposition 7; Lemma 8; Theorem 7; Propositions 9 and 10; the programs and tests.")
P('1c', '§4, the bullet "Road A"', 'required change 1',
  "I did not recompute its numbers.",
  "I did not recompute its numbers. Its §6 I had not read when I wrote this text; after the referee's report I read the last remark of its §6 (credited in §5).")
# ---- 2. Proposition 10
P('2a', '§1, item (10), the "Given" clause', 'required change 2',
  "Given Road A's Theorems A and B: let L be an odd modulus whose primes are among 3, 5, 11, 13",
  "Given Road A's Theorems A and B, Road C's C1 (the family's value by its formula) and Proposition S's accounting: let L be an odd modulus whose primes are among 3, 5, 11, 13")
P('2b', '§1, item (10), the parenthesis on Road C\'s C5', 'required change 2 (the quoted words are Road C\'s Statement C5 as it now stands, read by me after the report)',
  "they are below 0.619553 by Road C's Statement C5, which by that text is refereed by nobody; on a multiple",
  "they are below 0.619553 by Road C's Statement C5, of which that text, as it now stands, says: \"refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made\"; on a multiple")
# ---- 3. largest shares
P('3a', '§1, item (2), the parenthesis at its end', 'required change 3 (decorations of the referee, recounted by me by a plain listing of all signings: `recount.out`)',
  "The largest share of the \"wrong\" parity met in my runs for primes from 5 on is (3/32)·∏f_p on Z_35, (1/16)·∏f_p on Z_385, Z_455 and Z_5005, and (257/4096)·∏f_p by the tree formula; for three primes or more I do not know the best constant, and the accounting does not need it.)",
  "The share (1/8)·∏f_p of the \"wrong\" parity is attained for primes from 5 on: on Z_35 by [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20] (4 of the 8192 signings), on Z_55 by [11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10], and on Z_385, with three primes, by [231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175] (23 elements; 8 of the 8388608 signings). These are the referee's decorations; I recounted each by a plain listing of all signings (`recount.out`); by the referee's report all three are of case (i), two parallel lines joined by a crossing line. My own random runs met less (3/32 on Z_35, 1/16 on Z_385, Z_455 and Z_5005, 257/4096 by the tree formula) and understated what is attained; my own `tl.out` already had the share 1/8 on Z_35, in Road B's equality case. So the best constant is at least 1/8 for three primes from 5 on (for two primes it is 1/8, Road B); I do not know it for three primes or more, and the accounting does not need it.)")
P('3b', '§1, "Not proved", its last sentence', 'required change 3 (the same; `recount.out`)',
  "Also not done: the best constant in Theorem 2; Theorem 2 with the prime 3 (in my runs on Z_105 and Z_1155 the bound 1/2 held, largest share 17/64; the proof uses p ≥ 5).",
  "Also not done: the best constant in Theorem 2 (at least 1/8 for three primes from 5 on, see (2)); Theorem 2 with the prime 3 (the proof uses p ≥ 5). With the prime 3 my random runs on Z_105 and Z_1155 met 17/64 and 3/16 at most, but the share 1/2 IS attained: on Z_15 by [4, 6, 8, 12, 13, 14] and by the base text's [1, 2, 3, 7, 9, 11], on Z_21 by [7, 14, 1, 8, 9, 3, 18, 12, 6], on Z_105 by [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90] (8 of the 8192 signings have a new value, all of the wrong parity); the decorations are the referee's (the second on Z_15 is the base text's), each recounted by me by a plain listing of all signings (`recount.out`). So a Theorem 2 with the prime 3 cannot have a constant below 1/2; by the referee's report nothing above 1/2 was found.")
P('3c', '§6, item 2, its last sentence', 'required change 3',
  "The largest \"wrong\" share met for primes from 5 on is 3/32 of ∏f_p (on Z_35; 17/64 on Z_105 and 3/16 on Z_1155, with the prime 3), so the bound 1/2 is never approached and a mistake of a factor up to 5 in the proof would not show in the tests.",
  "The largest \"wrong\" share for primes from 5 on is 1/8 of ∏f_p, attained on Z_35, Z_55 and Z_385 by the referee's decorations (recounted, `recount.out`), which are of case (i), not trees; my own runs met 3/32 at most. In case (iii), the one that the recursion proves, the largest met is 257/4096 (mine by the tree formula; the referee's by counts, by its report). So for primes from 5 on the bound 1/2 is never approached, and a mistake of a factor up to 4 in the proof would not show in the tests. (With the prime 3, outside the theorem, the share 1/2 is attained.)")
P('3d', '§7, the third bullet', 'required change 3',
  "- The best constant of Theorem 2 for three primes or more from 5 on (at most 1/16 in the counts of signings on Z_385, Z_455, Z_5005; for two primes Road B has 1/8, attained): not attempted.",
  "- The best constant of Theorem 2 for three primes or more from 5 on: not attempted. It is at least 1/8 (attained on Z_385 by the referee's decoration, recounted in `recount.out`; my own counts of signings on Z_385, Z_455, Z_5005 met 1/16 at most); for two primes Road B has 1/8, attained.")
# ---- 4. output lines
P('4a', '§3, "The numbers", the heading sentence', 'required change 4',
  "**The numbers** (`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions; the tails are in the programs).",
  "**The numbers** (`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions; the tails are in the programs). After the referee's report `tau.py` and `delta.py` print every bound rounded against the claim (upper bounds up, lower bounds down, through `rnd.py`) and nothing through floats, and were run again; their lines below are the new ones. The lines as returned, of which four had a \"<\" or an upper end that was rounded to nearest, and whose K_P were printed through floats (wrong in the last digits from P = 19 on), are kept in `tau.as-returned.out` and `delta.as-returned.out`. The proofs use only 0.01734, 0.0203 and 3.4156·10^(−8), which hold.")
P('4b', '§3, the quoted output of `tau.py`', 'required change 4 (the program prints rounded against the claim; rerun)',
  rd('tau.as-returned.out'), rd('tau.out'))
P('4c', '§3, the quoted output of `delta.py`', 'required change 4 (no floats; ends rounded outward; rerun)',
  rd('delta.as-returned.out'), rd('delta.out'))
# ---- 5. test descriptions
P('5a', '§3, the description of `t_struct.py`', 'required change 5',
  "**Theorem 5** (`t_struct.py`: decorations with exactly one element in each nonzero class modulo each prime of g, the family's places or with elements shared between primes, with 0 to 2 elements 0; with all signings listed (at most 16 elements) every new value is compared with v_1 + Σ e_p·p and the flat signs).",
  "**Theorem 5** (`t_struct.py`: RANDOM DRAWS, with repetition, of decorations with exactly one element in each nonzero class modulo each prime of g, the family's places or with elements shared between primes, with 0 to 2 elements 0. The numbers in the output lines are numbers of draws, not of different decorations: by the referee's report the 78111 draws on Z_15 are draws from 21 different decorations (63 with the zeros). With all signings listed (at most 16 elements) every new value is compared with v_1 + Σ e_p·p and the flat signs. On Z_385 the family has 20 elements, so no listed decoration there has a new value (\"0 new values checked\"): on Z_385 the identity v_g = v_1 + Σ e_p·p was NOT tested by me, only the shares P(new) by the two-halves count).")
P('5b', '§3, the description of `t_class.py`', 'required change 5 (the two sentences in quotation marks are the referee\'s)',
  "Exhaustive on Z_15 over all subsets of 5 to 8 points (the equality sets have 6 or 7); on Z_105, Z_385, Z_1155: trees,",
  "On Z_15 it covers all subsets of 5 to 8 points only, not all sizes; that the equality sets have 6 or 7 points is not established by this run (it is true by the referee's run over all sizes, by its report), and the third line of `t_class_exh15.out` (\"expected number …\") is a fixed print of the program, not a check. \"The recogniser finds the lines from a relation; it is sound when it says \"tree\". The \"if\" direction is never asserted by the program, only shown by the counts by kind.\" On Z_105, Z_385, Z_1155 the sets are RANDOM draws of the kinds: trees,")
P('5c', '§3, the description of `t_par.py`, its end', 'required change 5',
  "Z_105 and Z_1155 contain the prime 3 and are outside Theorem 2; they are run to see, and the bound held there too.)",
  "Z_105 and Z_1155 contain the prime 3 and are outside Theorem 2; they are run to see, and the bound held there too in these runs (it is attained there, `recount.out`). All decorations are RANDOM draws of the kinds named. The program SKIPS every draw with more than 40 elements and every draw with more than 200000 candidates (pairs of half-signings that agree in the test functional): the line \"skipped (too many candidates)\" counts the latter. These are the decorations with the most signings carrying a value at g (many repeated elements, many places whose sums can vanish together), so that kind is not tested here. And `t_par.py` and `t_dp.py` test only the two final bounds, P(new) ≤ ∏f_p and P(new, v ≢ r + n) ≤ (1/2)·∏f_p (`t_par.py` also the tree formula against the counts); they never test claim (i) as such, nor claim (iii) as such (P(new) ≤ ∏f_p/2 when an even number, not 0, of the u_p are even).)")
P('5d', '§3, "Not tested", its beginning', 'required changes 5 and 6 ("Not tested" can now cite the referee\'s tests)',
  "**Not tested.** Theorem 1 beyond four primes and beyond the kinds of sets listed (exhaustive only on Z_15).",
  "**Not tested (by me; what the referee's tests add is in the next paragraph).** Theorem 1 beyond four primes and beyond the kinds of sets listed (on Z_15 every subset of 5 to 8 points; elsewhere random draws).")
P('5e', '§6, item 1', 'required change 5',
  "The tests are exhaustive only on Z_15; on Z_105, Z_385, Z_1155 they are over structured sets",
  "My tests cover every subset of 5 to 8 points on Z_15; on Z_105, Z_385, Z_1155 they are over random draws of structured sets")
# ---- 6. wording
P('6a', '§1, item (6), (b)', 'required change 6 (the referee\'s wording)',
  "B_(e_T) = ∏f_p for #T even and 0 for #T odd;",
  "B_(e_T) = ∏f_p for #T even if moreover b_1, b_2 ∉ Σ_p for every p ∈ T, and 0 otherwise;")
P('6b', '§1, item (6), (d)', 'required change 6 (the referee\'s wording)',
  "P(the values at e_T and at e_T′ are both new and equal)",
  "P(the values of D° at e_T and at e_T′ are both new and equal)")
P('6c', '2.3, (s5), its end', 'required change 6',
  "together at most 1/4 + 15/64; for odd n both are 0.",
  "together at most 1/4 + 15/64; for odd n, P_n(0) = 0 and P_n(b) ≤ 1/2 (it is 0 when b is even, and (s5) is used below only with b = ±2c, which is even).")
P('6d', '2.3, "The root", case (a)', 'required change 6',
  "ℓ has another point z_2 ≠ 0 (p_0 ≥ 5); sum the factor of z_2 over c",
  "ℓ has another point z_2 ≠ 0 (three points on ℓ are enough for this; p ≥ 5 is not needed in case (a)); sum the factor of z_2 over c")
P('6e', '2.3, "The root", after case (b)', 'required change 6 (the referee\'s reading of where p ≥ 5 enters)',
  "In both cases P(E) ≤ (1/2)·∏f_p.",
  "In both cases P(E) ≤ (1/2)·∏f_p. (By the referee's reading, with which I agree, p ≥ 5 enters the proof in case (b) only: four clean points for (3/4)³ ≤ 1/2; case (a), (G2) and (H) need fewer points than the p − 1 ≥ 4 that they cite.)")
P('6f', '2.4, proof of Corollary 4', 'required change 6',
  "so NC(𝒫) ≤ NC_∞ − f_p for p ∉ 𝒫.",
  "so NC(𝒫) < NC_∞ − f_p for p ∉ 𝒫 (strictly, because 𝒫 is finite).")
# renumbering of the items (old numbers kept in brackets once)
P('6g', '§1, the list of statements: Lemma 8 gets its own item', 'required change 6 (numbering)',
  ">  K_other(D) ≤ K_(S ∪ {3}) + NC(𝒫) − NC(S) − (1/4)·Σ over the p ∈ 𝒫 ∖ S without the single structure of f_p.\n> **Lemma 8.** For every prime P ≥ 3:",
  ">  K_other(D) ≤ K_(S ∪ {3}) + NC(𝒫) − NC(S) − (1/4)·Σ over the p ∈ 𝒫 ∖ S without the single structure of f_p.\n>\n> **(8) Lemma 8 [in the text as returned: inside item (7)].** For every prime P ≥ 3:")
P('6h', '§1, the item of Theorem 7', 'required change 6 (numbering)',
  "> **(8) Theorem 7 (what is left of \"K_odd = c*\").**",
  "> **(9) Theorem 7 [in the text as returned: item (8), \"Theorem 7\"] (what is left of \"K_odd = c*\").**")
P('6i', '§1, the item of Proposition 9', 'required change 6 (numbering)',
  "> **(9) Proposition 9 (exactly one shared pair).**",
  "> **(10) Proposition 9 [in the text as returned: item (9), \"Proposition 9\"] (exactly one shared pair).**")
P('6j', '§1, the item of Proposition 10', 'required change 6 (numbering)',
  "> **(10) Proposition 10 (the smallest place with a coincidence: the primes 3, 5, 11, 13).**",
  "> **(11) Proposition 10 [in the text as returned: item (10), \"Proposition 10\"] (the smallest place with a coincidence: the primes 3, 5, 11, 13).**")
P('6k', 'head, "Status"', 'required change 6 (numbering)', "to items (5) to (10), which bear directly", "to items (5) to (11), which bear directly")
P('6l', '§1, item (9) as returned (Proposition 9), "So, with (8)"', 'required change 6 (numbering)', "So, with (8): **a decoration that beats c*", "So, with (9): **a decoration that beats c*")
P('6m', '§1, "Not proved"', 'required change 6 (numbering)', "What is missing is exactly the case of (8): a bound", "What is missing is exactly the case of (9): a bound")

t = src
for num, place, frm, old, new in pre:
    assert t.count(old) == 1, (num, t.count(old))
    t = t.replace(old, new)
n_names = len(re.findall('Propositions 9 and 10|Propositions 9, 10|Proposition 10|Proposition 9|Theorem 7', src))
t = renum(t)
# the bracketed old names must keep the old numbers
for a, b in [('"Theorem 9"] (what is left', '"Theorem 7"] (what is left'), ('"Proposition 10"] (exactly one', '"Proposition 9"] (exactly one'), ('"Proposition 11"] (the smallest', '"Proposition 10"] (the smallest')]:
    assert t.count(a) == 1; t = t.replace(a, b)

# ---- after the renumbering: new material (the referee's words keep the numbers of the text as returned)
post = []
verdict = between('I found no gap, no wrong step and no counterexample in any numbered statement.', '\n\nMuch of the computing')
sec5 = between('- **Not re-refereed:**', '\n\n## 6. Comparison')
old_status = "**Refereed by nobody; not in Lean; read by no person; nothing searched in print (no network).** The proofs stand on the texts named in §4."
new_status = ("**Refereed by one fresh instance on 28 November 2026** (which used three parallel copies of itself for the computing), briefed to assume that the text is wrong; its report is `../report-referee-t.md`, its programs are in `../referee-t/`. Its verdict, in its words: \"" + verdict + "\" What it did not read or check (its section 5, in its words; its numbers are those of the text as returned: its \"Theorem 7\", \"Proposition 9\", \"Proposition 10\" are Theorem 9, Proposition 10, Proposition 11 here):\n\n" + quote(sec5) +
  "\n\nIts six required changes are made. They are listed, with everything else that was changed, in the new last section, §10 \"Changes after the referee's report\" (each with its place, the old wording and the new wording); §9 holds remarks of the referee that are not claimed here. **The referee has not yet read the changes.** No statement, constant or proof step was changed beyond what it required (the statements changed in wording are (6)(b), (6)(d) and the \"Given\" clause and parenthesis of (11); three statements and their references were renumbered). The text as returned is kept, untouched, as `result.as-returned.md` (the coordinator's copy). Not in Lean; read by no person; nothing searched in print (no network). The proofs stand on the texts named in §4.")
post.append(('S1', 'head, "Status"', 'the coordinator\'s instruction (3): who refereed what; the verdict and the list are copied from the report by this program', old_status, new_status))

th1 = between('**Theorem 1 and Lemma R.** Ranks are exact', '\n\n**Theorem 2.** Counts are by summing')
th2 = between('**Theorem 2.** Counts are by summing', '\n\n**Theorem 5.** Every decoration')
th5 = between('**Theorem 5.** Every decoration', '\n\n**Corollary 6 (a), (b), (c)')
c6 = between('**Corollary 6 (a), (b), (c), Propositions 7 and 9', '\n\n## 5. What I did not')
old_nt = "The digits of c* are Road C's.\n"
add_ref = (old_nt + "\n**What the referee's tests add to the reach of mine (by its report, `../report-referee-t.md`, section 4; its programs and outputs are in `../referee-t/`; I have not rerun them).** In short: Theorem 1 over every subset of Z_15 and of Z_21 by brute force, and over every subset of Z_35, Z_105, Z_385, Z_1155 by a reduction (the chain of Lemma R's proof); Theorem 2's root case (b), which I tested through the tree formula only, by counts on five and on six primes; Theorem 5 on every decoration of its kind on Z_15, Z_21, Z_35, Z_105; Corollary 6 (a), (b), (c), Proposition 7, Proposition 10 (its \"Proposition 9\") and Corollary 4 on 8,260 random decorations of shape (S11), not necessarily different, with at most 16 elements, on eight moduli that are not squarefree. Its limits are in its section 5, quoted at the head. In its words (its numbers of statements are those of the text as returned):\n\n" + quote(th1) + "\n>\n" + quote(th2) + "\n>\n" + quote(th5) + "\n>\n" + quote(c6) + "\n")
post.append(('S2', '§3, after "Not tested"', 'the coordinator\'s instruction (4); the quoted lines are copied from the report by this program', old_nt, add_ref))

sec6 = between('**Structure at primes with single elements: the three agree.**')
old_w = "a search should be made before it is called new.**\n"
new_w = (old_w + "- **What the comparison with the two other texts of this round shows (the referee's comparison of statements; its section 6).** Two other instances wrote on the same question at the same time, without seeing this text: role S (`../s/result.md`) and role U (`../u/result.md`). I did not see theirs while I wrote, and I have not opened them since; nothing here builds on them. By the referee's comparison (of statements only: \"I did not read their proofs\"), the structure statement at the primes with single elements (my Theorem 5 and Corollary 6) is stated by all three texts, so it is not mine alone (by the coordinator's word the three texts were written at the same time, none seeing another; all three instances had the same common brief, which gives the structure statement (i) and points to Road A's remark); the form with one shared pair (my Proposition 10) is the same number in all three; the parity (my Theorem 2) is in this text only; and the bounds for K_odd of the two other texts are stronger than mine. In the referee's words (its numbers of my statements are those of the text as returned: its \"Theorem 7\", \"Proposition 9\" are Theorem 9, Proposition 10 here):\n\n" + quote(sec6) + "\n")
post.append(('S3', '§5 "Whose is what", a new last bullet', 'the coordinator\'s instruction (5); the quoted lines are copied from the report by this program', old_w, new_w))

old_rc = "**The elementary inequalities of 2.3** (`t_ineq.py`).\n"
new_rc = ("**The referee's record decorations, recounted after its report** (`recount.py`: a plain listing of ALL signings, in blocks, with the tables of `tl.py`; no matching of halves. The first, the third and the fourth show the share 1/2 with the prime 3, outside Theorem 2; the second is the base text's equality case of Lemma Y; the last three show the share 1/8 for primes from 5 on, far below the bound 1/2 of Theorem 2).\n\n```\n$ recount.out\n" + rd('recount.out') + "\n```\n\n" + old_rc)
post.append(('S2b', '§3, a new block before "The elementary inequalities"', 'required change 3 (each decoration recounted by all signings before it is cited)', old_rc, new_rc))

old_f = "`part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_e.py`, `mk_result.py` (they make this text and put the output lines into it); `result.md`. Nothing is left running."
new_f = "`part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_e.py`, `mk_result.py` (they made the text as returned and put the output lines into it); after the referee's report: `recount.py`, `recount.out` (the referee's record decorations by a plain listing of all signings), `rnd.py` (rounding with a direction), `tau.py`, `delta.py` and their outputs as they are now, with the versions as returned kept as `tau.as-returned.py`, `tau.as-returned.out`, `delta.as-returned.py`, `delta.as-returned.out`; `edit_after_referee.py`, which makes `result.md` from `result.as-returned.md` (the text as returned, the coordinator's copy, which I did not write to) and writes §10 from the same strings; `result.md`. Nothing is left running."
post.append(('S4', '§8, "Files"', 'the new files', old_f, new_f))

for num, place, frm, old, new in post:
    assert t.count(old) == 1, (num, t.count(old))
    t = t.replace(old, new)

now = subprocess.run(['date', '-u', '+%H:%M'], capture_output=True, text=True).stdout.strip()
old_time = "this text was assembled at 18:11."
assert t.count(old_time) == 1
t = t.replace(old_time, "the text as returned was assembled at 18:11. The referee's report was opened at 18:50, and the changes after it were made between 18:50 and %s." % now)

# ---- §9 remarks of the referee
offered = between('*Offered, from my reading only.*', '\n\n4. **Output lines')
more5 = between('Its proof shows more: v_g', ' |\n| (6) Corollary 6')
d35 = between('- The pairs with the prime 3 are included in the Δ_pq runs.', '\n- The author')
t = t.rstrip('\n') + "\n\n## 9. Remarks of the referee (theirs; NOT claimed here; refereed by nobody)\n\nNothing in this section is claimed by this text. Each remark is copied from the referee's report by the program; what follows \"My note\" is mine. The referee's numbers are those of the text as returned.\n\n**On Theorem 2 with the prime 3** (its section 2, item 3):\n\n" + quote(offered.strip()) + "\n\nMy note: this is the referee's reading of my proof, not a statement of this text; I have not checked it and do not claim it. What is established about the prime 3 is only that the share 1/2 is attained (`recount.out`), so that no constant below 1/2 is possible there.\n\n**On Theorem 5** (its section 1, the table):\n\n" + quote(more5.strip()) + "\n\nMy note: 2.5 starts from a new value, but for x ≠ 0 the slices are single roots of unity, so every common value is nonzero as soon as a value exists at all; I see no mistake in the remark, but I have not written the stronger form out and it is not claimed here.\n\n**On Δ_pq** (its section 3):\n\n" + quote(d35.strip()) + "\n\nMy note: this agrees with what the text asks for in §7 (Δ_pq(Q) ≥ 0, not > 0, in general).\n"

# ---- §10 changes
L = ["\n## 10. Changes after the referee's report\n",
     "One fresh instance refereed the text as it was returned (`result.as-returned.md`); its report is `../report-referee-t.md`. Below is every change made after it: the place, where it comes from, the old wording and the new wording. **The referee has not read these changes.** No statement, constant or proof step was changed beyond what the report required; the changes of wording inside statements are 6a, 6b (Corollary 6 (b), (d): the referee's wording) and 2a, 2b (the \"Given\" clause and the parenthesis of the proposition on the primes 3, 5, 11, 13). **Required changes that I did not make:** none. Its offered remark on Theorem 2 with the prime 3 is recorded in §9 as its remark and not taken into any statement.\n",
     "**Renumbering (required change 6).** In the text as returned there were a \"Proposition 7\" and a \"Theorem 7\", item (8) was \"Theorem 7\" and \"Lemma 8\" sat inside item (7). Now the number of the item is the number of the statement: (8) Lemma 8 (its own item); (9) Theorem 9 [as returned: item (8), \"Theorem 7\"]; (10) Proposition 10 [as returned: item (9), \"Proposition 9\"]; (11) Proposition 11 [as returned: item (10), \"Proposition 10\"]. Items (1) to (7) keep their numbers. The names were replaced everywhere in the text as returned (%d occurrences of \"Theorem 7\", \"Proposition 9\", \"Proposition 10\", \"Propositions 9 and 10\", \"Propositions 9, 10\", by one pass of this program) and the three references \"(5) to (10)\", \"with (8)\", \"the case of (8)\" became \"(5) to (11)\", \"with (9)\", \"the case of (9)\" (changes 6k, 6l, 6m); the old numbers stand once in brackets at the four items (changes 6g to 6j). In the wordings below the OLD wording has the numbers as returned and the NEW wording the new numbers. Words quoted from the referee's report (head, §3, §5, §9) keep the referee's numbers, which are those of the text as returned.\n" % n_names]
def fence(x): return "````\n" + x + "\n````"
for num, place, frm, old, new in pre:
    L.append("**%s. %s.** From: %s.\nOld:\n%s\nNew:\n%s\n" % (num, place, frm, fence(old), fence(renum(new) if not num.startswith('6') or num in ('6a','6b','6c','6d','6e','6f') else new.replace('**(9) Theorem 7 [', '**(9) Theorem 9 [').replace('**(10) Proposition 9 [', '**(10) Proposition 10 [').replace('**(11) Proposition 10 [', '**(11) Proposition 11 ['))))
for num, place, frm, old, new in post:
    if num == 'S2b':
        L.append("**%s. %s.** From: %s.\nNew: the block with the seven lines of `recount.out` that stands at that place above; nothing was removed.\n" % (num, place, frm))
    elif num in ('S1', 'S2', 'S3'):
        if num == 'S1':
            L.append("**%s. %s.** From: %s.\nOld:\n%s\nNew:\n%s\n" % (num, place, frm, fence(old), fence(new)))
        else:
            mine = new.split('\n\n> ')[0]
            nq = sum(1 for l in new.split('\n') if l.startswith('>'))
            L.append("**%s. %s.** From: %s.\nOld:\n%s\nNew (my sentences; they are followed at that place by %d lines quoted from the report, which are not repeated here):\n%s\n" % (num, place, frm, fence(old.rstrip('\n')), nq, fence(mine)))
    else:
        L.append("**%s. %s.** From: %s.\nOld:\n%s\nNew:\n%s\n" % (num, place, frm, fence(old), fence(new)))
L.append("**S5. §8, the line of times.** From: the clock (`date`).\nOld:\n%s\nNew:\n%s\n" % (fence(old_time), fence("the text as returned was assembled at 18:11. The referee's report was opened at 18:50, and the changes after it were made between 18:50 and %s." % now)))
L.append("**S6. New §9** (remarks of the referee, in its words, marked as its own and not claimed, each with a note of mine) **and new §10** (this section).\n")
t = t + '\n'.join(L)

rc = open('recount.out').read()
for lst in ["[21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20]", "[11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10]", "[231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175]", "[4, 6, 8, 12, 13, 14]", "[1, 2, 3, 7, 9, 11]", "[7, 14, 1, 8, 9, 3, 18, 12, 6]", "[70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90]"]:
    assert lst in rc and lst in t, lst
assert rc.count('= 1/8 prod f, P(new, v ≢ r + n) = 1/8 prod f') == 3 and rc.count('= 1/2 prod f, P(new, v ≢ r + n) = 1/2 prod f') == 4
assert 'of 8388608 signings, 8 have' in rc and 'Z_35 [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20], r = 13: of 8192 signings, 4 have' in rc and 'Z_105 [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90], r = 13: of 8192 signings, 8 have v_g new at g, 8 of them' in rc
open('result.md', 'w').write(t)
print(len(t), now, 'names renumbered:', n_names)
