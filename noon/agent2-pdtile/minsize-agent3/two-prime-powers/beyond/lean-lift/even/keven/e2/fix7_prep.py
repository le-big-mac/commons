s = open('fix7.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep('''Among its 17 hand-built decorations of 11 to 26 elements: "The largest outside shape (1b) is the 1.092804 of 2.5" (the decoration of 2.10).''',
    '''Among its hand-built larger decorations ("17 decorations of 11 to 26 elements on Z_9, Z_105, Z_315, and the 26 elements of 2.10 on Z_382725"): "The largest outside shape (1b) is the 1.092804 of 2.5" (the decoration of 2.10).''')
rep('''No statement, constant or proof step is changed, except the hypothesis of Theorem 3 (its 2.3: the types are now named). What the changes say in short:''',
    '''No statement, constant or proof step is changed, except the hypothesis of Theorem 3 (its 2.3: the types are now named); besides that, in section 1 the credit inside the statement of Lemma 7 and in Corollary 4 (iii) is reworded, the sentence on rounding is added to the constants, and the value of the decoration of 2.10 is added to the remark "From below". What the changes say in short:''')
rep('''**No statement, constant or proof step is changed, except the hypothesis of Theorem 3 (2.3).** Of the two ways''',
    '''**No statement, constant or proof step is changed, except the hypothesis of Theorem 3 (2.3)**; in section 1 the credit inside the statement of Lemma 7 and in Corollary 4 (iii) is reworded, the sentence on rounding is added to the constants and the value of the decoration of 2.10 to the remark \\"From below\\". Of the two ways''')
rep('''and K_same(D mod 175) = 16919043/16777216 as in the report's program output.)''',
    '''and K_same(D mod 175) = 16919043/16777216, as in the referee's output `../referee-e2/rbelow.out`.)''')
open('fix7.py', 'w', encoding='utf-8').write(s); print("prepared")
