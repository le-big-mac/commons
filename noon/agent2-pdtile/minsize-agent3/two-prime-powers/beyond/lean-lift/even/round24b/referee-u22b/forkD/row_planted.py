# (1) does my row program see a value of eta taken twice?  Referee u22a's B on Z_1785 (its report: |S| = 7202, 7200 values,
#     two of them twice), counted by MY program.  (2) the wide reading W1 of Fact T'' on a small modulus: my example under
#     (10,4,4,2,2), reduced modulo 15 (list at 5 and residues modulo 3 only).
from dlib import *
B = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49, 1715, 1394]
n3 = 1785; n = 595
assert all(b % 3 == 0 for b in B[:20]) and all(b % 3 == 1 for b in B[20:22]) and all(b % 3 == 2 for b in B[22:])
A2 = [b % n for b in B[:22]]
s = uc.summary(A2, n); info = s["info"]; exc = set(s["excl"])
bs = uc.bad_sets(B, n3, only_prime_to_3=False)
II = set(); NB = set()
for d, arr in bs.items():
    if d % 3 == 0 and d % 9 != 0: II |= set(arr.tolist())
    if d % 3 != 0: NB |= set(arr.tolist())
sig = lambda x, idx: sum(sign(x, j) for j in idx)
S = [x for x in II if x not in NB and not (sig(x, range(20)) == sig(x, (20, 21)) == sig(x, (22, 23)))]
vals = {}
for x in S:
    e = (x & ((1 << 20) - 1)) | ((~(x >> 20) & 3) << 20)
    vals.setdefault(e, []).append(x)
twice = [e for e, v in vals.items() if len(v) == 2]
print("referee u22a's B on Z_1785 by my program: list of A %s, |N'(A)| = %d, |Exc(A)| = %d; |S| = %d, values of eta %d, taken twice %d (all signs)" % (s["list5"], s["nprime"], s["exc"], 2 * len(S), 2 * len(vals), 2 * len(twice)))
for e in twice:
    assert e in exc and sign(e, 20) != sign(e, 21)
    for x in vals[e]:
        print("   a signing with that eta is bad exactly at", [d for d, arr in bs.items() if x in set(arr.tolist())])
# (2)
A = [363000, 100375, 338250, 325875, 63250, 50875, 161525, 72800, 109200, 20475, 57876, 164626, 69251, 116501, 81627, 319627, 218127, 21252, 105378, 99253, 368004, 52129]
A15 = [a % 15 for a in A]
b = uc.bad_sets(A15, 15, only_prime_to_3=False)
w = set(b[15].tolist()) - set(b[5].tolist())
print("W1 on Z_15: A = %s, classes modulo 5 %s; signings outside sum 0 bad at 15 and not at 5: %d (all signs); bad at 5 outside sum 0: %d; mask 20484 among them: %s, its sum %d" % (
    A15, sorted((len(v) for v in uc.classes(A15, 5).values()), reverse=True), 2 * len(w), 2 * len(b[5]), 20484 in w, uc.sum_of(20484, 22)))
