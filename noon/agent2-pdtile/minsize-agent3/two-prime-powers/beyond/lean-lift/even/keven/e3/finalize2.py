a = open('result.md').read()


def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70])
    return s.replace(old, new)


a = rep(a, "\nA last round (360 s each): Z_225 from random starts", "\n  A last round (360 s each): Z_225 from random starts")
a = rep(a, "Proposition O (its\nstatement is case (iii) of Proposition R for 𝒫 = {q}, D_1 empty; I read its proof; mine is another one, by Lemma M);",
        "Proposition O (its\nstatement is Proposition R for 𝒫 = {q}, k = 1 and D_1 empty, its term at 3q being case (iii); I read its proof; mine\nis another one, by Lemma M);")
a = rep(a, "**The lemmas, signing by signing** (`tests.py`; random decorations of 2 to 8 groups of 1 or 2 elements, six tenths of\nthe residues multiplied by a prime of the modulus so that layers and classes at 0 occur):",
        "**The lemmas, signing by signing** (`tests.py`; random decorations of groups of 1 or 2 elements, 2 to 8 groups for\nLemma S, 2 to 7 for Lemma M, 2 to 4 on each side for Lemma P; six tenths of the residues (half for Lemma P)\nmultiplied by a prime of the modulus so that layers and classes at 0 occur):")
a = rep(a, "`assemble.py`, `finalize.py` with its two\ntext files (how this text was put together).", "`assemble.py`, `finalize.py` with its two\ntext files, `finalize2.py` (how this text was put together).")
open('result.md', 'w').write(a)
print('ok', len(a))
