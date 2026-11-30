"""Role K21.  Fourth one-off change of the text parts: Proposition 5 (S_3, S_5, S_7 not pairwise disjoint: at most
247556), found late in the sitting, with the places that speak of that case."""
def patch(name, pairs):
    t = open(name).read()
    for old, new in pairs:
        assert t.count(old) == 1, (name, old)
        t = t.replace(old, new)
    open(name, 'w').write(t)
patch('text-1.md', [
 ('**What this says about "the kind" of `apart/apart.md`**',
  '''**Proposition 5 (S_3, S_5, S_7 not pairwise disjoint: the largest count). Found late in the sitting; by hand, on the lists of `zq21.out`; the statement of this text that has been reread least.** *Given: Propositions M1, M2, M3 (a); Lemma Z21 with the lines 'without "pairwise disjoint"' of `zq21.out`; the three signings of the proof of Theorem 2.* A multiset of the setting M whose sets S_3, S_5, S_7 are not pairwise disjoint has at most **247556** bad signings, and 247556 is attained (the system of the search in `named21.out`, part 3: S_5 and S_7 share two elements, S_3 ∪ S_5 ∪ S_7 lies in T_11, S_3 ∪ S_5 in T_13). (Theorem 1 keeps its 247570, which remains true.) **[21]** Here the brief's coincidence between two sets of three primes occurs: when S_5 and S_7 overlap, {3,7} can be admissible at 11 beside {3,5} at 13, and the two signings with twenty-one equal signs lie in F_11({3,7}) (3 + 7 + 11 = 21) and in F_13({3,5}) (3 + 5 + 13 = 21).

**What this says about "the kind" of `apart/apart.md`**'''),
 ('- at most 246246 + 1020·[11 | n] + 278·[13 | n] + 20·[17 | n] + 6·[19 | n] ≤ 247570 when they are not.',
  '- at most 246246 + 1020·[11 | n] + 278·[13 | n] + 20·[17 | n] + 6·[19 | n] ≤ 247570 when they are not (sharp form: Proposition 5, at most 247556).'),
])
patch('text-2.md', [
 ('**Proof of Proposition 4.**',
  '''**Proof of Proposition 5.** |W| = 246246 (Proposition M1), |Z_17| ≤ 20, |Z_19| ≤ 6 (Lemma Z21). *The values at 11 and 13.* By M3 (a) and M2 (c): at the structure ((11, 1^10); 0), |Z_11| = 924 + 70·a_35 + 20·a_37 + 6·a_57, where a_π = 1 if the pair π is admissible at 11 (its two sets are disjoint and lie in T_11; then 5, 3 or 1 elements of T_11 are free) and 0 if not; at every other structure |Z_11| ≤ 834 (the line 'without "pairwise disjoint"' for 11 in `zq21.out`: 1020, 834, 760). At ((9, 1^12); 0), |Z_13| = 252 + 20·b_35 + 6·b_37 in the same way ({5,7} does not fit into a class of nine); at every other structure |Z_13| ≤ 228 (the same line for 13: 278, 228, 200). A pair whose two sets meet is admissible nowhere. *S_3 meets S_5:* a_35 = b_35 = 0, so |Z_11| ≤ 950, |Z_13| ≤ 258, and the count is at most 246246 + 950 + 258 + 26 = 247480. *S_3 is disjoint from S_5 and meets S_7:* a_37 = b_37 = 0, |Z_11| ≤ 1000, |Z_13| ≤ 272: at most 246246 + 1000 + 272 + 26 = 247544. *S_3 is disjoint from S_5 and from S_7:* then S_5 meets S_7, a_57 = 0, |Z_11| ≤ 1014 and |Z_13| ≤ 278. If |Z_11| < 1014, then |Z_11| ≤ 994 (the values are 924 + 70·a_35 + 20·a_37, or at most 834): at most 246246 + 994 + 278 + 26 = 247544. If |Z_13| ≤ 258: at most 246246 + 1014 + 258 + 26 = 247544. There remains |Z_11| = 1014 with |Z_13| = 272 or 278: then S_3, S_5, S_7 lie in T_11, S_3 and S_5 lie in T_13, and {3,7} is admissible at 11, {3,5} at 13. The signing with all signs t lies in F_11({3,7}; t, (t, t)) (the single elements of 11, S_3 and S_7 have t; the three free elements of T_11 add up to 3t = t + t + t) and in F_13({3,5}; t, (t, t)) (the same with S_5 and the three free elements of T_13): |Z_11 ∩ Z_13| ≥ 2. With |Z_13| = 272: at most 246246 + 1014 + 272 − 2 + 26 = 247556. With |Z_13| = 278: S_7 lies in T_13 as well; put D := S_7 \\ S_5, at least two elements (S_5 is not inside... S_7 has six elements, S_5 four), which lie in T_11 and in T_13 and outside S_3 ∪ S_5. For z ∈ D the signing with −t exactly on S_5 ∪ {z} lies in F_13({3,5}; t, (t, −t)) and in F_11(∅; t), and for two elements y, y′ of D the signing with −t exactly on S_3 ∪ {y, y′} lies in F_11({3,5}; t, (−t, t)) and in F_13(∅; t): these are the first two coincidences of the proof of Theorem 2, whose verification there uses only the two structures ((11, 1^10); 0) and ((9, 1^12); 0), that S_3 and S_5 are disjoint and lie in T_11 and in T_13, and that z, y, y′ are elements of T_11 ∩ T_13 outside S_3 ∪ S_5. So at least 2 signings with sum 11t and 1 with sum 13t for each t, and with the constant ones |Z_11 ∩ Z_13| ≥ 2 + 4 + 2 = 8: at most 246246 + 1014 + 278 − 8 + 26 = 247556. *Attained:* the search's system, counted from the definition (part 3). ∎

**Proof of Proposition 4.**'''),
])
patch('text-2.md', [
 ('put D := S_7 \\ S_5, at least two elements (S_5 is not inside... S_7 has six elements, S_5 four), which lie',
  'put D := S_7 \\ S_5, at least two elements (S_7 has six elements, S_5 four), which lie'),
])
patch('text-0.md', [
 ('with S_3, S_5, S_7 not pairwise disjoint at most 247570;', 'with S_3, S_5, S_7 not pairwise disjoint at most 247556, attained (Proposition 5, found late and reread least);'),
 ('the exact largest count when S_3, S_5, S_7 are not pairwise disjoint (between the search\'s value in part 3 and 247570); ', ''),
])
patch('text-3.md', [
 ('| Proposition 4 | upper bounds in every multiset; attained: sixteen exact counts | yes |',
  '| Proposition 4 | upper bounds in every multiset; attained: sixteen exact counts | yes |\n| Proposition 5 | count ≤ 247556 in every system of `nd21.py` (aimed at the cases of its proof); in the seven runs of `test_m21.py` only ≤ 247570 is asserted, and each run prints the largest count that it met when not disjoint: `assemble.py` asserts that this is at most 247556 in each of the seven outputs; attained: the search of `named21.py` | yes in `nd21.py`; for the seven runs through their printed maxima |'),
 ('**The arithmetic of the text** (`chk_numbers.py`, `chk-numbers.out`):',
  '**Proposition 5** (`nd21.py`, `nd21.out`): systems of single elements at the seven primes with two of S_3, S_5, S_7 meeting, aimed at the cases of the proof:\n\n```\n{{file:nd21.out}}\n```\n\n**The arithmetic of the text** (`chk_numbers.py`, `chk-numbers.out`):'),
])
patch('text-4567.md', [
 ('5. **(Z17), (Z19), (Z0) without "pairwise disjoint"** and Theorem 1\'s 247570: crude, by the function `loose`; the true largest count in that case is not known to me (part 7).',
  '5. **Proposition 5** (not pairwise disjoint: 247556). Found late in the sitting, proved by hand on the lists of the function `loose`, and reread once. Its case split and the sentence "at every other structure at most 834 / 228" are the places to attack. Nothing above it depends on it: Theorem 1 uses the crude 247570, which rests only on (Z0), (Z17), (Z19).'),
])
patch('text-7.md', [
 ('- **The exact largest count when S_3, S_5, S_7 are not pairwise disjoint.**', '- **(Done late: Proposition 5.) The exact largest count when S_3, S_5, S_7 are not pairwise disjoint.**'),
])
print('text parts patched a fourth time (Proposition 5)')
lines = open('text-7.md').read().split('\n')
k = [i for i, l in enumerate(lines) if l.startswith('- **(Done late: Proposition 5.)')]; assert len(k) == 1
lines[k[0]] = '- (Open until late in the sitting; now Proposition 5.) The exact largest count when S_3, S_5, S_7 are not pairwise disjoint. I had first only the crude 247570; then 247564, by the remark that a pair of the primes 3, 5, 7 whose sets meet is admissible at no q; the largest count of the search, 247556 = 246246 + 1014 + 272 + 20 + 6 − 2, showed where the last 8 go (with 272 at 13: the six that 13 has less, and the two constant signings; with 278 at 13: at least eight signings that Z_11 and Z_13 share). The proposition was written after the seven runs of `test_m21.py` had been started, so those runs assert only 247570; `nd21.py` asserts 247556.'
open('text-7.md', 'w').write('\n'.join(lines))
print('and the item of part 7 on that case')
patch('text-1.md', [
 ('so the brief\'s second coincidence 3 + 7 + 11 = 21 does not occur at the top.',
  'so the brief\'s second coincidence 3 + 7 + 11 = 21 does not occur at the top; it does occur when S_5 and S_7 overlap (Proposition 5).'),
])
print('and the lead on 3 + 7 + 11 in part 1')
patch('text-4567.md', [
 ('Proposition T3; Proposition 4; the observation', 'Proposition T3; Proposition 4; Proposition 5; the observation'),
])
print('and Proposition 5 in part 5')
patch('text-1.md', [
 ('the statement of this text that has been reread least.** *Given: Propositions M1, M2, M3 (a);',
  'the statement of this text that has been reread least.** (The like of T19\'s Proposition Z′, which is its second referee\'s, and proved on the pattern of its proof.) *Given: Propositions M1, M2, M3 (a);'),
])
print('and the credit for the pattern of Proposition 5')
patch('text-3.md', [
 ('They are random, not exhaustive. No test goes outside the setting M.',
  'They are random, not exhaustive (`kind21.py` goes through all its types, but these are a small part of the setting M). No test goes outside the setting M.'),
])
print('and the sentence on what the tests do not cover')
patch('text-4567.md', [
 ('Tested by exact counts for every pair (c, c′) (`named21.out`) and in the random runs, where the formula is asserted;',
  'Tested by exact counts for every pair (c, c′) (`named21.out`), on every type of `kind21.py`, and in the random runs, where the formula is asserted;'),
])
print('and the by-types check in part 6')
