# A small LLL and nearest-plane solver in floating point (numpy only), for closest-vector problems of some 33 dimensions.
import numpy as np
def gso(B):
    n = B.shape[0]; Bs = np.zeros_like(B); mu = np.zeros((n, n)); nrm = np.zeros(n)
    for i in range(n):
        v = B[i].copy()
        for j in range(i):
            mu[i, j] = (B[i] @ Bs[j]) / nrm[j]; v -= mu[i, j] * Bs[j]
        Bs[i] = v; nrm[i] = v @ v
    return Bs, mu, nrm
def lll(B, delta=0.99):
    """B: rows are basis vectors (float). Returns the reduced basis and the unimodular U with reduced = U @ B (U integer-valued floats)."""
    B = B.astype(float).copy(); n = B.shape[0]; U = np.eye(n); Bs, mu, nrm = gso(B); k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = np.rint(mu[k, j])
            if q != 0:
                B[k] -= q * B[j]; U[k] -= q * U[j]; mu[k, :j] -= q * mu[j, :j]; mu[k, j] -= q
        if nrm[k] >= (delta - mu[k, k - 1] ** 2) * nrm[k - 1]: k += 1
        else:
            B[[k, k - 1]] = B[[k - 1, k]]; U[[k, k - 1]] = U[[k - 1, k]]; Bs, mu, nrm = gso(B); k = max(k - 1, 1)
    return B, U
def babai(Bred, t):
    """nearest plane: integer coefficients c with c @ Bred near t"""
    Bs, mu, nrm = gso(Bred); n = Bred.shape[0]; c = np.zeros(n); r = t.astype(float).copy()
    for i in range(n - 1, -1, -1):
        ci = np.rint((r @ Bs[i]) / nrm[i]); c[i] = ci; r -= ci * Bred[i]
    return c, r
