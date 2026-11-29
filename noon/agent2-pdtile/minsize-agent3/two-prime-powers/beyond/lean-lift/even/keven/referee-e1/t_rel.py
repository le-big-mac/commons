# Referee's test of Lemma 3a: ALL integer vectors a on Z_m with sum |a_y| <= 1 + kc + kb in the kernel of a -> sum a_y eta^y,
# by meeting in the middle.  Every nonzero a can be translated and negated so that a_0 >= 1; then a = e_0 + c - b with
# c, b nonnegative combinations of signed unit vectors (no y with both signs), of kc and kb units at most.  A random linear
# hash (64 bits, linear over the integers modulo 2^64) of the exact coordinates modulo Phi_m finds the candidates;
# every candidate is then reduced and classified, and the ones that are not 0 and not +-(coset of prime order) are
# evaluated exactly.   usage: t_rel.py m kc kb
import sys, time
import numpy as np
from ev import powtable, primes_of

def multisets(m, k, H):
    """all reduced multisets of at most k signed units (index y: +e_y, index m+y: -e_y); returns hash, idx (255*... padded with -1)"""
    U = 2*m
    hs = [np.zeros(1, dtype=np.uint64)]; ix = [np.full((1, k), -1, dtype=np.int16)]; last = [np.array([-1])]
    for s in range(1, k+1):
        ph, pi, pl = hs[-1], ix[-1], last[-1]
        nj = np.searchsorted(pl, np.arange(U), side='right')     # entries with last <= j form a prefix
        tot = int(nj.sum())
        nh = np.empty(tot, dtype=np.uint64); ni = np.empty((tot, k), dtype=np.int16); nl = np.empty(tot, dtype=np.int16)
        keep = np.ones(tot, dtype=bool); pos = 0
        for j in range(U):
            n = int(nj[j])
            nh[pos:pos+n] = ph[:n] + H[j]; ni[pos:pos+n] = pi[:n]; ni[pos:pos+n, s-1] = j; nl[pos:pos+n] = j
            if j >= m and s > 1: keep[pos:pos+n] = ~(pi[:n, :s-1] == j - m).any(axis=1)
            pos += n
        hs.append(nh[keep]); ix.append(ni[keep]); last.append(nl[keep])
    return np.concatenate(hs), np.concatenate(ix)

def main(m, kc, kb):
    t0 = time.time()
    rng = np.random.default_rng(12345 + m)
    T = powtable(m).astype(np.int64)                      # exact coordinates of eta^y
    R = rng.integers(0, 2**63, size=T.shape[1], dtype=np.int64).astype(np.uint64)
    Hp = (T.astype(np.uint64) * R).sum(axis=1, dtype=np.uint64)   # wraps modulo 2^64: linear
    H = np.concatenate([Hp, (~Hp) + np.uint64(1)])
    hb, ib = multisets(m, kb, H)
    order = np.argsort(hb, kind='stable'); hbs = hb[order]
    if kc == kb: hc, ic = hb, ib
    else: hc, ic = multisets(m, kc, H)
    print("m = %d: c with at most %d units: %d; b with at most %d units: %d  (%.0f s)" % (m, kc, len(hc), kb, len(hb), time.time()-t0), flush=True)
    ps = primes_of(m)
    ind = {p: np.array([[1 if (y - c) % (m//p) == 0 else 0 for y in range(m)] for c in range(m//p)], dtype=np.int8) for p in ps}
    stats = {'candidate pairs': 0, 'reduce to 0': 0, 'other, exact value not 0 (hash only)': 0, 'FAIL': 0}
    for p in ps: stats['+- coset of order %d' % p] = 0
    found = set(); CH = 2_000_000
    for a0 in range(0, len(hc), CH):
        left = hc[a0:a0+CH] + H[0]
        lo = np.searchsorted(hbs, left, side='left'); hi = np.searchsorted(hbs, left, side='right')
        cnt = hi - lo; sel = np.nonzero(cnt)[0]
        if len(sel) == 0: continue
        ci = np.repeat(sel, cnt[sel]) + a0
        off = np.concatenate([np.arange(lo[s], hi[s]) for s in sel]) if len(sel) < 5_000_000 else None
        bi = order[off]
        for z0 in range(0, len(ci), 200_000):
            cc = ic[ci[z0:z0+200_000]]; bb = ib[bi[z0:z0+200_000]]; n = len(cc)
            A = np.zeros((n, m), dtype=np.int16); A[:, 0] = 1
            rows = np.arange(n)
            for col in range(cc.shape[1]):
                j = cc[:, col]; ok = j >= 0
                np.add.at(A, (rows[ok], j[ok] % m), np.where(j[ok] < m, 1, -1))
            for col in range(bb.shape[1]):
                j = bb[:, col]; ok = j >= 0
                np.add.at(A, (rows[ok], j[ok] % m), np.where(j[ok] < m, -1, 1))
            stats['candidate pairs'] += n
            nz = np.abs(A).sum(axis=1)
            zero = nz == 0; stats['reduce to 0'] += int(zero.sum())
            done = zero.copy()
            for p in ps:
                cand = (~done) & (nz == p) & (np.abs(A).max(axis=1) == 1) & (np.abs(A.sum(axis=1)) == p)
                if cand.any():
                    idx = np.nonzero(cand)[0]
                    y0 = np.argmax(np.abs(A[idx]), axis=1) % (m//p)
                    good = (np.abs(A[idx]) == ind[p][y0]).all(axis=1)
                    stats['+- coset of order %d' % p] += int(good.sum())
                    for i in idx[good]: found.add((p, int(y0[list(idx).index(i)]) if False else int(np.argmax(np.abs(A[i])) % (m//p)), int(np.sign(A[i].sum()))))
                    done[idx[good]] = True
            rest = np.nonzero(~done)[0]
            if len(rest):
                ex = (A[rest].astype(np.int64) @ T)
                isrel = (ex == 0).all(axis=1)
                stats['other, exact value not 0 (hash only)'] += int((~isrel).sum())
                if isrel.any():
                    stats['FAIL'] += int(isrel.sum())
                    print("COUNTEREXAMPLE to Lemma 3a, m = %d:" % m, A[rest[isrel][0]].tolist(), flush=True)
    print("m = %d, every a with a_0 >= 1 and norm <= %d:" % (m, 1 + kc + kb), stats)
    print("   distinct relations met (prime, coset, sign): %d  %s   (%.0f s)" % (len(found), sorted(found)[:12], time.time()-t0), flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
