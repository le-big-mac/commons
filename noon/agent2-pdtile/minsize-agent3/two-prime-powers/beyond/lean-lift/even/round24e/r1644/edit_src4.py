"""one-off (after edit_src.py): what the main placement rests on is said in full; the floating-point check is named"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
assert 382096 + 80136 + 8194 + 768 + 30784 == 501978 and 501978 - 648 == 501330 and 501074 + 648 == 501722
sub('result.src.3.md', [
 ('The main placement rests on it: with 36·2226 its sum is 501074 + 648 = 501722, still below 501954 now (Lemma E7 took 256 off), so the row would stay closed without (b), with 232 to spare; but then (iv)\'s "880 below" and Remark T7\'s numbers move by 648.',
  'It and Lemma E7 carry the main placement between them: with both, 501074; with (b) and the map\'s 6·128 = 768 in the place of Lemma E7\'s 512, 501330 (the map\'s "624 below"; my first table, `lists1644-K1.out`, has 501332 because it carried the term 2 there); with Lemma E7 and 36·2226 in the place of (b), 501722 (232 below); with neither, 501978, the map\'s "24 above". So the row is closed if ONE of the two stands; Remark T7\'s numbers need (b).'),
 ('the criterion `exactn.forms_at`, which is not mine (its counts agree with the planner\'s pieces on three multisets).',
  'the criterion `exactn.forms_at`, which is not mine (its counts agree with the planner\'s pieces on three multisets, and with a floating-point check from the definition on two: part 3).'),
 ('**No assertion failed in any run.**', '**No assertion failed in any run.** *A check of the criterion from the definition* (`chk_float.py`, complex floating point, modulus below 1e-9 against "bad at d", ASSERTED to agree for every divisor): @@FLOAT@@.'),
])
sub('result.src.1.md', [
 ('**the row is closed without Z20\'s Lemma B**; (b) is needed for the numbers 501074 and 500818 only.',
  '**the row is closed without Z20\'s Lemma B, given Lemma E7**; (b) is needed for the numbers 501074 and 500818 only. With (b) and without Lemma E7 (768 for 512) the main placement has 501330; with neither, 501978, 24 above: one of the two is needed.'),
 ('but the row does not hang on it: with 36·2226 for every placement the largest sum is 501722, 232 below 501954 (Theorem R1644 (v)).',
  'but the row does not hang on it alone: with 36·2226 for every placement the largest sum is 501722, 232 below 501954, given Lemma E7; with it and without Lemma E7, 501330; with neither, 501978 (Theorem R1644 (v)).'),
 ('without Lemma III16 (b) the same sums give 501722, 232 below (Theorem R1644 (v)).', 'without Lemma III16 (b) the same sums give 501722, 232 below; one of Lemma III16 (b) and Lemma E7 is needed (Theorem R1644 (v)).'),
])
print('sources corrected (4)')
sub('result.src.3.md', [
 ('U20: "Setting and words", Statements 1 to 4 (statements; no proof).', 'U20: "Setting and words", Statements 1 to 4 (statements); of the proofs, that of Statement 3 (III).'),
 ('(I read that statement, not its proof)', '(I read that statement and the paragraph (III) of its proof)'),
])
print('sources corrected (4b)')
sub('result.src.3.md', [
 ('T20: Lemma C20, Lemma N20, Remark R1 (statements whole; the first lines of their proofs only).', 'T20: Lemma C20, Lemma N20 (statements whole; the first lines of their proofs only); Remark R1 (statement and proof; the list at 7 behind its 762 is that text\'s program\'s).'),
])
print('sources corrected (4c)')
sub('result.src.3.md', [('R1244: the statements of Lemmas W16, S44, S44⁺ (their heads).', 'R1244: the heads of the statements of Lemmas W16, S44, S44⁺ and of Remark W584.')])
print('sources corrected (4d)')
