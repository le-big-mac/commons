"""Role K21.  Third one-off change of the text parts: Proposition T3 in its wider form (the formula at the two
largest structures of 17 and of 19; 248456 for every other multiset), with the places that speak of it."""
def patch(name, pairs):
    t = open(name).read()
    for old, new in pairs:
        assert t.count(old) == 1, (name, old)
        t = t.replace(old, new)
    open(name, 'w').write(t)
def block(name, start, end, new):
    """replace everything from the line that begins with `start` up to (not including) the line that begins with `end`"""
    lines = open(name).read().split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith(start)]; assert len(i) == 1, (name, start, i)
    j = [k for k, l in enumerate(lines) if l.startswith(end) and k > i[0]]; assert j, (name, end)
    open(name, 'w').write('\n'.join(lines[:i[0]] + new.split('\n') + lines[j[0]:]))
block('text-1.md', '**Proposition T3 (who has 248460', '**Proposition 4 (by modulus',
'''**Proposition T3 (the counts from 248458 up, in the setting M).** *Given: Theorems 1 and 2 with their proofs; Lemma Z21.* Let B be in the setting M.
(1) If (iv), (v), (vi) hold, the level of 17 has structure ((5, 1^16); 0) (put δ_17 := 0) or ((3, 3, 1^15); 0) (δ_17 := 1), and the level of 19 has structure ((3, 1^18); 0) (δ_19 := 0, Y_19 := T_19) or ((1^19); 2) with its two outside elements in one class modulo 19^(a_19) (δ_19 := 1, Y_19 := that class; this needs 19² | n), then **|Bad(B)| = 248462 − 2δ_17 − 2δ_19 − c(c + 1) − 2c′**, with c as in Theorem 2 and c′ := |Y_19 ∩ T_11 \\ (S_3 ∪ S_5)|.
(2) Every other multiset of the setting M has at most **248456** bad signings (attained: the brief's multiset modulo 255255, part 3).
(3) So B has exactly **248460** if and only if (1) applies with (δ_17, δ_19, c, c′) one of (0, 0, 1, 0), (0, 0, 0, 1) [family (A): the four largest structures and one element against (ix) or against (x)], (1, 0, 0, 0) [family (B): 17 at ((3, 3, 1^15); 0)], (0, 1, 0, 0) [family (C): 19 at ((1^19); 2), its outside class Y_19 with Y_19 ∩ T_11 ⊂ S_3 ∪ S_5]; and exactly 248458 if and only if (1) applies with one of (0, 0, 1, 1), (0, 0, 0, 2), (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1), (1, 1, 0, 0).
''')
block('text-2.md', '**Proof of Proposition T3.**', '**Proof of Proposition 4.**',
'''**Proof of Proposition T3.** *(1)* The proof of Theorem 2, "the count under (iv) to (viii)", with two changes. At ((3, 3, 1^15); 0), Z_17 = F_17(∅) has 18 signings (Lemma Z21, (Z17)) with the sums ±17, which no other set has: it is disjoint from everything, as before. At ((1^19); 2) with one outside class Y_19 = {y_1, y_2}: Z_19 = F_19(∅; t) = {the nineteen single elements of 19 have t, σ(Y_19) = 0} is, for each t, the two signings with −t at one element y of Y_19 and t elsewhere, 4 in all (Lemma Z21, (Z19)); the sum is 19t; this is the line "all t but ONE element" of the table of sums with Y_19 for T_19, and such a signing lies in F_11({3,5}; t, (t, t)) exactly when y is one of the five further elements of T_11. Everything else in that proof uses only (iv), (v), (vi). So |Bad(B)| = 247170 + 994 + 272 + (20 − 2δ_17) + (6 − 2δ_19) − c(c + 1) − 2c′. *(2)* If S_3, S_5, S_7 are not pairwise disjoint, the count is at most 247570 (Theorem 1). Let them be pairwise disjoint and let (1) not apply. Then by Lemma Z21 one of these holds: |Z_11| ≤ 944 ((v) fails); |Z_13| ≤ 258 ((vi) fails); |Z_17| ≤ 12 (17 at neither of its two structures, or no level of 17); |Z_19| = 0 (19 at neither of its two structures, or no level of 19). So |Z_11| + |Z_13| + |Z_17| + |Z_19| ≤ 1292 − 6, and the count is at most 247170 + 1286 = 248456. *(3)* By (2) a count of 248460 or 248458 needs (1), and there 2δ_17 + 2δ_19 + c(c + 1) + 2c′ is 2 or 4; c(c + 1) is 0, 2, 6 or 12; the solutions are the four and the seven listed. ∎
''')
patch('text-0.md', [
 ('(4) who has 248460 (Proposition T3: three families), every other multiset of the setting M at most 248458;',
  '(4) the counts from 248458 up (Proposition T3): a formula for the count at the two largest structures of 17 and of 19, three families with 248460, seven cases with 248458, and at most 248456 for every other multiset of the setting M;'),
 ('who has 248458; anything in Lean.', 'who has 248456 and less; anything in Lean.'),
])
patch('text-3.md', [
 ('| Proposition T3 | count = 248460 exactly in (A), (B), (C); otherwise 248462 or ≤ 248458 | yes |',
  '| Proposition T3 | count = 248460 exactly in (A), (B), (C), otherwise 248462 or ≤ 248458: all runs; (1) the formula with δ_17, δ_19, c, c′ and (2) ≤ 248456 for every other multiset: the last two runs and `named21.out` | yes |'),
 ('Five runs; the first two are of the program as it was before the assertion on the structure in (A3), the mode k1 and one counter were added (kept as `test_m21.as-in-runs-11-12.py`); the last three are of `test_m21.py` as it is.',
  'Seven runs; the first two are of the program as it was before the assertion on the structure in (A3), the mode k1 and one counter were added (kept as `test_m21.as-in-runs-11-12.py`); the next three of the program before the assertions of Proposition T3 (1), (2) and the further prime 23 in the random mode were added (kept as `test_m21.as-in-runs-13-14-15.py`); the last two are of `test_m21.py` as it is. Nothing else was changed in the program between the runs.'),
 ('`test-m21-15k1.out` (k1):\n\n```\n{{file:test-m21-15k1.out}}\n```',
  '`test-m21-15k1.out` (k1):\n\n```\n{{file:test-m21-15k1.out}}\n```\n\n`test-m21-16top.out` (top, with T3 (1), (2)):\n\n```\n{{file:test-m21-16top.out}}\n```\n\n`test-m21-17.out` (random, with T3 (1), (2)):\n\n```\n{{file:test-m21-17.out}}\n```'),
 ('all five runs; the structure ((11, 1^10); 0): the last three runs', 'all seven runs; the structure ((11, 1^10); 0): the last five runs'),
 ('every pair (c, c′); the families (B), (C) and neighbours;', 'every pair (c, c′); the families (B), (C) and neighbours, with 17 and 19 both at their second structures;'),
])
patch('text-4567.md', [
 ('4. **Proposition T3, "every other at most 248458"**: it needs the second values of the table (944, 258, and for 17 and 19 the complete lists) and the two cases s = 2; asserted in every multiset of the tests, but the families (B) and (C) are met only where the builder aims at them (the "top" runs).',
  '4. **Proposition T3 (2), "every other at most 248456"**: it needs the second values of the table (944, 258, and for 17 and 19 the complete lists); asserted in every multiset of the last two runs; the cases with δ_17 = 1 or δ_19 = 1 are met mostly where the builder aims at them (the "top" runs).'),
])
patch('text-7.md', [
 ('- Who has 248458 and below. The count under (iv), (v), (vi) for EVERY structure of 17 and 19 (the like of T19\'s Proposition T2′ (1)): only the two largest structures of each are treated (Proposition T3).',
  '- Who has 248456 and below. The count under (iv), (v), (vi) for the other structures of 17 and 19 (the like of T19\'s Proposition T2′ (1) in full): only the two largest structures of each are treated (Proposition T3).'),
])
print('text parts patched a third time (Proposition T3)')
patch('text-3.md', [
 ('No exact count was made on a modulus with a prime above 19 (such a prime has no live level, (A1)).',
  'A prime above 19 (which has no live level, (A1)) is in the modulus only in part of the last random run (23; the number of multisets is in its output).'),
 ('Mode "k1": the full group of 11 has one or two single elements (the place where T19\'s proof fails).',
  'Mode "k1": the full group of 11 has one or two single elements (the place where T19\'s proof fails). In the last random run some moduli have the further prime 23.'),
])
print('and the lines on the prime 23')
RX = r'^seed|two live levels'
patch('text-3.md', [('{{file:test-m21-%s.out}}' % s, '{{grep:test-m21-%s.out:%s}}' % (s, RX + (r'|\(Theorem 1\)' if s == '14mod' else ''))) for s in ('11', '12top', '13', '14mod', '15k1')] + [
 ('Nothing else was changed in the program between the runs.',
  'Nothing else was changed in the program between the runs. The outputs of the last two runs are given whole; of the first five only two lines each are copied here, the first (how many multisets, of which kinds) and the line on the levels and the single elements of 11, and for the run in the mode "mod" also the line by the primes in the modulus; their other lines, of the same form as in the last two runs, are in the files.'),
 ('```\n{{file:named21.short.out}}\n```\n\n(Each line is cut here before its last two fields, the structures at 11, 13, 17, 19 and the count by least divisor; the whole lines are in `named21.out`.)',
  '```\n{{file:named21.out}}\n```'),
])
print('and the shorter outputs in part 3')
patch('text-0.md', [
 ('(its first referee said so without saying where)',
  '(its first referee\'s report says so in one sentence, "For m ≥ 21 the proof does not go through as written at q = 11", beside the inequalities through which the proof uses the number of elements; it gives no repair)'),
])
print('and the sentence on the first referee in part 0')
patch('text-0.md', [
 ('(Theorem 2): the structures ((11, 1^10); 0)', '(Theorem 2): S_3, S_5, S_7 pairwise disjoint, the structures ((11, 1^10); 0)'),
])
print('and "pairwise disjoint" in part 0')
patch('text-7.md', [
 ('Before the long runs there were three trial runs of under a minute (`try-1.out`, `try-2.out`, `try-3.out`), also without a failure.',
  'Before the long runs there were four trial runs of under a minute (`try-1.out` to `try-4.out`, one for each mode), also without a failure.'),
])
print('and the four trial runs in part 7')
patch('text-7.md', [
 ('Between that and 247564 I do not know the value. It is 898 or more below 248462, so it touches no statement here.',
  'Between that and 247564 I do not know the value. It is 898 or more below 248462, so it touches no statement here. (A lead for whoever wants the value, by hand and unchecked beyond these lines: in this case the brief\'s coincidence between two sets of three primes DOES occur. When S_5 and S_7 overlap, {3,7} can be admissible at 11 beside {3,5}, and then the signing with twenty-one equal signs t lies in F_11({3,7}; t, (t, t)) (its three free elements add up to 3t; 3 + 7 + 11 = 21) and in F_13({3,5}; t, (t, t)) (3 + 5 + 13 = 21): two signings counted twice.)'),
])
print('and the lead on the two sets of three primes in part 7')
patch('text-3.md', [
 ('**The arithmetic of the text** (`chk_numbers.py`, `chk-numbers.out`):',
  '**The top of the kind by types** (`kind21.py`, `kind21.out`; the plan of T19\'s `kind19.py`): systems of single elements at the seven primes with (iv) to (viii), one for each type (how many of the five further elements of T_11 lie in S_7; c; the cells of the three elements of T_19), each counted from the definition:\n\n```\n{{file:kind21.out}}\n```\n\n**The arithmetic of the text** (`chk_numbers.py`, `chk-numbers.out`):'),
 ('yes; all sixteen pairs (c, c′) in `named21.out` |', 'yes; all sixteen pairs (c, c′) in `named21.out`; the formula on every type of `kind21.py` |'),
])
print('and the by-types check in part 3')
patch('text-3.md', [
 ('the last step (two look-up tables for an integer form in the signs) is mine. (a) The brief\'s multiset',
  'the last step (two look-up tables for an integer form in the signs) is mine. The recursion is that of (F1), so this counter does not test (F1) itself; that is what the comparison (b) with the definition is for, and it reaches twenty-one elements only on Z_105, Z_165 and Z_195. (a) The brief\'s multiset'),
])
print('and the caveat on the counter')
patch('text-4567.md', [
 ('The other reports: not opened.', 'The other five reports of that round: not read (one `grep` in them: part 5).'),
 ('- **Not opened at all**: N1, N2, T12 to T18, the twenty-element texts, section 25\'s text, `oddsearch/`. No number of them is used.',
  '- **Not read**: N1, N2, T12 to T16, T18, section 25\'s text and `oddsearch/` (not opened); the twenty-element texts (not opened, but for one `grep` for the words "setting M"); T17 (only the five lines that a `grep` for its condition (ix) showed); the account `beyond-up-sets.md` (only the three lines that a `grep` for "twenty-one" showed, none on the setting M). No number of them is used.'),
 ('first live levels of the primes ≥ 11 are 1 or 2 (3 only for 11, rarely);', 'the first live level of a prime ≥ 11 is 1 or 2 (a second live level of 11 is 2 or 3);'),
])
print('and what was read, in part 4')
patch('text-7.md', [
 ('The largest count found by the search of `named21.py` is in its last line (part 3);', 'The largest count found by the search of `named21.py` is in the line of its part 6 (part 3);'),
])
print('and the pointer to the search in part 7')
patch('text-7.md', [
 ('there were four trial runs of under a minute (`try-1.out` to `try-4.out`, one for each mode), also without a failure.',
  'there were six trial runs of under a minute (`try-1.out` to `try-6.out`: one for each mode, and two after the last change of the test program), also without a failure.'),
])
patch('text-0.md', [('and lie in no second set.', 'and lie in no second set at the top.')])
print('and the six trial runs; "at the top" in part 0')
patch('text-4567.md', [
 ('which are copied here; the plan of the table and of the tests.',
  'which are copied here; the plan of the table and of the tests; the method of the proof of Theorem 2 (the sets sorted by the sum of the signs, then by the signs on S_3 and S_5), which is that of T19\'s proof of its Theorem 2, and the three coincidences themselves, which T19 has at nineteen (two of them forced there).'),
])
print('and the credit for the method of Theorem 2')
patch('text-7.md', [
 ('Between that and 247564 I do not know the value.',
  'The search\'s largest count is 247556 = 246246 + 1014 + 272 + 20 + 6 − 2: the values 1014 and 272 at 11 and 13, which occur together when S_5 and S_7 share two elements, less the two constant signings of the lead below. Between 247556 and 247564 I do not know the value.'),
])
print('and 247556 in part 7')
