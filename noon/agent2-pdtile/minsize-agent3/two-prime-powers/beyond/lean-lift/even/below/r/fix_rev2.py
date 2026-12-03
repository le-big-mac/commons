# revise_r.py: corrections after reading the revised text in place (sentences that said more or less than what was done)
s = open('revise_r.py', encoding='utf-8').read()
old = "assert '@@' not in d\n"
assert s.count(old) == 1
new = r'''must(ra, 'The account says "it matters only from pairs of 26 elements on" and "none exists below pairs of 26".', 'ra')
must(rb, 'The rule for os in the rows (m) and (m − 1, 1), which the text marks "not exercised": 4701 and 754 multisets with a bad signing of sum other than ±3, equality met in both.', 'rb')
rep('**No statement of the text as returned has changed, and no number of a numbered statement.**',
    '**No clause and no number of a numbered statement of the text as returned has changed; the "Given" lines of Statement 2, of Remark O7 and of Statement 3 have, and a sentence was added after the numbers U(m).**')
rep('that row needs rule D unless NP(36) is at most 120812382.', 'by the Rules with these numbers that row needs rule D unless NP(36) is at most 120812382.')
rep('NP(r) for even r ≤ m − 1 (the pairs of two odd classes, and a + 1, c + 1 in (a, c, 1) with a, c odd);',
    'NP(r) for even r ≤ m − 1 (the pairs of two odd classes, y + z in (O4), and a + 1, c + 1 in (a, c, 1) with a, c odd);')
rep("stands in T24's proof of Remark R1842′ (iii), for T14's Fact Q, which T24 proves from (8.4):",
    "stands in T24's proof of Remark R1842′ (iii), where T24 proves T14's Fact Q again and takes (8.4) for the sum:")
rep('Remark F4 is three lines and is met by an exhaustive count on eleven moduli.', 'Remark F4 is short and is met by an exhaustive count on eleven moduli.')
rep('(in the rows of these two kinds no multiset of my families had a bad signing with a sum other than ±3: **not exercised**).',
    '(in the rows of these two kinds no multiset of my families had a bad signing with a sum other than ±3: **not exercised** by me; referee rb\'s counts met both: by its report 4701 and 754 multisets, equality met).')
rep("T22's Lemma L193 (i) (17212) as T24 quotes them, and of T24's Lemma L213 (i) (65016).",
    "T22's Lemma L193 (i) (17212) as T24 quotes them (each looked up in place at the revision: part 6), and of T24's Lemma L213 (i) (65016).")
rep('Not read: N24;', 'Not read (the state as returned; what was read since stands in the paragraph "Read at the revision" below): N24;')
rep("In the referees' folders: the names of rb's files and one line of its `rbagg.out`; no program of theirs.",
    "In the referees' folders: the names of rb's files, one line of its `rbagg.out` and five lines of its `rbcount.py` found by search (for its multiset of seventeen elements, which is not written out there); nothing of ra's folder; no program of theirs was run. *Still not opened:* N1, N24, T12 to T17, T19, the note, the limit and kpairs texts, the other role's folder with its referees' folders and reports, the folder `search`, T24's `tables24.py` and its outputs.")
rep('equal to the referee\'s numbers. **Made otherwise** in one clause:',
    'equal to the referee\'s numbers. The two places of my account (my message as returned: "it matters only from pairs of 26 elements on", "none exists below pairs of 26") are false in the same way; that message is not mine to change, and the message that goes with this revision says so. **Made otherwise** in one clause:')
rep("*Numbers that changed:* none of a numbered statement of the text as returned. New numbers: those of Statement 4's tests and of the paragraphs added to part 4.",
    "*Numbers that changed:* none of a numbered statement of the text as returned. In side sentences: the sentence on where rule D matters (as returned \"0 of 84 rows\" and \"26 elements or more\"; now 0 of 84 and 0 of 120 rows of at most 24 elements, 161 rows with pairs of at most 24, seven of them with δ below every t, three with a smaller bound: 28179404 for 41251562, 105792272 for 155267816, 212413504 for 535425536; 120812382 and 443824414 for the row (12,12,12)); the comparison of os with the texts' lists (new: the five coarser numbers, and 193890 against 248462 at 21); the ratios of U(m) to NU(m) (1.25 to 1.50). New numbers: those of Statement 4's tests and of the paragraphs added to part 4.")
assert '@@' not in d
'''
s = s.replace(old, new)
open('revise_r.py', 'w', encoding='utf-8').write(s)
print('ok')
