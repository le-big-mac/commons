# Referee: Lemma S (2) on multisets A of eighteen elements alone (moduli prime to 3), with every kind of Z:
# N'(A) = signings outside sum 0 bad at some divisor > 1; the clauses of T18's Lemma N18 (b), (c), (d) as the text reads
# them, and W+(A) <= the number of the case, for many sets Z of four elements of A.
import sys, time, random
import numpy as np
import cnt24
from cnt24 import bad_idx, divisors, sums_table, crt

LISTS = {(4, 4, 4, 4, 2): (512, 8192, 32, 8864, 544), (6, 4, 4, 2, 2): (480, 8352, 32, 9024, 512), (6, 6, 2, 2, 2): (450, 7830, 32, 8502, 482),
         (8, 4, 2, 2, 2): (448, 7840, 32, 8512, 480), (10, 2, 2, 2, 2): (420, 7332, 64, 8676, 484)}
W1 = np.array([7, 16, 21, 16, 7])
S18 = sums_table(18)
FAIL = []
def check(c, msg):
    if not c:
        FAIL.append(msg); print("*** FAILED:", msg)

def sub25(rnd, size, kind):
    """residues 0..4 (the digit at 25) of the elements of one class modulo 5"""
    if kind == "same":
        return [0] * size
    if kind == "pairs" and size == 10:
        return [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    if kind == "six" and size == 10:
        return [0, 0, 0, 0, 0, 0, 1, 2, 3, 4]
    return [rnd.randrange(rnd.choice([2, 3, 5])) for _ in range(size)]

def seven(rnd, kind, n, special=None):
    if kind == 0:
        return [0] * n
    if kind == 1:
        a = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    elif kind == 2:
        a = [0] * 6 + [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    elif kind == 3:
        a = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6] + [rnd.randrange(7), rnd.randrange(7)]
    else:
        pal = [rnd.randrange(7) for _ in range(rnd.choice([2, 3, 7]))]
        return [rnd.choice(pal) for _ in range(n)]
    rnd.shuffle(a)
    return a

def main():
    seed = int(sys.argv[1]); seconds = int(sys.argv[2])
    rnd = random.Random(seed); t0 = time.time()
    stat = {}; nA = 0; nZ = 0
    while time.time() - t0 < seconds:
        fam = rnd.choice(["list", "list", "list", "ten", "tprime", "mid", "rand"])
        r5 = []; r25 = []
        if fam in ("list", "ten", "tprime"):
            L = (10, 2, 2, 2, 2) if fam != "list" else rnd.choice(list(LISTS))
            for c, s in enumerate(L):
                kind = rnd.choice(["same", "same", "rand"]) if fam == "list" else ("pairs" if fam == "ten" else "six")
                if s != 10 and fam != "list":
                    kind = "same"
                r5 += [c] * s; r25 += sub25(rnd, s, kind)
        elif fam == "mid":
            sh = rnd.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (2, 2, 2, 2, 2), (4, 4, 4, 4), (6, 6, 4), (5, 3, 3, 3, 3), (3, 3, 3, 3, 3), (9, 1, 1, 1, 1), (7, 3, 3, 1, 1), (5, 5, 3, 3, 1)])
            for c, s in enumerate(sh):
                r5 += [0] * s; r25 += [c] * s
            while len(r5) < 18:
                c = rnd.choice([1, 1, 2, 3]); k = rnd.choice([1, 2, 2])
                k = min(k, 18 - len(r5))
                r5 += [c] * k; r25 += [rnd.randrange(5)] * k if rnd.random() < 0.5 else [rnd.randrange(5) for _ in range(k)]
        else:
            pal = [rnd.randrange(25) for _ in range(rnd.choice([3, 5, 6, 8]))]
            xs = [rnd.choice(pal) for _ in range(18)]
            r5 = [x % 5 for x in xs]; r25 = [x // 5 for x in xs]
        m7 = 7
        if fam == "tprime":
            # the six of the class of ten in six classes modulo 7, its four single elements in the seventh
            r7 = [0] * 18
            idx10 = [i for i in range(18) if r5[i] == 0]
            for t, i in enumerate(idx10):
                r7[i] = t if t < 6 else 6
            cls7 = {c: rnd.randrange(7) for c in range(1, 5)}       # each class of two: two elements congruent modulo 7
            for i in range(18):
                if r5[i] != 0:
                    r7[i] = cls7[r5[i]]
        else:
            r7 = seven(rnd, rnd.choice([0, 1, 1, 2, 3, 4]), 18)
        n = 25 * m7
        A = [crt([a + 5 * b, c], [25, 7]) for a, b, c in zip(r5, r25, r7)]
        N = np.zeros(1 << 18, dtype=bool)
        pure = {}
        for d in divisors(n):
            if d == 1:
                continue
            a = np.zeros(1 << 18, dtype=bool); a[bad_idx(A, d)] = True
            N |= a
            if d in (5, 25):
                pure[d] = a & (S18 != 0)
        Np = N & (S18 != 0)
        iA = np.flatnonzero(Np)
        nN = len(iA)
        P5 = pure[5] | pure[25]; nP5 = int(P5.sum())
        check(nN <= 544, "N' > 544")
        if nP5 <= 168:
            case = "at most 168"; wb = 9576
            check(nN <= 456, "N18 (c)")
        elif nP5 <= 256:
            case = "(168, 256]"; wb = 6048
            check(nN <= 288, "N18 (d): %d %s" % (nN, A))
        else:
            q = 5 if pure[5].any() else 25
            lst = tuple(sorted((sum(1 for b in A if b % q == r) for r in set(b % q for b in A)), reverse=True))
            check(lst in LISTS and len(set(b % (q // 5) for b in A)) == 1, "more than 256 but list %s" % (lst,))
            c5, w5, oth, wb, nb = LISTS[lst]
            others = int((Np & ~pure[q]).sum())
            check(int(pure[q].sum()) == c5 and others <= oth and nN <= nb, "list %s: %d at the level, %d others, N' %d" % (lst, int(pure[q].sum()), others, nN))
            case = "%s" % (lst,)
            st = stat.setdefault(case + " others", [0])
            st[0] = max(st[0], others)
        # sets Z
        zs = [rnd.sample(range(18), 4) for _ in range(12)]
        byc = {}
        for i in range(18):
            byc.setdefault(r5[i], []).append(i)
        for c in byc:
            if len(byc[c]) >= 4:
                zs.append(byc[c][:4]); zs.append(rnd.sample(byc[c], 4))
        best = 0
        for Zs in zs:
            pc = np.zeros(len(iA), dtype=np.int64)
            for z in Zs:
                pc += (iA >> z) & 1
            Wp = int(W1[pc].sum())
            check(Wp <= wb, "W+ = %d > %d in case %s; A %s Z %s" % (Wp, wb, case, A, Zs))
            best = max(best, Wp); nZ += 1
        s = stat.setdefault(case, [0, 0, 0])
        s[0] += 1; s[1] = max(s[1], best); s[2] = max(s[2], nN)
        nA += 1
    print("multisets of eighteen elements: %d; sets Z: %d; %d s; FAILURES: %d %s" % (nA, nZ, time.time() - t0, len(FAIL), FAIL[:3]))
    for c in sorted(stat):
        print("   %-28s %s" % (c, stat[c]))

main()
