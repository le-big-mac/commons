# m = 7: is the page's beta(7) = 7/32 attained on some odd modulus, and the least good share 9/16 on some even modulus?
# Random search on Z_105 and Z_210 (the full enumeration to n = 22 found only 13/64 and 11/16).
import sys, random, numpy as np
sys.argv = [sys.argv[0], "none"]
exec(open(__file__.replace("seven.py", "brute.py")).read())
random.seed(1)
best105 = (0, None); best210 = (0, None); n105 = 0; n210 = 0
batch = []
for t in range(4000):
    batch.append(sorted(random.randrange(105) for _ in range(6)) + [0])
A = np.array(batch); b = bad(A, 105).sum(axis=1); i = int(b.argmax()); n105 += len(A)
print("uniform random 7-element multisets on Z_105: %d tried, largest number of bad signings %d of 128 at %s" % (len(A), b[i], sorted(A[i].tolist())))
# structured: residues mod 7 all different, mod 5 of type (3,1,1,1,1), mod 3 of type (5,1,1)
def crt(a3, a5, a7):
    return next(x for x in range(105) if x % 3 == a3 and x % 5 == a5 and x % 7 == a7)
batch = []
for t in range(2000):
    r3 = [0, 0, 0, 0, 0, 1, 2]; r5 = [0, 0, 0, 1, 2, 3, 4]; random.shuffle(r3); random.shuffle(r5)
    batch.append([crt(r3[j], r5[j], j) for j in range(7)])
A = np.array(batch); b = bad(A, 105).sum(axis=1); i = int(b.argmax())
print("structured multisets on Z_105: %d tried, bad counts seen %s; an example with the most: %s (bad %d of 128 = %s)" % (len(A), sorted(set(b.tolist())), sorted(A[i].tolist()), b[i], F(int(b[i]), 128)))
ex = A[i]
for d in divisors(105): print("   bad at d=%d: %d" % (d, badat(ex[None, :], d).sum()))
# lifts to Z_210
lifts = np.array([[int(x) + 105*((s >> j) & 1) for j, x in enumerate(ex)] for s in range(128)])
b2 = bad(lifts, 210).sum(axis=1); i2 = int(b2.argmax())
print("its 128 lifts to Z_210: bad counts seen %s; a lift with the most: %s, bad %d of 128, good share %s" % (sorted(set(b2.tolist())), sorted(lifts[i2].tolist()), b2[i2], 1 - F(int(b2[i2]), 128)))
