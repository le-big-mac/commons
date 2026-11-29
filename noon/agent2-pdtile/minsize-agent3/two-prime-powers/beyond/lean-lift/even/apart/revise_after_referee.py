# The changes to apart.md after the referee's first report (report-referee.md); every Old must occur exactly once.
import io
t = io.open('apart.md', encoding='utf-8').read()
R = []
def rep(old, new): R.append((old, new))

# change 3 (and the referee's remark under change 2): the first bullet of part 0
rep("the largest shares of bad signings in the records came from one pattern: for every odd prime p ≤ m the multiset has p − 1 *singles* (one element in each nonzero class modulo p, everything else in the class of 0), and the primes share their singles as far as they can. Its share is U(m)",
    "the largest shares of bad signings in the records came from one pattern: for every odd prime p ≤ m the multiset has p − 1 *singles* (one element in each nonzero class modulo p) and everything else in one class. In the examples for eleven and thirteen elements in section 17's third text and on the picture page the primes share their singles as far as they can; the first text's example for seven elements keeps the singles of 3 and of 5 apart, with the same share. The share is U(m)")
rep("For m = 3, 5 and 7 this is the proved largest share (the table of section 17 of the note).",
    "For m = 3, 5 and 7 this is the proved largest share (the table of section 17 of the note). For odd m up to 15, U(m) stands in section 17's second text as the column Σ_p U_p of its table: its bound for the share of the signings that are bad at a power of a prime (I read the table and the lines of the proof beside it, not the proofs behind them).")
# the second bullet: what the multiset has, by divisor
rep("against 1254 = 627/4096 for the shared pattern. So β(13) ≥ 315/2048.",
    "against 1254 = 627/4096 for the shared pattern. It has those 1254 at the primes (924 at 3, 252 at 5, 70 at 7, 6 at 11, 2 at 13) and 6 more at 105. So β(13) ≥ 315/2048.")
# change 4: section 26
rep("Section 26 says that in the long run sharing never helps. For a fixed number of elements it does help, because shared singles cost fewer elements;",
    "Section 25 proves, and section 26 has in Lean, that on a given set of primes no system of singles has a larger expected number of values than the family in which no single is shared (the note's \"sharing never helps\"); that number gives the level in the long run, where the number of elements does not count. For a fixed number of elements sharing does help, because shared singles cost fewer elements;")
# change 11: what the kind leaves out
rep("B is a decoration with the single structure, at level 0, at every prime of L.",
    "B is a decoration with the single structure, at level 0, at every prime of L.\n\n*What the kind leaves out.* Every multiset that, at some prime of its modulus, does not have this structure: a class with two or more elements beside the class of 0, or elements spread over several levels of a prime power. Two things that it leaves out add nothing (the referee's remark): a shift of all elements by one residue changes no bad signing; and a multiset that has the single structure at every prime of its modulus at a higher level (all elements divisible by p^j, one in each class t·p^j modulo p^(j+1)) has, by parts (a) to (c) of the same Theorem 1, the bad signings of the system with the same sets A_p.")
# change 2: the heading
rep("**What follows by counting** (mine; elementary).", "**What follows by counting** (elementary; part 6 says what of it is in earlier texts).")
# change 1: point 1
rep("It is empty if s = m (an odd number of signs ±1 does not add up to 0), and for odd m it is empty unless T has an odd number of primes.",
    "For odd m the event is empty unless T has an odd number of primes (the total is odd); s is even, so s ≤ m − 1. For even m it is empty unless T has an even number of primes; with s = m it is not empty when Σ e_p = 0. (The text as refereed said \"empty if s = m\"; that is false for even m: the referee's {10, 5, 3, 6, 9, 12} on Z_15 has two signings bad at 15.)")
# point 5 for odd m, odd sets
rep("5. A ceiling for the kind: U(m) plus the shares of all the events E(T, e) with three or more primes that fit (s ≤ m − 1), added as if all those T were compatible at once and no two events met. No system of singles on m elements has more.",
    "5. A ceiling for the kind, for odd m: U(m) plus the shares of all the events E(T, e) for the sets T of an odd number of primes, three or more, that fit (s ≤ m − 1), added as if all those T were compatible at once and no two events had a signing in common. No system of singles on m elements has more.")
# part 2: one set fits; change 5
rep("For m = 13 one family fits, (3, 5, 7),", "For m = 13 one set of three fits, (3, 5, 7),")
rep("so the family adds 6 signings at most,", "so the set adds 6 signings at most,")
rep("The same happens at m = 15 (the family (3, 5, 7) adds 20 signings: 4634 + 20 = 4654 of 32768) and at m = 17 (the families (3, 5, 7) and (3, 5, 11) add 70 and 6: 17318 + 76 = 17394 of 131072): the systems found attain the ceiling of point 5. From m = 19 on the families that fit cannot all be compatible at once (at m = 19 four fit; (3, 5, 7), (3, 5, 11) and (3, 7, 11) together would need 3, 5, 7 and 11 pairwise compatible, 22 singles), and I do not know the largest value of the kind; the system found for m = 19 has 65526 bad signings against a ceiling of 65536 of 524288.",
    "The same happens at m = 15 (the set (3, 5, 7) adds 20 signings: 4634 + 20 = 4654 of 32768) and at m = 17 (the sets (3, 5, 7) and (3, 5, 11) add 70 and 6: 17318 + 76 = 17394 of 131072): the systems found attain the ceiling of point 5.\n\nFor the rows from m = 19 to 33 the count found is below the ceiling. At m = 19 the ceiling cannot be attained, for two reasons. The four sets that fit cannot all be compatible at once: (3, 5, 7), (3, 5, 11) and (3, 7, 11) together would need 3, 5, 7 and 11 pairwise compatible, 22 singles. And two events can be the same signings (the referee's remark): 3 + 5 + 11 = 19, so the event of (3, 5, 11) with its three signs + is the signing with every sign +, which is already an event of the prime 19. The system found for m = 19 has 65526 bad signings against a ceiling of 65536 of 524288. By a hand argument in the referee's report (its change 5), which nobody has read and which I have not checked, 65526, 248462 and 947100 are the largest counts of the kind for m = 19, 21 and 23; I claim it for none of them.")
# change 10: how the systems were found
rep("starts from \"staircases\" (the first k primes pairwise compatible, the other primes' singles at the other end of the list of elements), from the shared pattern and from random systems; then one element of one set is exchanged at a time, and every exchange that does not lower the exact count is kept. For 35 ≤ m ≤ 109 the same from staircases only, with the primes up to 31 only (and no exchanges beyond m = 61).",
    "starts from \"staircases\" (the first k primes pairwise compatible, the other primes' singles at the other end of the list of elements), from a second kind of start that the program calls \"core\" (the first k primes pairwise compatible, the other primes' singles from the seventh element on where they fit and at the other end where they do not), from the shared pattern and from random systems; then one element of one set is exchanged at a time, and every exchange that does not lower the count (exact by the rule of part 1) is kept. For 35 ≤ m ≤ 109 the same from staircases only, with the primes up to 31 only (and no exchanges beyond m = 61).")
# part 4: changes 7, 8 and the recounts
rep("(`check-table-definition.out`: equal); and by `eng2.values_w` for m = 13 to 21 (`check-table-values.out`: equal).",
    "(`check-table-definition.out`: equal); and by `eng2.values_w` for m = 13 to 21 (`check-table-values.out`: equal). The referee recounted the rows m = 13 to 21 from the definition with a program of its own (by its report: equal).")
rep("- The rows for m ≥ 23 rest on the rule alone (the two programs of the rule agree there; no count from the definition).",
    "- The rows for m ≥ 23 rest on the rule alone: there is no count from the definition. They were computed by `design2.py` (m ≤ 109) and by `design.py` (m ≥ 199); the referee recounted all 36 rows with programs of its own for the rule (by its report: equal).")
rep("- Every number in this text is printed by `cited_numbers.py` or `oddtable.py`.",
    "- Every number computed here is printed by `cited_numbers.py` or `oddtable.py`; the numbers taken from other texts stand with the names of their texts.")
# part 5: changes 9, 11
rep("- No multiset outside the kind was tried here: no prime powers, no classes with two or more elements at a prime. The searches recorded in section 17's third text (its §7, hill climbing) had met at most 0.1457 at thirteen elements, below both numbers here.",
    "- No multiset outside the kind was tried by me: no class with two or more elements at a prime, no elements spread over several levels (for the single structure at a higher level nothing can be gained: part 1). The searches recorded in section 17's third text (hill climbing; its `search-A2.out`) had met at most 597/4096 = 0.14575 at thirteen elements, below both numbers here. The referee searched around the multiset of part 0, counting from the definition: every change of one element to any residue of Z_15015, a family of changes of two elements, walks, and lifts to the moduli 45045, 75075, 105105, 255255, 135135 and 225225; by its report 641,677 multisets, repetitions included, and nothing above 1260.")
rep("- The largest value of the kind for m ≥ 19.", "- The largest value of the kind for m ≥ 19 (for 19, 21 and 23 there is the referee's hand argument named in part 2, unchecked).")
# part 6: changes 2, 12
a = t.index("## 6. Whose is what"); b = t.index("## 7. Files")
new6 = '''## 6. Whose is what

- The structure statement of part 1, with the words single, flat, compatible: section 25's texts (the first text's Theorem 1; the second's Lemma U1; "single structure" is road A's, section 24); "systems" is the first text's word. That an element shared between two primes removes the value at every divisor that contains both is said in section 25. That the events "p flat" of pairwise compatible primes are independent, each with the probability 2^(−(p−2)) whatever the rest of the system, is in the proof of the first text's Corollary 2 and in the second text's Corollary U2 (ii).
- Point 3 is section 17's. The share of one prime's pattern, 2^(2−q)·P(a sum of m − q + 1 signs is 1), is in the brief of that round (mine, as a lead); the second text has it as its U_p(m) for odd m ("the brief's pattern") and U(m) as its column Σ_p U_p, for odd m up to 15; the disjointness by totals is in the first text, in its sentence on the example for eleven elements ("whose events are disjoint (the sum of the signs is ±3, ±5, ±7, ±11)").
- The family with all primes pairwise compatible: on 3, 5, 7 in section 18 (mine there), on 3, 5, 7, 11 in section 21, with the ten primes up to 31 in section 23 (its Proposition B). The shared pattern for a fixed m: section 17's first text for m = 11 (the example on Z_1155) and its third text (§7: 43/256 for m = 11 and 627/4096 for m = 13). The first text's example for seven elements, {0, 3, 9, 12, 32, 36, 97} on Z_105, already keeps the singles of 3 (32 and 97) and of 5 (0, 3, 9, 36) apart: the referee's observation; `cited_numbers.out` has the residues and its count, 28 of 128.
- The inequality called "sharing never helps": section 25 (its fourth text), in Lean by section 26.
- Mine, as far as I know and as far as a search by the referee's copy went (a search is not a reading): point 1 for a fixed m and three or more primes; the ceiling of point 5; the multiset of part 0 and β(13) ≥ 315/2048; the search and its table.
- The referee's: the correction of point 1 for even m with its example; the second reason why the ceiling is not attained at m = 19; the hand argument for m = 19, 21, 23; the search around the multiset of part 0.

'''
t = t[:a] + new6 + t[b:]
# part 7: change 13
rep("`check_mixed.py`, `check_table.py` with their outputs, `cited_numbers.py`, `cited_numbers.out`,",
    "`check_mixed.py` (it has no output of its own: `check_table.py` and `cited_numbers.py` use it), `check_table.py` with `check-table-definition.out` and `check-table-values.out`, `design-check.out`, `design2-check.out` (the two checks of the rule), `cited_numbers.py`, `cited_numbers.out`,")
rep("`picture-data-before.json` (the picture's numbers before this text).",
    "`picture-data-before.json` (the picture's numbers before this text); `brief-referee-apart.md`, `report-referee.md`@@REPORT2@@, `referee/` (the referee's programs and outputs), `apart.as-refereed.md` (this text as the referee first read it), `revise_after_referee.py`, `build_apart.py`.")
for old, new in R:
    assert t.count(old) == 1, (t.count(old), old[:70])
    t = t.replace(old, new)
io.open('apart.md', 'w', encoding='utf-8').write(t)
print('replacements:', len(R), '+ part 6 rewritten;', len(t.split()), 'words')
