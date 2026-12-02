# Referee b: the nine other multisets of the table of part 2 (f), cut from their texts by me, counted by my counter;
# the pieces; and X_W for the two multisets with 219190.
import re, json, math
import numpy as np
import refb_core as rc
EV = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return " ".join(open(p, encoding="utf-8").read().split())
J = flat(EV + "roundj/j20/result.as-returned.md")
# the table of part 2 (f): rows "| head, ... (from) | modulus | (split) | bad | outside | pieces |"
rows = re.findall(r"\| \**(\d+), (\d+), (\d+), … \(([^|]*?)\)\** \| (\d+) \| \(([\d,]+)\) \| \**(\d+)\** \| (\d+) \| ([^|]*?) \|", J)
print("rows of the table of part 2 (f) parsed:", len(rows))
SRC = {"T20, Remark III": "round20/t20/result.final.md", "R866": "round20/r866/result.final.md", "R884, Remark O2": "round20/r884/result.final.md",
       "R1064, Remark L": "round20/r1064/result.final.md", "R884, Remark X": "round20/r884/result.final.md", "the second brief": "round20/brief-rows20-COMMON.md",
       "the box": "roundj/brief-j-COMMON.md"}
def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3; k += 1
    return k
done = 0
for a, b, c, frm, n, split, bad, outside, pieces in rows:
    n = int(n); bad = int(bad); outside = int(outside)
    key = [k for k in SRC if frm.startswith(k)]
    if frm.startswith("the first brief"):
        src = "round20/r16a/result.final.md"       # the same list stands in R16a's final text
    else:
        assert len(key) == 1, frm
        src = SRC[key[0]]
    f = flat(EV + src)
    hits = set(re.findall(r"\[(%s, %s, %s(?:, \d+){17})\]" % (a, b, c), f))
    assert len(hits) == 1, (frm, len(hits))
    lst = hits.pop()
    B = [int(x) for x in lst.split(", ")]
    i = f.index("[" + lst + "]")
    after = f[i + len(lst) + 2: i + len(lst) + 40]
    mod_after = re.match(r" on Z_(\d+)", after)
    out, masks, anybad, sum0 = rc.summary(B, n, floatcheck=False)
    N = 1 << 20
    (sp, j0) = out["first_split"]
    idx = np.arange(N, dtype=np.int64)
    cls = {}
    for t, x in enumerate(B):
        cls.setdefault(x % 3 ** j0, []).append(t)
    parts = sorted(cls.values(), key=len, reverse=True)
    sums = []
    for cl in parts:
        s = np.zeros(N, dtype=np.int64)
        for t in cl:
            s += 1 - 2 * ((idx >> t) & 1)
        sums.append(s)
    II = np.zeros(N, bool); III = np.zeros(N, bool); Nn = np.zeros(N, bool)
    for d, mk in masks.items():
        k = v3(d)
        if k == 0: Nn |= mk
        elif k == j0: II |= mk
        elif k > j0: III |= mk
    o = ~sum0
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    E = eq & o; Sp = II & o & ~eq; Np = Nn & o
    mine = "%d, %d, %d, %d" % (int(E.sum()), int(Sp.sum()), int((III & o).sum()), int(Np.sum()))
    unc = int((anybad & o & ~(Np | II | III)).sum())
    ok = (out["bad"] == bad and out["outside"] == outside and ",".join(str(x) for x in sp) == split and pieces.strip().startswith(mine))
    print("%s | cut from %s%s | Z_%d | split %s | bad %d (text %d) | outside %d (text %d) | pieces mine: %s ; text: %s | E in II: %s | outside N', II, III: %d | %s" %
          (frm[:38], src, "" if mod_after is None else " ('on Z_%s' after the list)" % mod_after.group(1), n, sp, out["bad"], bad, out["outside"], outside, mine, pieces.strip(),
           int((E & ~II).sum()) == 0, unc, "AGREES" if ok else "DIFFERS"))
    assert ok and unc == 0 and int((E & ~II).sum()) == 0
    if mod_after is not None:
        assert int(mod_after.group(1)) == n
    done += 1
    if out["bad"] == 219190:
        Cidx = parts[0]
        W = III & o & ~Np
        w = np.flatnonzero(W)
        key = np.zeros(len(w), dtype=np.int64)
        for r, t in enumerate(Cidx):
            key |= ((w >> t) & 1) << r
        print("      X_W (signings of the class of sixteen that some signing of W restricts to): %d; |W| = %d" % (len(np.unique(key)), len(w)))
print("multisets counted: %d; ASSERTED for each: bad, outside, first split and the four pieces as in the text's table" % done)
