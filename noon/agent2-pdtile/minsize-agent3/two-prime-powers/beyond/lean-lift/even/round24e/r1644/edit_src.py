"""one-off: corrections of the text's source parts (each old string must stand exactly once)"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.1.md', [
 ('From Q3 (`quarter/three/result.md`): (F1) in both directions; (F2); Lemma G (i), (ii), (iii).', 'From Q3 (`quarter/three/result.md`): (F1) in both directions; Lemma G (i), (iii).'),
 ('(F1) in both directions; Lemma G (i), (ii), (iii); (8.2) to (8.6), (8.8); U20\'s Statement 2', '(F1) in both directions; Lemma G (i), (iii); (8.2) to (8.6), (8.8); U20\'s Statement 2'),
 ('4224, 3960, 3712, 3480, 3456, 3264 for the six lists with a class of ten or more (both inside the largest class)', '4224, 3960, 3712, 3480, 3456, 3264 for (10,4,4,4,2), (10,6,4,2,2), (12,4,4,2,2), (12,6,2,2,2), (14,4,2,2,2), (16,2,2,2,2) (both inside the largest class)'),
 ('*Not proved:* the row\'s largest count; it lies between 500818 (the multiset M3 of part 3) and 501074.',
  '- (v) *Without Lemma III16 (b)* (36·2226 for every placement) the largest sum is 501722, in the main placement, 232 below 501954: **the row is closed without Z20\'s Lemma B**; (b) is needed for the numbers 501074 and 500818 only.\n*Not proved:* the row\'s largest count; it lies between 500818 (the multiset M3 of part 3) and 501074.'),
 ('I use Z20\'s Lemma B (refereed) with its (H) read for the class of sixteen itself; that reading is the first thing a referee should attack (part 6).',
  'I use Z20\'s Lemma B (refereed) with its (H) read for the class of sixteen itself; that reading is the first thing a referee should attack (part 6), but the row does not hang on it: with 36·2226 for every placement the largest sum is 501722, 232 below 501954 (Theorem R1644 (v)).'),
 ('its "at most about 501466 by the shapes" is passed by 501074', 'its "at most about 501466 by the shapes" is improved to 501074'),
 ('So the row has at most 3205230 bad signings of 16777216, 880 below 3206110.', 'So the row has at most 3205230 bad signings of 16777216, 880 below 3206110; without Lemma III16 (b) the same sums give 501722, 232 below (Theorem R1644 (v)).'),
])
sub('result.src.2.md', [
 ('2704156 + 501074 = 3205230. ∎', '2704156 + 501074 = 3205230. (v) The same program with 36·2226 for every placement: the largest sum is 501722 = 501074 + 36·18, in the main placement; the program ASSERTS that each of these sums is at most 501954 and prints the largest of each list (its last two lines). ∎'),
])
print('sources corrected')
