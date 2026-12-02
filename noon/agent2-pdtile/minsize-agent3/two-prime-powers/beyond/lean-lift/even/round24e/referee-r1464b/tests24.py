# Referee's tests of Statements 4 to 6 on multisets of the row (14,6,4): built families and random ones.
import sys, time, random
import cnt24
from cnt24 import row, crt, FAIL

LISTS = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]

def compositions(total, caps):
    if len(caps) == 1:
        if total <= caps[0]:
            yield (total,)
        return
    for a in range(min(total, caps[0]) + 1):
        for rest in compositions(total - a, caps[1:]):
            yield (a,) + rest

def trees(rnd, cls, npairs, K, single=0.0):
    """residues modulo 3^K of npairs pairs in the class cls modulo 3 (pairs of equal elements; with
    probability `single` the two elements of a pair get different residues)"""
    out = []
    top = 3 ** (K - 1)
    pal = [rnd.randrange(top) for _ in range(rnd.choice([1, 2, 3, 3, 4]))]
    for _ in range(npairs):
        if rnd.random() < 0.7:
            lev = rnd.randrange(K)        # differ from a palette element from this level on
            t = (rnd.choice(pal) + 3 ** lev * rnd.randrange(top)) % top
        else:
            t = rnd.randrange(top)
        t2 = t if rnd.random() >= single else (t + 3 ** rnd.randrange(K - 1) * rnd.randrange(1, 3)) % top
        out.append((cls + 3 * t, cls + 3 * t2))
    return out

def build(rnd, K, r5, r7, mod5, mod7, single=0.0):
    """r5, r7: residues modulo mod5, mod7 of the 12 pairs in the order X (7 pairs), Y (3), Z (2)"""
    n = 3 ** K * mod5 * mod7
    pr = trees(rnd, 0, 7, K, single) + trees(rnd, 1, 3, K, single) + trees(rnd, 2, 2, K, single)
    B = []
    for i, (a, b) in enumerate(pr):
        for t in (a, b):
            B.append(crt([t, r5[i], r7[i]], [3 ** K, mod5, mod7]))
    return B, n

def place(rnd, sizesX, sizesY, sizesZ):
    """class numbers 0..4 of the pairs of X, Y, Z from numbers of ELEMENTS by class (all even)"""
    def pairs(s):
        out = []
        for c, k in enumerate(s):
            out += [c] * (k // 2)
        rnd.shuffle(out)
        return out
    return pairs(sizesX), pairs(sizesY), pairs(sizesZ)

def seven(rnd, kind):
    if kind == 0:
        return [0] * 12, 1
    if kind == 1:      # A = X u Z as (4,4,2,2,2,2,2) at 7, Y anywhere
        a = [0, 0, 1, 1, 2, 3, 4, 5, 6]; rnd.shuffle(a)
        return a[:7] + [rnd.randrange(7) for _ in range(3)] + a[7:], 7
    pal = [rnd.randrange(7) for _ in range(rnd.choice([2, 3, 5, 7]))]
    return [rnd.choice(pal) for _ in range(12)], 7

def main():
    seed = int(sys.argv[1]); seconds = int(sys.argv[2]); kinds = sys.argv[3].split(",")
    rnd = random.Random(seed)
    t0 = time.time()
    stats = {}; cnt = {}; seen = {}
    def note(kind, res, B, n):
        cnt[kind] = cnt.get(kind, 0) + 1
        for key in ("out", "Sall", "IIIo", "N", "P", "Wp", "NA", "NA2", "a", "b1", "b2"):
            if key not in stats or res[key] > stats[key][0]:
                stats[key] = (res[key], n, sorted(B))
        c = res["case"].split(":")[0]
        c = c if c.startswith("A one") else ("N_5 at most 168" if res["P5"] <= 168 else "N_5 in (168, 256]")
        s = seen.setdefault(c, [0, 0, 0, 0, 0])
        s[0] += 1; s[1] = max(s[1], res["Wp"]); s[2] += (res["b1"] > 0); s[3] += (res["b2"] > 0); s[4] = max(s[4], res["NA"])
    it = 0
    # (1) the five lists, every place of Z in turn (even vectors: Z two pairs), the best place first
    plan = []
    if "lists" in kinds:
        for L in LISTS:
            vs = [z for z in compositions(4, L) if all(x % 2 == 0 for x in z)]
            for z in vs:
                plan.append((L, z))
    while time.time() - t0 < seconds:
        kind = kinds[it % len(kinds)]
        it += 1
        K = rnd.choice([2, 3])
        if kind == "lists":
            if not plan:
                kinds = [k for k in kinds if k != "lists"]
                if not kinds:
                    break
                continue
            L, z = plan.pop(0)
            sX = tuple(a - b for a, b in zip(L, z))
            # Y: in the class of the first class that holds Z, or three pairs in three classes, or anywhere
            ch = rnd.randrange(3)
            zc = [c for c in range(5) if z[c]]
            if ch == 0:
                sY = [0] * 5; sY[zc[0]] = 6
            elif ch == 1:
                cs = [c for c in range(5) if c not in zc][:3]
                sY = [0] * 5
                for c in cs:
                    sY[c] = 2
                if sum(sY) < 6:
                    sY[zc[0]] += 6 - sum(sY)
            else:
                sY = [0] * 5
                for _ in range(3):
                    sY[rnd.randrange(5)] += 2
            px, py, pz = place(rnd, sX, sY, z)
            r7, m7 = seven(rnd, rnd.choice([1, 1, 2]))
            B, n = build(rnd, K, px + py + pz, r7, 5, m7)
            res = row(B, n, "[lists %s, Z %s, Y %s]" % (L, z, tuple(sY)), verbose=True)
        elif kind == "bkinds":
            # Y three pairs in the classes 0, 1, 2; Z two pairs in the classes 3, 4; X with sizes that give (b1), (b2)
            sX = rnd.choice([(4, 4, 4, 2, 0), (2, 2, 2, 4, 4), (2, 2, 2, 2, 6), (4, 2, 2, 4, 2), (2, 2, 2, 0, 8), (4, 4, 2, 2, 2), (2, 2, 2, 6, 2), (6, 2, 2, 2, 2), (2, 4, 2, 2, 4), (4, 4, 4, 0, 2), (2, 2, 2, 8, 0)])
            px, py, pz = place(rnd, sX, (2, 2, 2, 0, 0), (0, 0, 0, 2, 2))
            r7, m7 = seven(rnd, rnd.choice([0, 1, 2]))
            B, n = build(rnd, K, px + py + pz, r7, 5, m7)
            res = row(B, n, "[bkinds X %s]" % (sX,), verbose=True)
        elif kind == "mid":
            # A with a full group of sixteen at 25 inside one class modulo 5 and two elements elsewhere, or other two-level shapes
            sh = rnd.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (2, 2, 2, 2, 2), (4, 4, 4, 4, 2), (6, 6, 2, 2, 2)])
            prs = []
            for c, k in enumerate(sh):
                prs += [5 * c] * (k // 2)          # residues modulo 25 inside the class 0 modulo 5
            while len(prs) < 9:
                prs.append(rnd.choice([1, 1, 6, 2, 11]))    # other classes modulo 5
            rnd.shuffle(prs)
            ry = [rnd.choice([0, 5, 10, 15, 20, 1, 6, 2]) for _ in range(3)]
            r7, m7 = seven(rnd, rnd.choice([0, 1, 2]))
            B, n = build(rnd, 2, prs[:7] + ry + prs[7:], r7, 25, m7)
            res = row(B, n, "[mid %s]" % (sh,), verbose=False)
        else:   # random palettes, single elements among them
            m5 = rnd.choice([5, 5, 25])
            pal = [rnd.randrange(m5) for _ in range(rnd.choice([3, 4, 5, 5, 6]))]
            r5 = [rnd.choice(pal) for _ in range(12)]
            r7, m7 = seven(rnd, rnd.choice([0, 2, 2]))
            B, n = build(rnd, K, r5, r7, m5, m7, single=rnd.choice([0.0, 0.2, 0.5]))
            if rnd.random() < 0.3:      # single elements at 5 too
                i = rnd.randrange(24)
                B[i] = crt([B[i] % (n // m5), rnd.randrange(m5)], [n // m5, m5])
            res = row(B, n, "[random]", verbose=False)
        note(kind, res, B, n)
    print("multisets of the row counted: %s; %d in all; %d s; FAILURES: %d %s" % (cnt, sum(cnt.values()), time.time() - t0, len(FAIL), FAIL[:5]))
    for key in sorted(stats):
        print("   largest %-5s met: %7d on Z_%d %s" % (key, stats[key][0], stats[key][1], stats[key][2]))
    print("   by the case of Lemma S (2) [multisets, largest W+(A), with (b1), with (b2), largest |N'(A)|]:")
    for c in sorted(seen):
        print("      %-50s %s" % (c, seen[c]))

main()
