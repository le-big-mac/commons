# Copy B: the two built multisets of both.py counted again with T18's library (another representation of Z[zeta_d]).
import lib18_copy as L
B = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
A = B[2:]
for X in (B, A):
    print(len(X), "elements on Z_1001: bad signings in all and by the least divisor (T18's library):", L.count(X, 1001, detail=True))
    print("   classes modulo 7, 11, 13:", L.classes(X, 7), L.classes(X, 11), L.classes(X, 13))
