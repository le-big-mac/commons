"""Reader: the multiset of the box reduced modulo 4849845/q (q = 19, 17, 13, 11) and modulo 105: exact counts (section 37's
numbers by modulus are T21's Proposition 3; attained, by that proposition, by the reduced multiset)."""
from exactn import count
L = 4849845
BOX = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930,
       1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
for name, n, want in (('prime to 19', L // 19, 248456), ('prime to 17', L // 17, 248442), ('prime to 13', L // 13, 248190),
                      ('prime to 11', L // 11, 247468), ('prime to all four', 105, 247170)):
    c, first, bad = count([b % n for b in BOX], n)
    print('%s: the multiset of the box modulo %d: exact count %d; the section has %d: %s' % (name, n, c, want, 'EQUAL' if c == want else 'DIFFERENT'))
