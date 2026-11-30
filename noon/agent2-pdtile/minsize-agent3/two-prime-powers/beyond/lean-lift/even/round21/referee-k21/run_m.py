# Referee's test of K21's statements against exact counts.  usage: run_m.py SEED SECONDS MODE
# MODE: rand (any structure), top (the structures of Theorem 2 / Proposition T3), k1 (few single elements of 11),
# nd (S_3, S_5, S_7 not pairwise disjoint, aimed at Proposition 5).
# For every multiset: the exact sets by divisor (cnt.py), sorted into W, Z_q, rest; the predicted sets (desc.py);
# then the assertions listed at the end of the output.
import sys, time, random, itertools
from math import prod
import numpy as np
import cnt, desc, tab

seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rnd = random.Random(seed)
sg = cnt.Signs(21)
STRUCT = {q: tab.structures(q) for q in (11, 13, 17, 19)}
TOP = {11: [(10, (11,), ())], 13: [(12, (9,), ())], 17: [(16, (5,), ()), (15, (3, 3), ())],
       19: [(18, (3,), ()), (19, (), (2,))]}
# mode mid (added after the first four runs): the structures at which some F_q(P) is not empty
MID = {q: [r[4] for r in tab.loose(q) if r[0] > 0] for q in (11, 13, 17, 19)} if mode == "mid" else None


def crt(res, mods):
    n = prod(mods)
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n


def pick_sets():
    idx = list(range(21))
    rnd.shuffle(idx)
    if mode == "nd" or (mode != "top" and rnd.random() < 0.25) or (mode == "top" and rnd.random() < 0.1):
        kind = rnd.choice(["57", "57", "57", "37", "35", "any"])
        S3 = idx[0:2]
        if kind == "57":
            S5 = idx[2:6]
            k = rnd.randint(1, 4)
            S7 = S5[:k] + idx[6:12 - k]
        elif kind == "37":
            S5 = idx[2:6]
            k = rnd.randint(1, 2)
            S7 = S3[:k] + idx[6:12 - k]
        elif kind == "35":
            k = rnd.randint(1, 2)
            S5 = S3[:k] + idx[2:6 - k]
            S7 = rnd.sample(range(21), 6)
        else:
            S5 = rnd.sample(range(21), 4)
            S7 = rnd.sample(range(21), 6)
        return S3, S5, S7
    return idx[0:2], idx[2:6], idx[6:12]


def build():
    S = dict(zip((3, 5, 7), pick_sets()))
    mods, cols = [], []
    for p in (3, 5, 7):
        ip = rnd.choice([1, 1, 1, 2])
        e = ip + (1 if rnd.random() < 0.15 else 0)
        base = rnd.randrange(p ** (ip - 1))
        digs = list(range(p))
        rnd.shuffle(digs)
        col = []
        for b in range(21):
            dg = digs[1 + S[p].index(b)] if b in S[p] else digs[0]
            deep = rnd.randrange(p) if e > ip else 0
            col.append(base + p ** (ip - 1) * dg + p ** ip * deep)
        mods.append(p ** e)
        cols.append(col)
    for q in (11, 13, 17, 19):
        r = rnd.random()
        absent = {"rand": 0.12, "top": 0.06, "k1": 0.3 if q != 11 else 0.0, "nd": 0.05, "mid": 0.1}[mode]
        if r < absent:
            continue
        if mode in ("top", "nd") and rnd.random() < 0.85:
            k, T, U = rnd.choice(TOP[q]) if rnd.random() < 0.9 else TOP[q][0]
        elif mode == "k1" and q == 11:
            k, T, U = rnd.choice([s for s in STRUCT[11] if s[0] <= 3])
        elif mode == "mid":
            k, T, U = rnd.choice(MID[q])
        else:
            k, T, U = rnd.choice(STRUCT[q])
        a = 2 if U else rnd.choice([1, 1, 2])
        e = a + (1 if (q == 11 and rnd.random() < 0.35) else 0)
        # order of the elements: blocks S_3, S_5, S_7 kept together or not
        blocks = []
        used = set()
        want = [3, 5, 7]
        rnd.shuffle(want)
        if mode in ("top", "nd") and rnd.random() < 0.8:
            want = [3, 5, 7] if rnd.random() < 0.7 else [3, 7, 5]
        for p in want:
            if mode in ("top", "nd"):
                pr = (0.9 if p in (3, 5) else (0.6 if mode == "nd" else 0.25)) if q in (11, 13) else 0.25
            else:
                pr = 0.6
            if rnd.random() < pr:
                blk = [b for b in S[p] if b not in used]
                blocks.append(blk)
                used.update(blk)
        rest = [b for b in range(21) if b not in used]
        rnd.shuffle(rest)
        if (mode in ("top", "nd") and q in (11, 13)) or rnd.random() < 0.5:
            order = [b for blk in blocks for b in blk] + rest
        else:
            pos = sorted(rnd.sample(range(len(rest) + 1), len(blocks)))
            order = []
            j = 0
            for i in range(len(rest) + 1):
                while j < len(blocks) and pos[j] == i:
                    order += blocks[j]
                    j += 1
                if i < len(rest):
                    order.append(rest[i])
        pieces = list(T)
        if mode == "mid":
            # explicit: each of S_3, S_5, S_7 (what is left of it) is put whole into a piece with room, or left alone
            allp = list(T) + list(U)
            mem = [[] for _ in allp]
            assigned = set()
            ps = [3, 5, 7]
            rnd.shuffle(ps)
            for p in ps:
                if rnd.random() < 0.8:
                    blk = [b for b in S[p] if b not in assigned]
                    cands = [i for i, size in enumerate(allp) if size - len(mem[i]) >= len(blk)]
                    if cands and blk:
                        i = rnd.choice(cands)
                        mem[i] += blk
                        assigned.update(blk)
            restm = [b for b in range(21) if b not in assigned]
            rnd.shuffle(restm)
            for i, size in enumerate(allp):
                need = size - len(mem[i])
                mem[i] += restm[:need]
                restm = restm[need:]
            assert len(restm) == k
            order = [b for i in range(len(T)) for b in mem[i]]
            mid_sing = restm
            mid_outs = [b for i in range(len(T), len(allp)) for b in mem[i]]
        elif not (mode in ("top", "nd")):
            rnd.shuffle(pieces)
        col = [None] * 21
        digs = list(range(q))
        rnd.shuffle(digs)
        g0 = rnd.randrange(q)
        at = 0
        dnum = 0
        eleven = None
        for size in pieces:
            members = order[at:at + size]
            at += size
            for b in members:
                col[b] = (g0, digs[dnum])
            if size == 11:
                eleven = members
            dnum += 1
        # the outside elements, then the single elements, or the other way round
        tail = order[at:]
        if mode == "mid":
            sing, outs = mid_sing, mid_outs
        elif rnd.random() < 0.5:
            rnd.shuffle(tail)
            sing, outs = (tail[:k], tail[k:]) if rnd.random() < 0.5 else (tail[sum(U):], tail[:sum(U)])
        elif rnd.random() < 0.5:
            sing, outs = tail[:k], tail[k:]
        else:
            outs, sing = tail[:sum(U)], tail[sum(U):]
        for b in sing:
            col[b] = (g0, digs[dnum])
            dnum += 1
        assert dnum == q
        o = 0
        firsts = [x for x in range(q) if x != g0]
        usedpairs = set()
        for size in U:
            while True:
                pr = (rnd.choice(firsts[:3]), rnd.randrange(q))
                if pr not in usedpairs:
                    usedpairs.add(pr)
                    break
            for b in outs[o:o + size]:
                col[b] = pr
            o += size
        vals = []
        deepdig = list(range(q))
        rnd.shuffle(deepdig)
        two = eleven is not None and e > a and rnd.random() < 0.6
        for b in range(21):
            f, s = col[b]
            x = s if a == 1 else f + q * s
            if e > a:
                if two and b in eleven:
                    x += q ** a * deepdig[eleven.index(b)]
                else:
                    x += q ** a * rnd.choice(deepdig[:2])
            vals.append(x)
        mods.append(q ** e)
        cols.append(vals)
    if mode == "rand" and rnd.random() < 0.1:
        mods.append(23)
        cols.append([rnd.randrange(23) for _ in range(21)])
    n = prod(mods)
    B = [crt([c[b] for c in cols], mods) for b in range(21)]
    return B, n


t0 = time.time()
stats = dict(multisets=0, notM=0, disjoint=0, notdisjoint=0, divisors=0, two11=0, later11_checked=0,
             k1=0, k2=0, outside11=0, upiece1=0, c248462=0, formula=0, t3=0, other=0, with23=0, rest_nonempty=0)
maxnd = 0
maxother = 0
maxz = {11: 0, 13: 0, 17: 0, 19: 0}
maxz_nd = {11: 0, 13: 0, 17: 0, 19: 0}
by_t3 = {}
structs_met = set()
pairs_met = {}
counts_top = {}
while time.time() - t0 < secs:
    B, n = build()
    if len(cnt.divisors(n)) > 300:
        continue
    st = desc.Setting(B, n)
    if not st.ok:
        stats["notM"] += 1
        continue
    stats["multisets"] += 1
    stats["divisors"] += len(cnt.divisors(n)) - 1
    stats["with23"] += n % 23 == 0
    W, Z, rest, per, later11 = desc.exact_sets(sg, B, n)
    bad = W | rest
    for q in Z:
        bad |= Z[q]
    count = 2 * int(bad.sum())
    # --- Proposition M1
    pw = desc.predicted_W(sg, st)
    predW = pw[3] | pw[5] | pw[7] | pw[357]
    assert np.array_equal(W, predW), ("M1", B, n)
    assert [2 * int(pw[p].sum()) for p in (3, 5, 7)] == [184756, 48620, 12870], ("M1 sizes", B, n)
    assert 2 * int(pw[357].sum()) == (924 if st.disjoint else 0), ("M1 E357", B, n)
    assert 2 * int(predW.sum()) == 246246 + (924 if st.disjoint else 0), ("M1 disjoint", B, n)
    # --- Proposition M2 (a), (b), (c through the sizes), M3 (a)
    zsize = {}
    predall = predW.copy()
    for q in (11, 13, 17, 19):
        pz = desc.predicted_Z(sg, st, q)
        u = np.zeros(sg.N, dtype=bool)
        tot = 0
        for P, m in pz.items():
            sz = int(m.sum())
            if len(P) in (1, 3):
                assert sz == 0, ("M2 (b): one or three primes", B, n, q, P)
            if sz:
                pairs_met[(q, P)] = pairs_met.get((q, P), 0) + 1
            tot += sz
            u |= m
        assert np.array_equal(Z[q], u), ("M2 (b)", B, n, q)
        assert tot == int(u.sum()), ("M3 (a): disjoint", B, n, q)
        zsize[q] = 2 * int(u.sum())
        predall |= u
        d = st.q[q]
        if d is not None:
            structs_met.add((q, st.struct(q)))
            if 1 in d["usizes"]:
                stats["upiece1"] += 1
                assert zsize[q] == 0, ("U-piece of one element", B, n, q)
    assert np.array_equal(bad, predall), ("M2 (a)", B, n)
    stats["rest_nonempty"] += bool(rest.any())
    d11 = st.q[11]
    if d11 is not None:
        if len(d11["levels"]) == 2:
            stats["two11"] += 1
            assert later11 == 0, ("A3", B, n)
        stats["k1"] += len(d11["singles"]) == 1
        stats["k2"] += len(d11["singles"]) == 2
        stats["outside11"] += len(d11["G"]) < 21
        if len(d11["singles"]) == 1:
            assert zsize[11] == 0, ("one single element of 11: Z_11 empty", B, n)
    # --- Lemma Z21
    s11, s13, s17, s19 = (st.struct(q) for q in (11, 13, 17, 19))
    in11 = d11 is not None and s11 == ((11,) + (1,) * 10, ())
    T11 = set(d11["T"][0]) if in11 else None
    d13 = st.q[13]
    in13 = d13 is not None and s13 == ((9,) + (1,) * 12, ())
    T13 = set(d13["T"][0]) if in13 else None
    S3, S5, S7 = (set(st.S[p]) for p in (3, 5, 7))
    v = in11 and S3 <= T11 and S5 <= T11
    vi = in13 and S3 <= T13 and S5 <= T13
    assert zsize[17] <= 20 and (zsize[17] == 20) == (s17 == ((5,) + (1,) * 16, ())), ("Z17", B, n)
    assert (zsize[17] == 18) == (s17 == ((3, 3) + (1,) * 15, ())), ("Z17 18", B, n)
    assert zsize[17] in (20, 18) or zsize[17] <= 12, ("Z17 12", B, n)
    assert (zsize[19] == 6) == (s19 == ((3,) + (1,) * 18, ())), ("Z19", B, n)
    assert (zsize[19] == 4) == (s19 == ((1,) * 19, (2,))), ("Z19 4", B, n)
    assert zsize[19] in (6, 4, 0), ("Z19 0", B, n)
    assert zsize[11] <= 1020 and zsize[13] <= 278, ("Z0", B, n)
    for q in maxz:
        maxz[q] = max(maxz[q], zsize[q])
    if st.disjoint:
        stats["disjoint"] += 1
        assert zsize[11] <= 994 and (zsize[11] == 994) == bool(v) and (v or zsize[11] <= 944), ("Z11", B, n)
        assert zsize[13] <= 272 and (zsize[13] == 272) == bool(vi) and (vi or zsize[13] <= 258), ("Z13", B, n)
    else:
        stats["notdisjoint"] += 1
        for q in maxz_nd:
            maxz_nd[q] = max(maxz_nd[q], zsize[q])
    # --- Theorem 1, Proposition 4 (upper bounds), Proposition 5
    assert count <= 248462, ("REFUTATION: more than 248462", B, n, count)
    Pi = [q for q in (11, 13, 17, 19) if n % q == 0]
    tq = {11: 994, 13: 272, 17: 20, 19: 6}
    if st.disjoint:
        assert count <= 247170 + sum(tq[q] for q in Pi), ("Theorem 1 by primes", B, n, count)
    else:
        assert count <= 247556, ("Proposition 5: more than 247556", B, n, count)
        maxnd = max(maxnd, count)
        lq = {11: 1020, 13: 278, 17: 20, 19: 6}
        assert count <= 246246 + sum(lq[q] for q in Pi), ("Theorem 1, not disjoint, by primes", B, n, count)
    assert count <= 247170 + sum(tq[q] for q in Pi), ("Proposition 4", B, n, count)
    # --- Theorem 2, Proposition T3
    vii = s17 == ((5,) + (1,) * 16, ())
    viii = s19 == ((3,) + (1,) * 18, ())
    d17 = 0 if vii else (1 if s17 == ((3, 3) + (1,) * 15, ()) else None)
    d19 = 0 if viii else (1 if s19 == ((1,) * 19, (2,)) else None)
    applies = st.disjoint and v and vi and d17 is not None and d19 is not None
    if st.disjoint and v and vi:
        c = len(T11 & T13) - 6
        assert 0 <= c <= 3
    if applies:
        Y19 = set(st.q[19]["T"][0]) if d19 == 0 else set(st.q[19]["U"][0])
        cp = len((Y19 & T11) - S3 - S5)
        want = 248462 - 2 * d17 - 2 * d19 - c * (c + 1) - 2 * cp
        assert count == want, ("T3 (1) / Theorem 2 formula", B, n, count, want, (d17, d19, c, cp))
        stats["t3"] += 1
        by_t3[(d17, d19, c, cp)] = by_t3.get((d17, d19, c, cp), 0) + 1
        if d17 == 0 and d19 == 0:
            stats["formula"] += 1
        ten = d17 == 0 and d19 == 0 and c == 0 and cp == 0
    else:
        assert count <= 248456, ("T3 (2): more than 248456", B, n, count)
        stats["other"] += 1
        maxother = max(maxother, count)
        ten = False
    assert (count == 248462) == ten, ("Theorem 2", B, n, count)
    stats["c248462"] += count == 248462
    if count >= 248440:
        counts_top[count] = counts_top.get(count, 0) + 1
el = time.time() - t0
print(f"seed {seed}, mode {mode}, {el:.0f} s: multisets in the setting M: {stats['multisets']} (built outside it and skipped: "
      f"{stats['notM']}); S_3, S_5, S_7 pairwise disjoint: {stats['disjoint']}, not: {stats['notdisjoint']}; "
      f"divisors gone through: {stats['divisors']}; moduli with 23: {stats['with23']}")
print(f"  11: two live levels: {stats['two11']} (no signing bad at any divisor with the second level: ASSERTED); one single "
      f"element in the full group: {stats['k1']} (Z_11 empty: ASSERTED); two: {stats['k2']}; elements outside the full "
      f"group of 11: {stats['outside11']}; a U-piece of one element (Z_q empty: ASSERTED): {stats['upiece1']} cases")
print(f"  ASSERTED in every one: exact W = predicted W, sizes 184756, 48620, 12870, 924; exact Z_q = union of the admissible "
      f"F_q(P; v, e) for q = 11, 13, 17, 19 (all eight P tried; one or three primes empty); the admissible sets disjoint; "
      f"Bad = W u Z_11 u Z_13 u Z_17 u Z_19 (multisets with a signing bad at a divisor outside W and the Z_q: "
      f"{stats['rest_nonempty']}, all inside the union)")
print(f"  different (prime, structure) met: {len(structs_met)}; nonempty F_q(pair) by (q, pair): {sorted(pairs_met.items())}")
print(f"  ASSERTED: Lemma Z21 (Z11), (Z13) with equality cases and second values 944, 258 (pairwise disjoint); (Z17): 20, 18 "
      f"exactly at their structures, otherwise <= 12; (Z19): 6, 4 exactly at theirs, otherwise 0; (Z0): 1020, 278; "
      f"largest |Z_q| met: {maxz}; when not disjoint: {maxz_nd}")
print(f"  ASSERTED: count <= 248462; = 248462 exactly when (iv) to (x): {stats['c248462']} times; Proposition 4's upper bound "
      f"by the primes present; not disjoint: count <= 247556 (largest met: {maxnd})")
print(f"  ASSERTED: Proposition T3 (1): {stats['t3']} multisets, by (d17, d19, c, c'): {sorted(by_t3.items())}; of them with "
      f"(vii), (viii) (Theorem 2's formula): {stats['formula']}; T3 (2): every other multiset <= 248456: {stats['other']} "
      f"multisets, the largest met {maxother}")
print(f"  counts from 248440 up: {sorted(counts_top.items())}")
