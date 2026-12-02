# Referee's own test of Lemma L12 on multisets of twelve elements (exact counts over all 4096 signings,
# every divisor of the modulus). Every clause of the lemma is asserted for each multiset; failures are
# recorded (not stopped at), and the largest values met are printed beside the bounds.
# usage: chk_l12.py MODE N COUNT SEED     MODE in shapes | rand | n8 | odd
import sys, random, itertools, collections
import numpy as np
from reflib import An, restrict_index, v3, signs

TAB = {
 (11,1):(0,0,0), (10,2):(84,508,508), (9,3):(126,0,192), (8,4):(48,420,468), (7,5):(144,16,224), (6,6):(84,400,484),
 (10,1,1):(92,508,0), (9,2,1):(0,508,0), (8,3,1):(78,508,0), (8,2,2):(146,508,312), (7,4,1):(70,508,0),
 (7,3,2):(98,508,112), (6,5,1):(80,508,0), (6,4,2):(144,508,264), (6,3,3):(126,508,88), (5,5,2):(96,508,128),
 (5,4,3):(140,508,96), (4,4,4):(130,508,216)}

fails = []
seen = collections.Counter()
mx = collections.defaultdict(lambda: collections.defaultdict(int))
clause_hits = collections.Counter()

def note(split, key, val):
    if val > mx[split][key]:
        mx[split][key] = val

def chk(cond, name, X, n, extra=""):
    clause_hits[name] += 1
    if not cond:
        fails.append((name, list(X), n, extra))

def check(X, n):
    a = An(X, n)
    K = a.K
    split = a.split
    seen[split] += 1
    npr = int(a.Nprime.sum())
    note(split, "n'", npr)
    chk(npr <= 8, "n' <= 8", X, n)
    jX = a.j if a.j is not None else K + 1
    for v in range(1, min(jX, K + 1)):
        al = a.alpha(v)
        note(split, "alpha below", al)
        chk(al <= 924 + npr, "alpha(v) <= 924 + n' below j_X", X, n, (v, al, npr))
    if a.j is None:
        return
    o, aII, mX = TAB[split]
    nO = int(a.Ostar.sum())
    note(split, "O*", nO)
    chk(nO <= o, "(1) |O*| <= o*", X, n, nO)
    al = a.alpha(jX)
    note(split, "alpha(j)", al)
    chk(al <= aII, "(1) alpha(j_X) <= a_II", X, n, al)
    for v in range(jX + 1, K + 1):
        al = a.alpha(v)
        note(split, "alpha above", al)
        chk(al <= mX, "(1) alpha(v) <= m_X above j_X", X, n, (v, al))
    mu = a.mu
    Os = a.Ostar
    n_at_j = int((Os & (mu == jX)).sum())
    n_above = int((Os & (mu > jX)).sum())
    note(split, "O* at j", n_at_j)
    note(split, "O* above", n_above)
    if split == (8, 2, 2):
        c8, P, Q = a.classes
        a8 = An([X[i] for i in c8], n)
        r8 = restrict_index(12, c8)
        S = a.S
        chk(n_at_j <= 114, "(2) at most 114 of O* have mu = j_X", X, n, n_at_j)
        for v in range(jX + 1, K + 1):
            lv = a.lev[v]
            opp = (S[:, P[0]] == -S[:, P[1]]) & (S[:, Q[0]] == -S[:, Q[1]])
            chk(bool((opp | ~lv).all()), "(2) bad above j_X: opposite signs on P and P'", X, n, v)
            chk(bool((a8.lev[v][r8] | ~lv).all()), "(2) bad above j_X: part on X_8 bad at level v", X, n, v)
        O8 = np.nonzero(a8.O)[0]
        if len(O8) == 0:
            chk(n_above == 0, "(2) O(X_8) empty: all of O* at mu = j_X", X, n, n_above)
            for v in range(jX + 1, K + 1):
                chk(a.alpha(v) <= 280, "(2) O(X_8) empty: alpha(v) <= 280 above j_X", X, n, (v, a.alpha(v)))
        else:
            c = collections.Counter()
            onelevel = True
            for t in O8:
                ls = [v for v in range(0, K + 1) if a8.lev[v][t]]
                if len(ls) != 1:
                    onelevel = False
                for v in ls:
                    c[v] += 1
            chk(onelevel, "(2) every signing of O(X_8) is bad at one level only", X, n)
            chk(sum(c.values()) <= 8 if onelevel else len(O8) <= 8, "(2) sum c(v) <= 8", X, n, dict(c))
            chk(len(c) <= 2, "(2) at most two levels have c(v) > 0", X, n, dict(c))
            chk(min(c) > jX, "(2) the levels of O(X_8) are above j_X", X, n, dict(c))
            note(split, "sum c", sum(c.values()))
            note(split, "levels of O(X_8)", len(c))
            a1 = min(c)
            for v in range(jX + 1, K + 1):
                k = int((Os & (mu == v)).sum())
                chk(k <= 4 * c.get(v, 0), "(2) at most 4 c(v) of O* have mu = v", X, n, (v, k, c.get(v, 0)))
                al = a.alpha(v)
                if v < a1:
                    chk(al <= 280, "(2) alpha(v) <= 280 for j_X < v < a_1", X, n, (v, al))
                else:
                    note(split, "alpha(v) - 4c(v), v >= a_1", al - 4 * c.get(v, 0))
                    chk(al <= 4 * (24 + c.get(v, 0)), "(2) alpha(v) <= 4 (24 + c(v)) for v >= a_1", X, n, (v, al, c.get(v, 0)))
    elif split == (6, 4, 2):
        c6, c4, P = a.classes
        a6 = An([X[i] for i in c6], n)
        chk(n_at_j <= 120, "(3) at most 120 of O* have mu = j_X", X, n, n_at_j)
        O6 = np.nonzero(a6.O)[0]
        j6 = a6.j if a6.j is not None else K + 1
        if len(O6) == 0:
            chk(n_above == 0, "(3) O(X_6) empty: none of O* has mu > j_X", X, n, n_above)
            v6 = None
        else:
            ls = set()
            for t in O6:
                ls |= set(v for v in range(0, K + 1) if a6.lev[v][t])
            chk(len(ls) == 1, "(3) O(X_6) has one level v_6", X, n, ls)
            v6 = min(ls)
            chk(v6 >= j6, "(3) v_6 >= j_6", X, n, (v6, j6))
            chk(n_above <= 24, "(3) at most 24 of O* have mu > j_X", X, n, n_above)
            chk(bool((mu[Os & (mu > jX)] == v6).all()), "(3) those have mu = v_6", X, n)
        for v in range(jX + 1, K + 1):
            al = a.alpha(v)
            chk(al <= 240, "(3) alpha(v) <= 240 above j_X", X, n, (v, al))
            if v6 is not None and v >= j6:
                note(split, "alpha(v), O(X_6) not empty, v >= j_6", al)
                chk(al <= 96 + (24 if v == v6 else 0), "(3) alpha(v) <= 96 + 24 [v = v_6] for v >= j_6", X, n, (v, al, v6, j6))
    elif split == (7, 5):
        c7, c5 = a.classes
        a5 = An([X[i] for i in c5], n)
        chk(n_at_j <= 16, "(4) at most 16 of O* have mu = j_X", X, n, n_at_j)
        chk(n_above <= 128, "(4) at most 128 of O* have mu > j_X", X, n, n_above)
        kindS = np.nonzero(a5.anybad & (np.abs(a5.sums) == 3))[0]
        chk(bool((np.abs(a5.sums[a5.anybad]) != 1).all()), "(Fact 5) a bad signing of five has sum +-3 or +-5", X, n)
        chk(len(kindS) <= 6, "(Fact 5) at most 6 of kind (S)", X, n, len(kindS))
        if len(kindS) > 0:
            ls = set()
            for t in kindS:
                ls |= set(v for v in range(0, K + 1) if a5.lev[v][t])
            chk(len(ls) == 1, "(Fact 5) kind (S) has one level", X, n, ls)
            l = min(ls)
            chk(l > jX, "(4) l > j_X", X, n, (l, jX))
            for v in range(jX + 1, K + 1):
                al = a.alpha(v)
                if v < l:
                    chk(al <= 56, "(4) alpha(v) <= 56 for j_X < v < l", X, n, (v, al))
                elif v == l:
                    note(split, "alpha(l)", al)
                    chk(al <= 168, "(4) alpha(l) <= 168", X, n, (v, al))
                else:
                    chk(al == 0, "(4) alpha(v) = 0 for v > l", X, n, (v, al))
            k = int((Os & (mu > jX) & (mu < l)).sum())
            note(split, "O* between j_X and l", k)
            chk(k <= 56, "(4) at most 56 of O* have j_X < mu < l", X, n, k)
            chk(int((Os & (mu > l)).sum()) == 0, "(4) none of O* has mu > l", X, n)
        else:
            for v in range(jX + 1, K + 1):
                al = a.alpha(v)
                chk(al <= 56, "(4) no kind (S): alpha(v) <= 56 above j_X", X, n, (v, al))
            chk(n_above <= 56, "(4) no kind (S): at most 56 of O* have mu > j_X", X, n, n_above)

# ---------- generators ----------
def crt(r3, q3, rm, m):
    # the residue modulo q3*m that is r3 mod q3 and rm mod m
    if m == 1:
        return r3
    inv = pow(q3, -1, m)
    return (r3 + q3 * (((rm - r3) * inv) % m)) % (q3 * m)

def shapes(m, k, memo={}):
    """all tree shapes of m elements with k levels of 3 left, as lists of residues modulo 3^k (canonical)"""
    key = (m, k)
    if key in memo:
        return memo[key]
    if m == 1 or k == 0:
        memo[key] = [tuple([0] * m)]
        return memo[key]
    out = []
    parts = []
    for a_ in range(m, 0, -1):
        for b_ in range(min(a_, m - a_), -1, -1):
            c_ = m - a_ - b_
            if c_ > b_ or c_ < 0:
                continue
            parts.append((a_, b_, c_))
    for (a_, b_, c_) in parts:
        sizes = [s for s in (a_, b_, c_) if s > 0]
        # choose shapes for each child, unordered among children of equal size
        groups = collections.Counter(sizes)
        per = []
        for s, mult in sorted(groups.items(), reverse=True):
            per.append(list(itertools.combinations_with_replacement(shapes(s, k - 1), mult)))
        for combo in itertools.product(*per):
            kids = [sh for grp in combo for sh in grp]
            res = []
            for digit, sh in enumerate(kids):
                res.extend(digit + 3 * r for r in sh)
            out.append(tuple(res))
    memo[key] = out
    return out

def rand_tree(m, k, rng, psplit=0.75):
    """random tree-shaped residues modulo 3^k for m elements"""
    if m == 1 or k == 0:
        return [0] * m
    if rng.random() > psplit:
        return [3 * r for r in rand_tree(m, k - 1, rng, psplit)]
    digs = [rng.randrange(3) for _ in range(m)] if rng.random() < 0.5 else None
    if digs is None:
        # a random composition into at most three parts
        a_ = rng.randint(1, m)
        b_ = rng.randint(0, m - a_)
        c_ = m - a_ - b_
        digs = [0] * a_ + [1] * b_ + [2] * c_
    res = []
    for d in range(3):
        cnt = digs.count(d)
        if cnt:
            res.extend(d + 3 * r for r in rand_tree(cnt, k - 1, rng, psplit))
    return res

def forced_split(sizes, k, rng, jmax=2):
    """residues modulo 3^k with the first split 'sizes' at a random level <= jmax, the classes random trees"""
    j = rng.randint(1, min(jmax, k))
    res = []
    digs = rng.sample(range(3), len(sizes))
    for d, s in zip(digs, sizes):
        sub = rand_tree(s, k - j, rng, 0.85)
        res.extend(d * 3 ** (j - 1) + 3 ** j * r for r in sub)
    return res

def main():
    mode, n, count, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    K = v3(n)
    q3 = 3 ** K
    m = n // q3
    done = 0
    if mode == "shapes":
        allsh = shapes(12, K)
        print("tree shapes of twelve elements with %d levels of 3: %d" % (K, len(allsh)))
        if count and count < len(allsh):
            allsh = rng.sample(allsh, count)
        for sh in allsh:
            check(list(sh), n)
            done += 1
    else:
        SPLITS = list(TAB.keys())
        ODD = [s for s in SPLITS if any(x % 2 for x in s) and 1 not in s] + [(8,3,1), (6,5,1), (7,4,1), (10,1,1)]
        for it in range(count):
            if mode == "rand":
                r3 = rand_tree(12, K, rng) if rng.random() < 0.5 else forced_split(rng.choice(SPLITS), K, rng)
            elif mode == "odd":
                r3 = forced_split(rng.choice(ODD), K, rng)
            elif mode == "n8":
                r3 = forced_split(rng.choice(SPLITS), K, rng, K) if rng.random() < 0.8 else rand_tree(12, K, rng)
            rng.shuffle(r3)
            if m == 1:
                X = r3
            else:
                if mode == "n8":
                    # the structure of N'(X) = 8: classes (4,2,2,2,2) modulo 5 (one full group), the rest of m from a pool
                    f5 = 5 if m % 5 == 0 else None
                    cls = [0]*4 + [1]*2 + [2]*2 + [3]*2 + [4]*2
                    rng.shuffle(cls)
                    if rng.random() < 0.3:
                        cls[rng.randrange(12)] = rng.randrange(5)
                    pool = [rng.randrange(m) for _ in range(rng.choice([1, 1, 2, 3]))]
                    rm = []
                    for c in cls:
                        base = rng.choice(pool)
                        if f5:
                            # set the residue modulo 5 to c, keep the rest of base
                            rest = m // 5
                            if rest % 5 == 0:
                                # 25 | m: residue modulo 5 is the low digit
                                base = base - (base % 5) + c
                            else:
                                base = crt(c, 5, base % rest, rest)
                        rm.append(base % m)
                else:
                    pool = [rng.randrange(m) for _ in range(rng.choice([1, 2, 3, 5, 12]))]
                    rm = [rng.choice(pool) for _ in range(12)]
                X = [crt(a_, q3, b_, m) for a_, b_ in zip(r3, rm)]
            check(X, n)
            done += 1
    print("Lemma L12, referee's test, mode %s, Z_%d, %d multisets of twelve elements, seed %d" % (mode, n, done, seed))
    print("   clause failures: %d" % len(fails))
    for f in fails[:12]:
        print("   FAIL", f)
    print("   3-split      multisets | O* met (o*) | at j_X, above | alpha(j_X) met (a_II) | alpha above met (m_X) | alpha below | n' | further")
    for s in [(12,)] + list(TAB.keys()):
        if seen[s] == 0:
            continue
        o, aII, mX = TAB.get(s, (0, 0, 0))
        d = mx[s]
        extra = {k_: v_ for k_, v_ in d.items() if k_ not in ("O*", "O* at j", "O* above", "alpha(j)", "alpha above", "alpha below", "n'")}
        print("   %-10s %8d | %4d (%3d) | %4d, %4d | %4d (%3d) | %4d (%3d) | %4d | %d | %s" % (
            s, seen[s], d["O*"], o, d["O* at j"], d["O* above"], d["alpha(j)"], aII, d["alpha above"], mX, d["alpha below"], d["n'"], extra))
    print("   clauses asserted (name: times):")
    for k_, v_ in sorted(clause_hits.items()):
        print("      %s: %d" % (k_, v_))

main()
