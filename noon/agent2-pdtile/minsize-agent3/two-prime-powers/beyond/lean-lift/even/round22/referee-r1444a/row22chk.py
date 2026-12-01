# Referee's check of Lemma III14 on multisets of twenty-two elements with first split (14,4,4), all 2^22 signings,
# every divisor, from the definition (zz14lib): the set III(B) \ (F_0(B) u N'(B)), signing by signing:
# part on C in Z_{j0}(C) (computed for C by itself), sums 0 on Y and on Z; the count against 36*|Z(C)| and 20880.
# usage: row22chk.py FILE   (FILE: lines "n | b1 b2 ... b22 | label")
import sys, time
import numpy as np
from zz14lib import *

def check(B, n, label=""):
    t0 = time.time()
    j0, sizes, cs = split3(B, n)
    assert sizes == (14, 4, 4), (sizes, B)
    C = [B[i] for i in cs[0]]; Y = [B[i] for i in cs[1]]; Zc = [B[i] for i in cs[2]]
    BB = C + Y + Zc                       # positions 0..13 = C, 14..17 = Y, 18..21 = Z
    M = 1 << 22
    k3 = v3(n); n0 = n // 3 ** k3
    F0 = None
    N = np.zeros(M, dtype=bool); III = np.zeros(M, dtype=bool); II = np.zeros(M, dtype=bool); bad = np.zeros(M, dtype=bool)
    for d in divisors(n):
        mk = badmask(BB, d)
        bad |= mk
        if d == 1:
            F0 = mk.copy()
        if d % 3:
            N |= mk
        elif v3(d) == j0:
            II |= mk
        elif v3(d) > j0:
            III |= mk
        del mk
    assert int(F0.sum()) == 705432
    T = III & ~N                          # N contains F_0 (e = 1)
    nT = int(T.sum())
    idx = np.nonzero(T)[0]
    zC = zmask(C, n, j0)
    zC0 = zmask(C, n, 0)
    nz = int(zC.sum())
    pc = pieces14(C, n)
    cpart = idx & 16383
    ok_c = bool(zC[cpart].all())
    sy = np.zeros(len(idx), dtype=np.int8); sz = np.zeros(len(idx), dtype=np.int8)
    for k in range(14, 18):
        sy += (1 - 2 * ((idx >> k) & 1)).astype(np.int8)
    for k in range(18, 22):
        sz += (1 - 2 * ((idx >> k) & 1)).astype(np.int8)
    ok_s = bool((sy == 0).all() and (sz == 0).all())
    used = len(np.unique(cpart))
    # the sums on the three classes for all signings, for E
    ar = np.arange(M)
    def ssum(lo, hi):
        s = np.zeros(M, dtype=np.int8)
        for k in range(lo, hi):
            s += (1 - 2 * ((ar >> k) & 1)).astype(np.int8)
        return s
    sC = ssum(0, 14); sY = ssum(14, 18); sZ = ssum(18, 22)
    E = (sC == sY) & (sY == sZ) & (sC != 0)
    nE = int(E.sum()); nEbad = int((E & II).sum())
    Sp = II & ~F0 & ~E
    out = dict(label=label, n=n, j0=j0, bad=int(bad.sum()), outsideF0=int((bad & ~F0).sum()), E=nE, E_in_II=nEbad,
               Sprime=int(Sp.sum()), Sprime_outside_N=int((Sp & ~N).sum()), Nprime=int((N & ~F0).sum()),
               III_outside_F0_N=nT, III_outside_F0=int((III & ~F0).sum()), ZC=nz, ZC_level0=int(zC0.sum()), splitC=pc["sizes"],
               C_II=pc["II"], C_III=pc["III"], C_Nprime=pc["Np"], cap=zcap(pc["sizes"]),
               parts_in_Z=ok_c, sums0=ok_s, C_parts_used=used, thirtysix=36 * nz, secs=round(time.time() - t0, 1))
    fails = []
    if not ok_c: fails.append("a part on C outside Z(C)")
    if not ok_s: fails.append("a sum on Y or Z not 0")
    if nT > 36 * nz: fails.append("more than 36|Z(C)|")
    if nT > 20880: fails.append("more than 20880")
    if nz > zcap(pc["sizes"]): fails.append("|Z(C)| above its cap")
    if nz != int(zC0.sum()): fails.append("Z_j0(C) differs from Z_0(C)")
    if int(bad.sum()) > 836930: fails.append("MORE THAN 836930 BAD SIGNINGS")
    if int((bad & ~F0 & ~(E | Sp | T | (N & ~F0))).sum()): fails.append("cover fails")
    out["fails"] = fails
    return out

if __name__ == "__main__":
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a, b, lab = [t.strip() for t in line.split("|")]
        r = check([int(x) for x in b.split()], int(a), lab)
        print(r, flush=True)
