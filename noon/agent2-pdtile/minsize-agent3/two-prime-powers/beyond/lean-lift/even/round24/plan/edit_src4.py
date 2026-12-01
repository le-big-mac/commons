"""Plan for twenty-four elements: fourth list of replacements in plan24.src.md (each old text must stand exactly once).
usage: edit_src4.py"""
R = [
("P1210 needs for a class of twelve what T22's Lemma M10 has for ten; P166 and P148 need T16's and T14's tables by 3-split.",
 "P1210 needs for a class of twelve what T22's Lemma M10 has for ten; P166 and P148 need T16's and T14's tables by 3-split. Where the old proofs change: the signings of N′ of a class have no level, and T22's P1010 counted the two of a class of ten \"with every partner\"; here the larger classes have up to 136, 34 and 8 of them (sixteen, fourteen, twelve), which with every partner are 136·22 = 2992, 34·78 = 2652 and 8·292 + 2·1078 = 4492 pairs [by hand]: more than at twenty-two (2·292), small against the room that the three lemmas have."),
("`edit_src.py`, `edit_src2.py`, `edit_src3.py` and `finish.py` changed after it was written).",
 "`edit_src.py`, `edit_src2.py`, `edit_src3.py`, `edit_src4.py` and `finish.py` changed after it was written)."),
]
s = open('plan24.src.md').read()
for old, new in R:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open('plan24.src.md', 'w').write(s)
print('%d replacements made' % len(R))
