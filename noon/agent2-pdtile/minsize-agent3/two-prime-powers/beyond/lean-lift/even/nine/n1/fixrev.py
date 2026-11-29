s = open('revise.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
rep('''    "(Tested by me for m = 9 and m = 11 only; for m = 10 the first sentence alone, in `explore10.py`, with Remark 3.3's\\n"
    "smaller number for the split (7,3). Not tested for any other m.)", 'A5 Lemma 1')''',
    '''    "(Tested by me for m = 9 and m = 11, and for m = 10 the first sentence alone, in `explore10.py`, with Remark 3.3's\\n"
    "smaller number for the split (7,3); not tested for any other m.)", 'A5 Lemma 1')''')
rep('''    "  separately (I tested their union only); Lemma 1 for m other than 9, 10, 11 and Lemma 4 for m other than 9, 11. By\\n"
    "  their reports the referees' own tests cover these, except Lemma 1 for other m (the second referee's part 4; the\\n"
    "  first referee's tests of Lemma 4 for m = 7 and 13). The proofs rest on the third text's Propositions 3 and 5,\\n"
    "  Lemmas P and G, Remarks 3.2, 3.3 and 6.1 and its values β(3), …, β(8).", '§0 readings and tests')''',
    '''    "  separately (I tested their union only); Lemma 1 for m other than 9, 10, 11 and Lemma 4 for m other than 9, 11. By\\n"
    "  their reports the referees' own tests cover the first three of these (the second referee's part 4) and Lemma 4\\n"
    "  for m = 7 and 13 (the first referee's part 4); Lemma 1 for other m, and Lemma 4 for odd m other than 7, 9, 11, 13,\\n"
    "  were tested by nobody. The proofs rest on the third text's Propositions 3 and 5, Lemmas P and G, Remarks 3.2, 3.3\\n"
    "  and 6.1 and its values β(3), …, β(8).", '§0 readings and tests')''')
rep('''"`../report-referee-n1b.md` (ten elements; \\"the second referee\\"). No statement's content and no number of the text as\\n"
"returned was changed; one statement was renamed, two sentences and one Remark were added to the claims, each marked\\n"
"where it stands.\\n\\n"''',
    '''"`../report-referee-n1b.md` (ten elements; \\"the second referee\\"). No number of the text as returned was changed and no\\n"
"statement was altered in content. Added to part 1, and marked there: in Lemma 7 the reading E_7 = ∅ when u_1, u_2 are\\n"
"not both in T; in Theorem 4 \\"at most 342\\"; the Remark to Theorem 3; before Lemma T the sentence on II and III for the\\n"
"split (m); the note on names at Lemma 8. Changed in part 1 without a mark in place: the \\"Given\\" lines of Lemma 3,\\n"
"Lemma N and Theorem 5, the notes on the scope of the tests at Lemmas 1 and 4, the names.\\n\\n"''')
open('revise.py', 'w').write(s); print('ok')
