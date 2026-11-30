# Second look: assertions of R16b's Fact K, Lemma I6 and the eighteen-element core of its Lemma S20+ (0+), (b2+), on one multiset of eighteen elements.
import rc, chk

_new = chk.new18

def new18k():
    st = _new()
    st.update({'K: signings with a top-live divisor prime to 15': 0, 'K kinds and sums': {}, 'I6: signings of Exc (each has a minimal divisor with 5)': 0,
               'no live level of 5: multisets': 0, "no live level of 5: max N'": 0, '(4,4,4,4,2): multisets': 0, "(4,4,4,4,2): max N'": 0,
               "(4,4,4,4,2): max N' with E_x not empty": 0, '(4,4,4,3,3): multisets': 0, '(4,4,4,3,3): max Exc': 0, "(4,4,4,3,3): max N'": 0,
               "(4,4,4,3,3): max N' when a signing is bad at a top-live multiple of 5": 0})
    return st

_orig = chk.check18

def check18k(B, n, st):
    out = _orig(B, n, st)
    ds, cl = chk.classes(B, n)
    l5 = rc.live_levels(B, n, 5); og = rc.one_full_group(B, n, 5)
    tl = {}
    def TL(e):
        if e not in tl: tl[e] = rc.top_live(B, n, e)
        return tl[e]
    nprime = exc = e15 = ex = five = 0
    for Dall, s, cnt in cl:
        D = [d for d in Dall if d > 1 and d % 3 != 0]
        if s == 0 or not D: continue
        nprime += cnt
        K = [d for d in D if d % 5 != 0 and TL(d)]
        for e in K:                                          # Fact K: the forms and the sums by kind
            f = rc.factor(e); q = max(f)
            assert q in (7, 11, 13), ("K kinds", B, n, s, D)
            if q == 7: assert set(f) == {7} and abs(s) == 14, ("K 7", B, n, s, D)
            if q == 11: assert set(f) == {7, 11} and abs(s) in (4, 18) and rc.live_levels(B, n, 11) == [f[11]], ("K 11", B, n, s, D)
            if q == 13: assert set(f) == {7, 13} and abs(s) == 6, ("K 13", B, n, s, D)
            key = (q, abs(s)); st['K kinds and sums'][key] = st['K kinds and sums'].get(key, 0) + cnt
        for a in K:                                          # Fact K: the chain
            for b in K: assert a % b == 0 or b % a == 0, ("K chain", B, n, s, D)
        if K: st['K: signings with a top-live divisor prime to 15'] += cnt
        if any(d % 5 != 0 for d in D): e15 += cnt
        if any(max(rc.factor(e)) >= 11 for e in K): ex += cnt
        if any(d % 5 == 0 and TL(d) for d in D): five += cnt
        Mi = chk.minimal(D)
        assert all(TL(e) for e in Mi), ("minimal divisors have their top levels live", B, n, s, D)
        if len(Mi) >= 2:
            exc += cnt
            assert any(e % 5 == 0 for e in Mi), ("Lemma I6", B, n, s, D)
            st['I6: signings of Exc (each has a minimal divisor with 5)'] += cnt
    if not l5:                                               # Lemma I6, second sentence
        assert exc == 0 and nprime == e15 and nprime <= 32, ("Lemma I6, no live level of 5", B, n, exc, nprime, e15)
        st['no live level of 5: multisets'] += 1; st["no live level of 5: max N'"] = max(st["no live level of 5: max N'"], nprime)
    if og and og[1] == (4, 4, 4, 4, 2):                      # Lemma S20+ (0+), what it says of A alone
        assert exc == 0 and nprime <= 544 and (ex == 0 or nprime <= 520), ("S20+ (0+)", B, n, exc, nprime, ex)
        st['(4,4,4,4,2): multisets'] += 1; st["(4,4,4,4,2): max N'"] = max(st["(4,4,4,4,2): max N'"], nprime)
        if ex: st["(4,4,4,4,2): max N' with E_x not empty"] = max(st["(4,4,4,4,2): max N' with E_x not empty"], nprime)
    if og and og[1] == (4, 4, 4, 3, 3):                      # Lemma S20+ (b2+), what it says of A alone; and the referee's 32
        assert exc <= 2 and nprime <= 34, ("S20+ (b2+)", B, n, exc, nprime)
        assert nprime <= 32 and (five == 0 or nprime <= 2), ("V18' / the referee's 32", B, n, exc, nprime, five)
        st['(4,4,4,3,3): multisets'] += 1; st['(4,4,4,3,3): max Exc'] = max(st['(4,4,4,3,3): max Exc'], exc)
        st["(4,4,4,3,3): max N'"] = max(st["(4,4,4,3,3): max N'"], nprime)
        if five: st["(4,4,4,3,3): max N' when a signing is bad at a top-live multiple of 5"] = max(st["(4,4,4,3,3): max N' when a signing is bad at a top-live multiple of 5"], nprime)
    return out
