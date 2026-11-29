s = open('fix7.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep('from the replacements it made, in the order of the text;', 'from the replacements it made, in the order in which it made them (not everywhere the order of the text);')
rep('rep("2.1 (credits for Lemmas 1 and 2) and 2.2 (credit for Lemma 7)", "section 5, the item \\"Mine\\"",',
    'rep("2.1 (credits for Lemmas 1 and 2), 2.2 (credit for Lemma 7) and the coordinator\'s (4) (the comparison with role E1\'s text is one of the new items)", "section 5, the item \\"Mine\\", now five items",')
rep('"section 6, item 1, after its third sentence but one (\\"A referee should first decide …\\")"', '"section 6, item 1, after the sentence \\"A referee should first decide …\\""')
open('fix7.py', 'w', encoding='utf-8').write(s); print("prepared")
