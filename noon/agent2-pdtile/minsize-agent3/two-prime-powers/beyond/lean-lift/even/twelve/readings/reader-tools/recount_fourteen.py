"""Reader of round 31: one more count that the brief did not ask for.  The fourteen-element multiset of T12's part 7 on
Z_135, counted from the definition with the reader's own counter (recount_even_moduli.py: integers only, with a
floating cross-check), and its relation to the ten elements on Z_45 of section 30."""
from recount_even_moduli import count
B14 = [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110]
c = count(B14, 135, 'FOURTEEN')
print('   4038:', c == 4038, '; of', 2 ** 14, '; 2019/8192:', c * 8192 == 2019 * 16384)
A = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
ten = sorted(b for b in B14 if b not in (55, 110))
print('the ten single elements:', ten)
print('3A modulo 135:', sorted(3 * a % 135 for a in A))
for u in range(1, 135):
    if u % 3 and u % 5:
        for t in range(135):
            if sorted((u * 3 * a + t) % 135 for a in A) == ten:
                print('   the ten are %d * (3A) + %d modulo 135' % (u, t))
print('ten elements A on Z_45:'); count(A, 45, 'TEN', per_divisor=False)
print('the picture had for fourteen: 1005/4096 = %d/16384' % (1005 * 4))
