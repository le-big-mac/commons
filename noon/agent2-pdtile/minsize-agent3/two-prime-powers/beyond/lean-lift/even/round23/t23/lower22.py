"""Role T23: H(X) cannot hold below 7692: twenty-two elements of Z_5 with the classes (6,4,4,4,4); the exact number of
signings that do not have sum 0 and are bad at 5 (lib23)."""
import numpy as np
import lib23
D = [0] * 6 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4
A = lib23.signs(22); ix = lib23.bad_at(D, 5, A); s = A[ix].sum(axis=1, dtype=np.int16)
c = 2 * int((s != 0).sum()); assert c == 7692
print("twenty-two elements of Z_5 with the classes (6,4,4,4,4): bad at 5: %d signings, of them not of sum 0: %d (ASSERTED: 7692)" % (2 * len(ix), c))
