# Reads no download. Arithmetic on the weight formula read off the classification of minimal vanishing sums
# whose relative order divides 2pq (two odd primes p < q): a mixed sum with |I| = a, |J| = b has
# (q - b) * a + b * (p - a) terms.  Prints the least odd weight over 1 <= a <= p-1, 1 <= b <= q-1 and compares it
# with p + q + min(p, q) - 4, and with the exponent (p + q - 4) + (min(p, q) - 2) of the statement searched for.
def w(p, q, a, b):
    return (q - b) * a + b * (p - a)


primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
ok = True
for i, p in enumerate(primes):
    for q in primes[i + 1 :]:
        odd = [(w(p, q, a, b), a, b) for a in range(1, p) for b in range(1, q) if w(p, q, a, b) % 2 == 1]
        even = [(w(p, q, a, b), a, b) for a in range(1, p) for b in range(1, q) if w(p, q, a, b) % 2 == 0]
        lo = min(odd)
        le = min(even)
        pred = p + q + min(p, q) - 4
        expo = (p + q - 4) + (min(p, q) - 2)
        if lo[0] != pred or le[0] != p + q - 2:
            ok = False
        if q <= 13:
            print("p=%2d q=%2d least odd weight %3d at (a,b)=%s  formula %3d  exponent+2 %3d | least even %3d (p+q-2=%d)"
                  % (p, q, lo[0], lo[1:], pred, expo + 2, le[0], p + q - 2))
print("all pairs agree with p+q+min(p,q)-4 (odd) and p+q-2 (even):", ok)
