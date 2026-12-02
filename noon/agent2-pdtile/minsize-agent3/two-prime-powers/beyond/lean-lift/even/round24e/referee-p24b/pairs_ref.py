# Referee: pairs of a class C of twelve and a class K of ten on one modulus, from the definition (all signings of
# both classes, every divisor, exact), against the number of the pair's OWN case of Lemma P1210 (i), (ii), (iii) and
# of Remark 9, and against the STEPS of the proofs (asserted as inclusions of sets, not only as numbers).
import sys, time
import numpy as np
from reflib import Cls, rand_class, count_pairs, crt, O12, O10, M10, M12, B

INF = 10 ** 9
stats = {}
allc = []
steps_checked = {"i": 0, "ii": 0, "iii": 0, "R9": 0}


def m_of(s):
    if len(s) == 1:
        return 0
    m = 1
    for c in s:
        m *= B[c]
    return m


def check_pair(C, K, label=""):
    assert C.r == 12 and K.r == 10 and C.n == K.n
    sc, sk = C.split, K.split
    jc = INF if C.j is None else C.j
    jk = INF if K.j is None else K.j
    oc, ok = C.n_(C.O), K.n_(K.O)
    y, x = C.n_(C.Np), K.n_(K.Np)
    # the facts on single classes that the proofs take
    assert oc <= O12[sc] and y <= 8 and ok <= O10[sk] and x <= 2, ("class facts", label)
    assert K.n_(K.Zge) <= M10[sk], ("M10 (b)", label)
    assert C.n_(C.Zge) <= M12[sc], ("M12 (b)", label)
    assert C.n_(C.III) <= C.m, ("(P3)", label)
    for X in (C, K):
        out = X.bad & ~X.N
        assert not ((X.mask[out] & X.bit_lt) != 0).any(), ("(P1)", label)
    total, ta, tb = count_pairs(C, K)
    gc, gk = C.groups(), K.groups()
    case_i = 38 * m_of(sc) + 2 * 1078 + 252 * O12[sc]
    case_ii = 1078 * O10[sk] + 146 * M10[sk] + 2016
    if jc < jk:
        case = "i"; num = case_i
        # step: a signing of O_K outside N'(K) has all its partners in III(C), at common divisors with v > j_C
        for (m2, z2), c2 in gk.items():
            if z2 or (m2 & K.bit_prime3):
                continue
            for (m1, z1), c1 in gc.items():
                if m1 & m2:
                    assert (m1 & m2 & ~C.bit_gt) == 0, ("(i) type A step", label)
        assert ta <= (ok - x) * C.m + 1078 * x <= 38 * C.m + 2156, ("(i) type A", label)
        assert tb <= 252 * oc, ("(i) type B", label)
        steps_checked["i"] += 1
    else:
        case = "ii"; num = case_ii
        # step: a signing of O_C outside N'(C) has all its partners of sum 0 in Z_>=(K), at most M_10 of them
        for (m1, z1), c1 in gc.items():
            if z1 or (m1 & C.bit_prime3):
                continue
            np_ = 0
            for (m2, z2), c2 in gk.items():
                if z2 and (m1 & m2):
                    assert m2 & (K.bit_eq | K.bit_gt), ("(ii) type B step", label)
                    np_ += c2
            assert np_ <= M10[sk], ("(ii) partners of sum 0", label)
        assert ta <= ok * 1078, ("(ii) type A", label)
        assert tb <= (oc - y) * M10[sk] + 252 * y <= 146 * M10[sk] + 2016, ("(ii) type B", label)
        steps_checked["ii"] += 1
        if jc == jk and jc < INF:
            case = "iii"
            yy = min(8, O12[sc]); xx = min(2, O10[sk])
            num3 = O12[sc] * O10[sk] + (O12[sc] - yy) * M10[sk] + 252 * yy + (O10[sk] - xx) * M12[sc] + 924 * xx
            num = min(num, num3)
            # (a), (b), (c) apart
            a_ = b_ = c_ = 0
            for (m1, z1), c1 in gc.items():
                for (m2, z2), c2 in gk.items():
                    if m1 & m2:
                        if not z1 and not z2:
                            a_ += c1 * c2
                        elif not z1 and z2:
                            b_ += c1 * c2
                        elif z1 and not z2:
                            c_ += c1 * c2
                            if not (m2 & K.bit_prime3):
                                # eta' outside N'(K): the partner of sum 0 lies in Z_>=(C)
                                assert m1 & (C.bit_eq | C.bit_gt), ("(iii) (c) step", label)
            assert a_ + b_ + c_ == total
            assert a_ <= oc * ok and b_ <= (oc - y) * M10[sk] + 252 * y and c_ <= (ok - x) * M12[sc] + 924 * x, ("(iii) parts", label)
            steps_checked["iii"] += 1
        if jk < jc:
            # THE REFEREE'S clause (T22's proof of Lemma P1010 with the two classes exchanged; not in the text):
            # a signing of O_C outside N'(C) has all its partners in III(K), at common divisors with v > j_K;
            # pairs with eta in O_C: at most (|O_C| - y) m(K) + 292 y; pairs with eta of sum 0: at most 924 |O_K|
            ao = bo = 0
            for (m1, z1), c1 in gc.items():
                for (m2, z2), c2 in gk.items():
                    if m1 & m2:
                        if not z1:
                            ao += c1 * c2
                            if not (m1 & C.bit_prime3):
                                assert (m1 & m2 & ~K.bit_gt) == 0, ("mirror step", label)
                        elif not z2:
                            bo += c1 * c2
            assert ao + bo == total
            assert K.n_(K.III) <= K.m
            assert ao <= (oc - y) * K.m + 292 * y <= 146 * K.m + 2336, ("mirror type A", label)
            assert bo <= 924 * ok, ("mirror type B", label)
            mirror = 924 * O10[sk] + 146 * m_of(sk) + 2336
            assert total <= mirror, ("mirror", label)
            steps_checked["mirror"] = steps_checked.get("mirror", 0) + 1
            mst = stats.setdefault("the referee's clause for j_K < j_C (924 o_10 + 146 m(K) + 2336)", {"n": 0, "best": None, "near": None})
            mrec = (total, mirror, ta, tb, C.n, C.A, K.A, (C.j, sc), (K.j, sk), oc, y, ok, x, label)
            mst["n"] += 1
            if mst["best"] is None or total > mst["best"][0]:
                mst["best"] = mrec
            if mst["near"] is None or mirror - total < mst["near"][1] - mst["near"][0]:
                mst["near"] = mrec
        if sk == (6, 2, 2) and jk < jc:
            case = "ii, Remark 9"
            num = min(num, 52436)
            inIII = K.O & K.III
            assert x <= 2 and K.n_(inIII) <= 8, ("Remark 9: 2 and 8", label)
            a_cnt = K.n_(K.O & (K.Np | K.III))
            assert a_cnt <= 10
            assert C.n_(C.N) <= 932
            for (m2, z2), c2 in gk.items():
                if z2 or (m2 & K.bit_prime3) or (m2 & K.bit_gt):
                    continue
                assert (m2 & ~K.bit_eq) == 0, ("Remark 9: bad at v = j_K only", label)
                for (m1, z1), c1 in gc.items():
                    if m1 & m2:
                        assert m1 & C.bit_prime3, ("Remark 9: the partner lies in N(C)", label)
            assert ta <= 932 * (ok - a_cnt) + 1078 * a_cnt <= 38740, ("Remark 9 type A", label)
            assert total <= 52436, ("Remark 9", label)
            steps_checked["R9"] += 1
    assert total <= num <= 56816, ("THE LEMMA", label, total, num, case)
    key = case
    rec = (total, num, ta, tb, C.n, C.A, K.A, (C.j, sc), (K.j, sk), oc, y, ok, x, label)
    st = stats.setdefault(key, {"n": 0, "best": None, "near": None})
    st["n"] += 1
    if st["best"] is None or total > st["best"][0]:
        st["best"] = rec
    if st["near"] is None or num - total < st["near"][1] - st["near"][0]:
        st["near"] = rec
    return rec


def show(rec):
    total, num, ta, tb, n, A, Kk, c, k, oc, y, ok, x, label = rec
    return (f"{total} pairs (type A {ta}, type B {tb}); the number of its own case: {num}; Z_{n}; C {c} |O| {oc} |N'| {y}: "
            f"{[int(a) for a in A]}; K {k} |O| {ok} |N'| {x}: {[int(a) for a in Kk]} {label}")


def named(budget):
    T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
    N1 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
    out = []
    for n in (405, 1215):
        Kmax = 4 if n == 405 else 5
        Cs = {}
        Ks = {}
        for a in range(0, Kmax - 1):
            Cs[f"3^{a}*T12"] = [(3 ** a * t) % n for t in T12]
            Ks[f"3^{a}*N1"] = [(3 ** a * t) % n for t in N1]
        Cs["twelve equal"] = [0] * 12
        for t in range(1, Kmax + 1):
            u = 3 ** (t - 1)
            Ks[f"(6,2,2) at {t}, six equal"] = [0] * 6 + [u, u, 2 * u, 2 * u]
            Cs[f"(10,2) at {t}, ten equal"] = [0] * 10 + [u, u]
            Cs[f"(8,2,2) at {t}, eight equal"] = [0] * 8 + [u, u, 2 * u, 2 * u]
            for a in range(0, Kmax - 1):
                if t <= a:   # the ten in one class modulo 3^t
                    Cs[f"(10,2) at {t}, ten = 3^{a}*N1"] = [(3 ** a * z) % n for z in N1] + [u, u]
            for v in range(t + 1, Kmax + 1):
                w = 3 ** (v - 1)
                Ks[f"(6,2,2) at {t}, six = (2,2,2) at {v}"] = [0, 0, w, w, 2 * w, 2 * w, u, u, 2 * u, 2 * u]
                Cs[f"(8,2,2) at {t}, eight = (4,2,2) at {v}"] = [0, 0, 0, 0, w, w, 2 * w, 2 * w, u, u, 2 * u, 2 * u]
                # the same K with the five residues modulo 5 in pairs (so that N'(K) has two signings)
                base = [0, 0, w, w, 2 * w, 2 * w, u, u, 2 * u, 2 * u]
                r5 = [0, 1, 0, 1, 2, 3, 2, 4, 3, 4]
                Ks[f"(6,2,2) at {t}, six = (1,1,..) at {v}, full group (2,2,2,2,2) at 5"] = [
                    (b + (n // 5) * ((r - b) * pow(n // 5, -1, 5) % 5)) % n for b, r in zip(base, r5)]
        cc = {k: Cls(v, n) for k, v in Cs.items()}
        kk = {k: Cls(v, n) for k, v in Ks.items()}
        for kc, C in cc.items():
            for kkey, K in kk.items():
                rec = check_pair(C, K, label=f"[C = {kc}; K = {kkey}]")
                out.append(rec)
    return out


if __name__ == "__main__":
    what = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
    t0 = time.time()
    rng = np.random.default_rng(seed)
    if what == "named":
        out = named(budget)
        print(f"pairs_ref.py named: {len(out)} pairs of built classes in {time.time() - t0:.0f} seconds; no assertion failed")
        out.sort(key=lambda r: -r[0])
        print("   the twelve largest counts among the built pairs:")
        for r in out[:12]:
            print("     ", show(r))
    else:
        mods = [(4, 1)] * 2 + [(5, 1)] + [(3, 5)] * 3 + [(4, 5)] * 3 + [(3, 7)] + [(4, 7)] + [(3, 35)]
        splits12 = [s for s in O12 if len(s) > 1]
        splits10 = [s for s in O10 if len(s) > 1]
        heavy12 = [(8, 2, 2), (6, 4, 2), (10, 2), (4, 4, 4), (7, 5), (6, 6)]
        heavy10 = [(6, 2, 2), (4, 4, 2), (4, 3, 3), (7, 3), (8, 2), (5, 5)]
        cnt = 0
        while time.time() - t0 < budget:
            K3, m = mods[int(rng.integers(0, len(mods)))]
            n = 3 ** K3 * m
            sc = heavy12[int(rng.integers(0, 6))] if rng.random() < 0.6 else splits12[int(rng.integers(0, len(splits12)))]
            sk = heavy10[int(rng.integers(0, 6))] if rng.random() < 0.6 else splits10[int(rng.integers(0, len(splits10)))]
            jc = int(rng.integers(1, K3)); jk = int(rng.integers(1, K3))
            ps = float(rng.choice([0.3, 0.5, 0.7, 0.85]))
            A = rand_class(sc, jc, K3, m, rng, pstay=ps)
            Kk = rand_class(sk, jk, K3, m, rng, pstay=ps)
            u = rng.random()
            def nosplit(r):
                # r elements in one class modulo 3^K3 (no split level), with residues modulo m from a pattern
                if m % 5 == 0 and rng.random() < 0.7:
                    pat = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4] if r == 12 else [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
                    if rng.random() < 0.3:
                        pat = [int(z) for z in rng.integers(0, 5, size=r)]
                    return [crt(0, K3, (p * (m // 5)) % m, m) for p in pat]
                return [(3 ** K3 * int(z)) % n for z in rng.integers(0, max(m, 1), size=r)]
            if u < 0.06:
                A = nosplit(12)
            elif u < 0.12:
                Kk = nosplit(10)
            elif u < 0.16:
                A = nosplit(12); Kk = nosplit(10)
            C = Cls(A, n); K = Cls(Kk, n)
            check_pair(C, K)
            cnt += 1
        print(f"pairs_ref.py random: seed {seed}: {cnt} pairs of classes in {time.time() - t0:.0f} seconds; no assertion failed")
    print("   pairs whose STEPS were asserted, by case:", steps_checked)
    for key, st in sorted(stats.items()):
        print(f"   case ({key}): {st['n']} pairs; the largest count: {show(st['best'])}")
        print(f"      nearest to the number of its own case: {show(st['near'])}")
