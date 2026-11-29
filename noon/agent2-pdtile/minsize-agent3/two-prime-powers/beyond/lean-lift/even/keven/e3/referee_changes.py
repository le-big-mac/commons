"""The changes after the referee's report: every replacement is made once (the old words must occur exactly once,
whitespace apart), the added paragraphs and the new sections 10 and 11 are written, and section 11 lists every
change with its place, its old and its new wording.  usage: referee_changes.py 'time string'"""
import re, sys
when = sys.argv[1]
a = open('result.md').read()
rep_text = open('../report-referee-e3.md').read()

# ---- the referee's words, taken from its report file
verdict = [l for l in rep_text.split('\n') if l.startswith('**No refutation.**')][0].replace('**No refutation.**', 'No refutation.')
i7 = rep_text.index('7. **Optional: Theorem H is not the best its tools prove.**')
item7 = rep_text[i7:rep_text.index('## 3. Recomputations')].rstrip()
i6 = rep_text.index('## 6. Comparison with')
sec6 = rep_text[i6:rep_text.index('Everything is in `/home/agent3/lean/lift-check/even/keven/referee-e3/`')].rstrip()
sec6_body = '\n'.join(sec6.split('\n')[1:]).strip()
quote = lambda s: '\n'.join('> ' + l if l.strip() else '>' for l in s.split('\n'))

changes = []          # (referee item, place, old, new)


def norm(s):
    return ' '.join(s.split())


def rep(item, place, old, new):
    global a
    p = re.compile(r'\s+'.join(re.escape(w) for w in old.split()))
    assert len(p.findall(a)) == 1, (len(p.findall(a)), old[:80])
    a = p.sub(lambda m: new, a)
    changes.append((item, place, norm(old), norm(new)))


def insert_before(item, place, anchor, text, label):
    global a
    assert a.count(anchor) == 1, (a.count(anchor), anchor[:60])
    a = a.replace(anchor, text + '\n\n' + anchor)
    changes.append((item, place, None, label))


# 1. title (item 2)
rep('item 2', 'title',
    "# K_even from below: the record's family for all depths and all primes, a recursion through the first layer,",
    "# K_even from below: a family like the record's, with fresh pairs for every prime, for all depths and all primes, a recursion through the first layer,")
# 2. In short (1) (item 2)
rep('item 2', '"In short", (1)',
    "(1) A recursion (Proposition R) gives K_same of every decoration whose first layer is the record's overlay (the two pairs of the first layer of 3 in one class modulo each q of a set 𝒫 of primes ≥ 5, one pair in every other nonzero class modulo q) over ANY decoration D_1 below it, exactly, in terms of D_1 reduced modulo random sets of the primes.",
    "(1) A recursion (Proposition R) gives K_same of every decoration with a first layer like the record's overlay but with fresh pairs (hypotheses in §0; the record itself is not of this form) over ANY decoration D_1 below it, exactly, in terms of D_1 reduced modulo random sets of the primes. The hypotheses, which a short form must not drop: for each q of a set 𝒫 of primes ≥ 5 the two pairs of the first layer of 3 sit at ONE residue modulo q^(m_q), not ≡ 0 modulo q; every other nonzero class modulo q holds one pair, and these pairs are ≡ 0 modulo 3^k and modulo the other prime powers; D_1 is ≡ 0 modulo 3 and modulo every q of 𝒫.")
# 3. status (point (3) of the request)
rep('request (3)', 'head, "Status"',
    "proofs by hand; no referee has read this; nothing in Lean;",
    "proofs by hand; as returned at 21:02 UTC no referee had read it (one has since: next paragraph); nothing in Lean;")
status_par = ("**After the referee.** On 28 November 2026 one fresh instance, briefed to assume that the text is wrong, refereed the text as returned "
              "(kept untouched as `result.as-returned.md`; its report is `../report-referee-e3.md`, its programs are in `../referee-e3/`). Its verdict, in its words: \"" + verdict + "\" "
              "What it did not read or did not check (its section 5, in its words, in short): \"Third text: I read Lemma 1, Proposition C and Proposition O with proofs, and the §6 table and formula. Of Theorem 1 I read the statement only.\" "
              "\"`combination.md`: I read Theorem K's statement and proof head.\" \"First text: only the line of Theorem 2 (0).\" \"Nothing was refereed again.\" "
              "\"Author's programs: not read (outputs only). The climbs of §7 (e) were not rerun or recomputed. The estimates of §7 (a), (b), (d) were checked for arithmetic only.\" "
              "\"The record on Z_127575: not evaluated by me\"; \"Theorem L and the β(m) sentence: arithmetic only.\" \"The conjecture's reasoning: not assessed.\" \"Search in print: none.\" "
              "Its six required changes are made (" + when + "); its lead (a variant 1.1338·10^(−13) above Theorem H's number, by its own hand argument) is recorded as ITS lead in §10 and is not claimed here; "
              "every changed place is listed with its old and its new wording in the last section, §11, \"Changes after the referee's report\". "
              "No statement, constant or proof step is changed beyond what it required; the one change in a definition is that the hybrid of §6 now states its modulus and asks its three conditions modulo the full prime powers; Theorem H's number is as it was. "
              "**The referee has not yet read these changes.**")
insert_before('request (3)', 'head, after "Status"', "## 0. What is claimed", status_par,
              'a new paragraph, "**After the referee.** …": the referee\'s verdict and what it did not read, in its words, and where the changes are')
# 4. credits (item 4)
rep('item 4', '§0, statement 1 (Lemma S)',
    "The third text states this for prime powers (its Lemma 1 (ii)) and remarks in its §8 that it should hold in general, \"not written out\"; here it is written out.",
    "The third text states this for prime powers (its Lemma 1 (ii)) and remarks in its §8, for p = 3 (9 | d) only, that the same should hold on a general modulus, \"not written out\"; here it is written out, for every prime p.")
rep('item 4', '§0, statement 2 (Lemma M)',
    "(−1)^(#{i : q_i ∤ b})·ε_b·ζ′^b = −v. *Given:* nothing.",
    "(−1)^(#{i : q_i ∤ b})·ε_b·ζ′^b = −v. *Given:* nothing. *Credit:* with one prime this is the slicing step in the third text's proof of Proposition O (\"Q(ζ) = −v iff Q_1(η) = Q_2(η) = Q_0(η) + v\", then \"a combination Σ_(x<q) a_x·η^x with integers a_x vanishes iff all a_x are equal\"), which that text credits to its brief's lead 2. Lemma M is that slicing as a lemma for several primes at once and any d′.")
rep('item 4', '§0, statement 5 (Corollary R2), "Given"',
    "and two numbers of Theorem K as the brief states them, whose proofs I did NOT read: K_same < 1.248953 for every decoration, and < 1.014671 when 3 has no live level (used for moduli prime to 3).",
    "and two numbers whose proofs I did NOT read: K_same < 1.248953 for every decoration, which is Theorem K as `combination.md` states it (\"If (O) and (T) below hold, then K_same(D) < 1.248953 for every decoration D on every odd modulus\": so Corollary R2 too stands under its \"If (O) and (T) hold\"); and K_same < 1.014671 when 3 has no live level, which is the first text's Theorem 2 (0) (\"1.014671 if 3 has no live level (in particular if 3 ∤ L)\"), used for moduli prime to 3.")
rep('item 4', '§3, proof of Corollary R2',
    "K_same(D_1 mod L_N) < 1.248953 and K_same(D_1 mod L°_N) < 1.014671 (the brief's numbers; a modulus prime to 3).",
    "K_same(D_1 mod L_N) < 1.248953 (Theorem K of `combination.md`, under its \"If (O) and (T) hold\") and K_same(D_1 mod L°_N) < 1.014671 (the first text's Theorem 2 (0), \"in particular if 3 ∤ L\": a modulus prime to 3).")
rep('item 4', '§0, statement 8 (Theorem H), "Given"',
    "*Given:* Proposition R, Lemma P, Proposition C of the third text. Along even m:",
    "*Given:* Proposition R, Lemma P, and Proposition C of the third text with the description of R(D) in its proof and its Lemma 1 (iii), as in Theorem F. Along even m:")
rep('item 4', '§9, "Used from the texts", Proposition O',
    "I read its proof; mine is another one, by Lemma M);",
    "I read its proof; the slicing step of that proof, which it credits to its brief's lead 2, is Lemma M with one prime: Lemma M is that slicing as a lemma for several primes at once and any d′);")
rep('item 4', '§9, "Used from the texts", what was not read',
    "From the brief, unread by me: the two numbers of Theorem K in Corollary R2; Theorem L for the sentence on β(m). Not used and not read: `root/one`, `kconst/one`, `kconst/two`, `combination.md`, the texts on K_odd.",
    "Unread by me beyond the statement lines quoted in statement 5 (looked up after the referee's report): Theorem K of `combination.md`, stated there under \"If (O) and (T) below hold\", and Theorem 2 (0) of the first text (`kconst/one/result.md`), for the two numbers in Corollary R2. From the brief, unread: Theorem L for the sentence on β(m). Not used and not read: `root/one`, `kconst/two`, the texts on K_odd, and the rest of `kconst/one` and of `combination.md`.")
rep('item 4', '§9, "Whose is what"',
    "The third text's: chains, Proposition C, the overlay at 3q (Proposition O), Lemma S for prime powers and the remark that it should hold in general, the record and its terms. Mine: Lemma S in general with its proof; Lemma M; the proof of Lemma P",
    "The third text's: chains, Proposition C, the overlay at 3q (Proposition O) and the slicing step of its proof (which it credits to its brief's lead 2), Lemma S for prime powers and the remark, for p = 3 (9 | d) only, that it should hold on a general modulus, the record and its terms. Mine: Lemma S for every prime on a general modulus, with its proof (role E1's text has the case p = 3 as its Lemma 1: see the referee's comparison below); Lemma M as a lemma for several primes at once and any d′ (with one prime it is the third text's slicing); the proof of Lemma P")
rep('item 4', '§9, "Least sure", 6',
    "6. Corollary R2 rests on two numbers of Theorem K that I took from the brief.",
    "6. Corollary R2 rests on Theorem K of `combination.md` (itself under \"If (O) and (T) hold\") and on the first text's Theorem 2 (0); I read neither beyond its statement.")
# 5. width (item 6)
rep('item 6', '§4, "The supremum of 𝔽"', "(width 2.5·10^(−11), nearly all of it", "(width 2.43·10^(−11), nearly all of it")
# 6. the hybrid (item 1)
rep('item 1', '§6, definition of the hybrid 𝔥(n; 𝒫)',
    "**The hybrid 𝔥(n; 𝒫).** Levels 1 to n as in a 𝔾-structure over 𝒫; below them (all ≡ 0 modulo 3^n and every q^n):",
    "**The hybrid 𝔥(n; 𝒫).** The modulus is L = 3^(n+k′)·∏_(q ∈ 𝒫∩{5,7,11}) q^(n+m′)·∏_(other q ∈ 𝒫) q^n. Levels 1 to n as in a 𝔾-structure over 𝒫, with its three conditions required modulo the full prime powers of L: for every j ≤ n and every q ∈ 𝒫 the two pairs P_(j,1), P_(j,2) are at ONE residue modulo the full power of q in L; every pair R^q_(j,c) is ≡ 0 modulo 3^(n+k′), the full power of 3 in L; and it is ≡ 0 modulo the full power in L of every other q′ ∈ 𝒫. (As first written the definition did not state the modulus, and \"as in a 𝔾-structure\" asked these three only modulo q^n, 3^n and q′^n; read so, the claimed value is false. The referee's counterexample, checked with my evaluator (`after_referee.out`, part (A)): on Z_75, with n = 1, 𝒫 = {5} and one chain layer of 5, the pairs at 1, 56, 27, 3, 54, 30, 60, 15, 45, where x_1 = 1 and x_2 = 56 agree modulo 5 but not modulo 25, have K_same = 4649/4096 (at 25: 1/4096); the same with 26 for 56 have K_same = 9299/8192 (at 25: 3/8192), which is what (R) and Theorem F give.) Below them (all ≡ 0 modulo 3^n and every q^n):")
# 7. the sign (item 5)
rep('item 5', '§7, first paragraph (the check of (c))',
    "1222877/1048576, which is the value with pairs minus 227/1048576 = 2/16^4 − (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)], as estimated.",
    "1222877/1048576, which is the value with pairs minus 227/1048576, that is plus 2/16^4 − (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)] = −227/1048576, as estimated.")
# 8. section 7 (b) (item 3)
rep('item 3', '§7 (b), first sentence',
    "With the first layer Λ these are impossible (cases (iii), (iv) of Proposition R: for two or more primes of 𝒫 the conditions force s = 0). Outside Λ, a value at 35",
    "With the first layer Λ, the first layer itself adds none (cases (iii), (iv)); below it, in cases (i), (ii), D_1 can carry them. (In cases (iii), (iv) of Proposition R the conditions for two or more primes of 𝒫 force s = 0, resp. S = 0. The referee's instance, Λ({7}) beside a chain layer of 5 on Z_105, has 1/262144 at 35 and 1/1048576 at 105 by its evaluator and by mine (`after_referee.out`, part (B): K_same = 1189509/1048576 = (9221/8192)(129/128)). On checking it I found that in it 5 is a prime of the modulus outside 𝒫 = {7}, so that decoration is not under Proposition R's hypotheses: it is Lemma P's sum of Λ({7}) and the chain of 5, and, counted over all signings, its value at 35 arises in case (iv) of the two pairs of 3 (the value at 7 plus the chain's value at 5) and its value at 105 in case (iii) (the value at 21 plus the chain's), not in cases (i), (ii). Under Proposition R's hypotheses an instance of the sentence is a member of 𝔽 with chains of 5 and of 7 below the first layer: by the proof of Theorem F it has the product of the two chains at 25·49 in cases (i), (ii); no such member is within reach of my evaluator.) Outside Λ, a value at 35")
# 9. tests: by the referee's report (request (4))
tests_par = ("**By the referee's report** (its §3 and §4; its evaluator is another program than mine: \"for each d | L it reduces Q modulo the cyclotomic polynomial Φ_d over ℤ and asks whether the remainder is a constant\"; I did not run or open its programs): what its tests add to the reach of mine. \"No failure anywhere.\"\n\n"
             "- *Proposition R, the four cases themselves, divisor by divisor* (mine tested the expectations (R), (R°) only): for every state and every d | L, existence and value against the cases, V as a set in (i), (ii), \"all distinct\" in (iii), (iv), and the law of N (marginals): 486 decorations, 799,844,814 pairs (state, divisor), 0 mismatches. By kind: 60 each for 𝒫 = ∅ (k ≤ 3); {5} (k ≤ 3, m ≤ 2); {5} (k ≤ 2, m = 3); {7} (k ≤ 2, m ≤ 2); {11}; {5,7} (k ≤ 2, m = 1); {5,7} with m_5 = 2; {5,7} with m_7 = 2; then 6 for {5,7} with k = 2 and m_5 = m_7 = 2. D_1 has an odd multiplicity in 279, is empty in 131, and is non-empty with even multiplicities in 76. Two planted errors (the sign of (q−3)s in (iii); the sign of S in (iv)) were both caught: 18,242 and 72,968 mismatches over 17 decorations each. Kinds that my tests did not have: 𝒫 = ∅, {11}, m = 3, and two primes with a second layer of 5 or of 7.\n"
             "- *Lemmas S, M, P* with groups of 1 to 3 elements (mine: 1 or 2), 3,000 decorations each: S: 6,005,267 triples (state, d, p), 21,781 with a value; M: 16,303,004 triples (state, d, set of primes), 307,530 with a value (12,152 pairs (d, set) with d′ = 1 and 17,237 with d′ > 1); P: 20,709,263 pairs (state, divisor), 5,387,733 with a value.\n"
             "- *Theorem G's step as a statement about residues* (mine had it only through members): 400 random 𝔾-structures (depth 1 to 4, 1 to 3 primes of 5, 7, 11, 13), 1,854 pairs (structure, N): G′ satisfies the definition and G″ = 3·(G′ mod ∏q^(n−1)) in all; (Sc) and (U): 1,500 decorations, 328,551 states; the same step for hybrids, read with full prime powers: 300 hybrids, 1,464 pairs.\n"
             "- *Members, all states of the pair sums.* 𝔽: my nine and (2; 5², 7) on Z_1575 with 16 pairs, 38241/32768, all equal to the formula. 𝔾: seven members with random admissible residues (random units, exchanged classes; mine have the residues of `fam.py` only): depth 1 over {5}, {7}, {11}, {5,7}; depth 2 over {5} and {7}; depth 3 over {5} (Z_3375, 307829/262144). Hybrids, three members with random admissible residues: n = 1 over {5,7} with one layer of each chain (Z_1575, 16 pairs): 38241/32768; n = 2 over {5} with one layer of each chain (Z_3375, 16 pairs): 1231315/1048576; n = 2 over {5} with two layers of the chain of 3 only (Z_2025, 14 pairs): 19271/16384. §7's two variants: 9539/8192 and 1222877/1048576.\n"
             "- *Depth 2 over {5,7}* (Z_11025, 20 pairs): \"a sample, not a whole evaluation\": 51 states of the eight R-pairs × 9 states of the two pairs of 3 × all 59,049 states of D_1; 731,794,257 pairs (state, divisor); the four cases hold in all.\n"
             "- *Which members rest on the recursion alone*, in its words: \"Every hybrid with n ≥ 3, and every hybrid with n ≥ 2 and two primes; in particular the n = 4 member with the primes to 23. Every 𝔾-structure of depth ≥ 2 over two primes, as a whole. The base with chains of 3, 5, 7, 11 together. For \"no coincidence\" I only enumerated subset sums: distinct for {3,5,7,11}, not for {3,5,11,13}\". So Theorem H's number itself rests on the recursion alone, for the referee as for me.\n"
             "- *Recomputations* (its §3): every constant of this text, \"written from the statements\" in exact fractions, equals the text's, except the two slips of §11 (the sign in §7 and the width in §4). It did not evaluate the record on Z_127575 (\"my evaluator's table is too large for that modulus\").")
insert_before('request (4)', '§8, at its end', "## 9. What is used, whose is what, what I am least sure of, what failed", tests_par,
              'a new paragraph with seven items, "**By the referee\'s report** …": what the referee\'s tests add to the reach of mine')
# 10. whose is what: the referee's comparison with role E1's text (request (5))
cmp_par = ("**The referee's comparison with role E1's text** (`../e1/result.md`: written by another instance at the same time and, by the coordinator's message, without seeing this text; I saw it only after the referee's report). "
           "The comparison is the referee's, of statements only (its §6), in its words:\n\n" + quote(sec6_body) + "\n\n"
           "For this paragraph I read that text's head and its statements (its §1); my print of its first sixty lines also showed the four-line proof of its Lemma 1. Nothing here is built on its proofs.")
insert_before('request (5)', '§9, after "Whose is what"', "**Least sure, in the order in which a referee should attack.**", cmp_par,
              'a new paragraph, "**The referee\'s comparison with role E1\'s text** …", quoting the referee\'s §6')
# 11. files and housekeeping after the report; sections 10 and 11
a = a.rstrip() + "\n\n"
house = ("**After the referee's report: files and housekeeping.** `after_referee.py` (`after_referee.out`: the referee's counterexample on Z_75, its instance on Z_105, and its lead by my recursion) and `referee_changes.py`, which made every change listed in §11 and wrote §10 and §11. "
         "`result.as-returned.md` is the coordinator's copy of the text as returned and is untouched. For the changes I read the referee's report, the statement lines of Theorem K in `kconst/combination.md` and of Theorem 2 (0) in `kconst/one/result.md` (found by a search for their words), and the first sixty lines of `../e1/result.md`; I did not open the referee's programs or their outputs. "
         "Programs through `~/bin/cap2g.sh`, one at a time; nothing written outside my folder; nothing left running.")
a += house + "\n\n"
changes.append(('housekeeping', '§9, at its end', None, 'a new paragraph, "**After the referee\'s report: files and housekeeping.**"'))
lead = ("## 10. The referee's lead (item 7 of its report): NOT claimed here\n\n"
        "This section records a lead of the referee, in its words. It is not a statement of this text; Theorem H and its number 1.1774991551864018… stand as they were.\n\n"
        + quote(item7) + "\n\n"
        "**What I found beside it** (`after_referee.py`, part (C); my own recursion, exact fractions, the primes 5 to 23). The recursion level by level, with 5 leaving the overlay after level 4: below level 4, for the primes 7 to 23 still open, eight more 𝔾-steps over a chain of 3 (base 7/6 and 1); at the switch, when 5 is still open, the factor 1 + κ_5 for the plain chain of 5 on both values (Lemma P and no coincidence); then four 𝔾-steps over all seven primes. "
        "It gives **1.177499155186515238…, against Theorem H's 1.177499155186401862…: 1.13376·10^(−13) more, the referee's number.** "
        "The no-coincidence argument, as I went through it once by hand: by the four cases of Proposition R and their form at the divisors prime to 3, for every signing the set V of the part without the chain of 5 is a translate of one of {0}, the chain of 3's {0, ±6}, a case-(iii) set {0, 3s, −(q−3)s, …} or a case-(iv) set {0, qS, …} with primes q ≥ 7; the differences inside such a set are ±6, ±2(q−3), ±2q, ±2(q−q′), and none is ±10 (q = 8, q = 5 and q − q′ = ±5 are impossible for odd primes ≥ 7); so adding the chain of 5's {0, ±10} doubles the count. I found no gap. "
        "Standing: the referee's computation and hand argument and my recomputation and one reading; no member of the variant has been computed by any evaluator; no referee has read the argument. It remains the referee's lead. As it says, the conjecture's \"tenth decimal 2\" is unaffected, and it confirms §6's and §7's remark that Theorem H is not the optimum of what lies below the first layer.\n\n")
a += lead
changes.append(('item 7', 'new §10', None, 'a new section, "## 10. The referee\'s lead (item 7 of its report): NOT claimed here": the referee\'s item 7 in its words, and what I found beside it'))
sec11 = ["## 11. Changes after the referee's report (made " + when + ")", "",
         "The text as returned at 21:02 UTC is `result.as-returned.md` (the coordinator's copy, untouched). Every change below was made by `referee_changes.py`; \"item\" is the item of the referee's §2, \"request\" the point of the coordinator's message that passed the report on. No statement, constant or proof step is changed except as listed; the only change that touches what a statement means is the definition of the hybrid (change HYBRIDNO), which the referee required. The referee has not yet read these changes.", ""]
for i, (item, place, old, new) in enumerate(changes, 1):
    if old is None:
        sec11.append(f"{i}. **{place}** ({item}). Old: nothing. Added: {new}.")
    else:
        sec11.append(f"{i}. **{place}** ({item}). Old: \"{old}\" New: \"{new}\"")
hyb = [i for i, c in enumerate(changes, 1) if c[1].startswith('§6, definition')][0]
a += ('\n'.join(sec11) + '\n').replace('change HYBRIDNO', 'change ' + str(hyb))
open('result.md', 'w').write(a)
print(len(changes), 'changes;', len(a), 'characters')
for i, (item, place, old, new) in enumerate(changes, 1):
    print(i, item, '|', place)
