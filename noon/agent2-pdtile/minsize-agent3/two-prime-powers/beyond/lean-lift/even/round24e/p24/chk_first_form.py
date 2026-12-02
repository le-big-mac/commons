"""P24: the first form of lists24p.py (with which the run t-p166-1 was made) took, for a 3-split with a
class of odd size, min(m, 2 o) as the bound for |III(C)| where the final form takes m, the product of the b's.
This check asserts that the two are the same number for every 3-split of sixteen, fourteen and twelve elements, so
that the case numbers of that run are the case numbers of the final form."""
import lists24p as L
n = 0
for o in (L.o16, L.o14, L.o12):
    for sp in o:
        if len(sp) > 1 and any(r % 2 for r in sp):
            assert L.mprod(sp) <= 2 * o[sp], (sp, L.mprod(sp), o[sp]); n += 1
print('chk_first_form.py: for each of the %d 3-splits of sixteen, fourteen, twelve elements with a class of odd size, m <= 2 o (asserted): min(m, 2 o) = m' % n)
