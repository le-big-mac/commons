"""Role T19: one more correction after the second looks (the sum 21 of F_13({3,5}) has no signing), in result.md."""
MARK = '(corrected on 30 November after the second looks: found by the coordinator when writing its account of this text; read by nobody)'
s = open('result.md', encoding='utf-8').read()
R = [
 ('Lemma Z, (Z13)', 'with 70 + 6 signings, of sums ±13 and ±21, ±15, ±11, ±5. Otherwise |Z_13(B)| ≤ 70.',
  'with 70 + 6 signings, of sums ±13 and ±15, ±11, ±5 ' + MARK + ' (before: "±21, ±15, ±11, ±5"; the value ±21 of 13v + 3e_3 + 5e_5, for v = e_3 = e_5, has no signing: the one free element would need the sign ±3). Otherwise |Z_13(B)| ≤ 70.'),
 ('Theorem 2, statement', '6 (F_13({3,5}): bad at 3^(j_0)·5^(i_5)·13^(a_13); sums ±21, ±15, ±11, ±5)',
  '6 (F_13({3,5}): bad at 3^(j_0)·5^(i_5)·13^(a_13); sums ±15, ±11, ±5) ' + MARK + ' (before: "sums ±21, ±15, ±11, ±5"; no signing of that set has the sum ±21)'),
 ('proof of Lemma Z', 'sums 13v and 13v + 3e_3 + 5e_5 ∈ ±{21, 15, 11, 5}.',
  'sums 13v and 13v + 3e_3 + 5e_5 ∈ ±{15, 11, 5} ' + MARK + ' (before: "±{21, 15, 11, 5}"; the six patterns are those with v, e_3, e_5 not all equal, and ±21 belongs to the two other patterns, which have no signing).'),
 ('proof of Theorem 2', 'Z_13: ±13, ±21, ±15, ±11, ±5; Z_17: ±17.',
  'Z_13: ±13, ±15, ±11, ±5 ' + MARK + ' (before: "±13, ±21, ±15, ±11, ±5"; no step of this proof uses ±21); Z_17: ±17.'),
]
for name, old, new in R:
    assert s.count(old) == 1, (name, s.count(old))
for name, old, new in R:
    s = s.replace(old, new)
assert '±21, ±15' not in s.replace('"±21, ±15, ±11, ±5"', '').replace('"sums ±21, ±15, ±11, ±5"', '').replace('"±13, ±21, ±15, ±11, ±5"', '')
assert s.endswith('nothing of mine is left running.\n')
s = s[:-1] + (' **One more correction, after these last replacements (30 November; read by nobody).** The coordinator, when writing its account of this text, counted the sums of the signs in the sets of Theorem 2 and found that F_13({3,5}) has no signing with the sum ±21: its six signings have the sums ±15, ±11, ±5 (for v = e_3 = e_5 the one free element would need the sign ±3, and nineteen signs do not add up to 21). My own count (`chk_sums19.py`, `chk-sums19.out`: the exact sets bad at the ten divisors of Theorem 2 for the system V1 of part 3, and the sets F_11({3,5}; v, e), F_13({3,5}; v, e) from their definition over all signings) agrees, and confirms the other lists of sums: W: ±3, ±5, ±7 and ±15, ±1, ±5, ±9; F_11({3,5}): ±19, ±13, ±9, ±3, with 1, 3, 3, 3 signings for each sign; ±11, ±13, ±17, ±19 at the levels of 11, 13, 17, 19. Corrected in four places, each marked where it stands: (Z13) of Lemma Z, the statement of Theorem 2, the proof of Lemma Z and the proof of Theorem 2. The number 6 and every other number stand; no step of the proof of Theorem 2 or of Proposition T2′ uses the sum ±21 (the sets are told apart there at the sums ±3, ±5, ±9, ±11, ±13, ±15 and ±17). Made by `revise3.py`; no referee had remarked on it.\n')
open('result.md', 'w', encoding='utf-8').write(s)
print('corrected:', ', '.join(n for n, o, w in R))
