"""The referee's two decorations for which the hypothesis of Lemma J fails (no value at the deeper divisor for any signing).
D° as printed, b_1, b_2 its last two elements; D* = D° without b_2.  B_35 = P(v_35(D*) new at 35, of the parity of |D*|)."""
from fractions import Fraction as Fr
from kb import terms_mult
W = Fr(1, 256)
for L, deep, D in ((245, 245, [150, 70, 175, 196, 100, 210, 200, 70, 55, 5, 147, 50, 49, 100, 105, 200, 98, 200, 35, 100, 140, 140]),
                   (175, 175, [77, 77, 0, 150, 0, 100, 25, 50, 75, 126, 125, 154, 77, 28, 28])):
    Ds = D[:-1]
    for name, X in (('D* = the list without its last element', Ds), ('the whole list', D)):
        t = terms_mult(X, [35, deep])
        print(f'Z_{L}, {name} ({len(X)} elements): P(new at 35, parity of the size) = {t[35][2] / W} f_5 f_7; P(new at 35) = {t[35][0] / W} f_5 f_7; '
              f'P(new at {deep}) = {t[deep][0]}')
    from kb import signings_with_value
    for name, X in (('D°', D), ('D*', Ds)):
        try:
            E, v = signings_with_value(X, deep); print(f'   signings of {name} with a value at {deep}: {len(v)}')
        except MemoryError:
            print(f'   signings of {name} with a value at {deep}: too many to list')
