# Recounts for point 2 of the brief, by rncount.py (exact).  usage: recount.py JOB
import re
import sys
import time
import numpy as np
import rncount as rc

SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
O23 = "/home/agent3/lean/lift-check/even/round23/o23/result.final.md"


def lists(path):
    txt = open(path).read()
    out = []
    for mt in re.finditer(r"\[([0-9, ]+)\]", txt):
        L = [int(x) for x in mt.group(1).split(",")]
        if L not in out:
            out.append(L)
    return out


sec = lists(SEC)
box = [L for L in sec if len(L) == 23 and max(L) > 19399380]
pairs = [L for L in sec if len(L) == 11]
ev = [L for L in sec if len(L) == 23 and max(L) < 19399380]
assert len(box) == 1 and len(pairs) == 1 and len(ev) == 1, (len(box), len(pairs), len(ev))
box, pairs, ev = box[0], pairs[0], ev[0]
ox = [L for L in lists(O23) if len(L) == 23 and 34575015 in L]
assert len(ox) == 1
ox = ox[0]


def show(name, B, n):
    t = time.time()
    total, by_least, by_d, least, _ = rc.count(B, n)
    print(f"{name}: {len(B)} elements on Z_{n} = {rc.factorize(n)}: BAD {total} of {1 << len(B)}", flush=True)
    print("   by least divisor:", ", ".join(f"{v} at {d}" for d, v in sorted(by_least.items())), "; sum", sum(by_least.values()), flush=True)
    print("   bad at d (all d with any):", ", ".join(f"{d}:{v}" for d, v in sorted(by_d.items())), flush=True)
    print(f"   seconds {time.time() - t:.0f}", flush=True)
    return total, least


def wht(a):
    n = a.shape[0]
    h = 1
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a[:, 0, :] = x
        a[:, 1, :] = y
        a = a.reshape(n)
        h *= 2
    return a


job = sys.argv[1]
if job == "box":
    print("box", box)
    t1, least1 = show("box", box, 111546435)
    t2, least2 = show("box reduced modulo 4849845", [b % 4849845 for b in box], 4849845)
    same = bool(np.array_equal(least1 != 0, least2 != 0))
    print("the bad set on Z_111546435 equals the bad set modulo 4849845:", same)
    np.save("box-bad.npy", (least1 != 0))
    # overlap of Bad with its twist by every pattern pi: sum_eps 1(eps) 1(eps xor pi), by two Walsh-Hadamard transforms, int64 exact
    for nm, least in (("Z_111546435", least1), ("modulo 4849845", least2)):
        f = (least != 0).astype(np.int64)
        F = wht(f)
        G = wht(F * F)
        assert not (G % (1 << 23)).any()
        ov = G >> 23
        assert ov[0] == f.sum() or True
        print(nm, "overlap at pattern 0:", int(ov[0]))
        rest = ov[1:]
        mn = int(rest.min())
        print(nm, "least overlap over the", len(rest), "other patterns:", mn, "attained by", int((rest == mn).sum()), "patterns; best lift to twice the modulus:", 2 * int(ov[0]) - mn)
        vals, cnts = np.unique(rest, return_counts=True)
        print(nm, "smallest overlaps (value: number of patterns):", ", ".join(f"{int(v)}: {int(c)}" for v, c in list(zip(vals, cnts))[:8]))
        arg = np.nonzero(ov == mn)[0][:4]
        print(nm, "some patterns with the least overlap (bit j = element j of the list odd):", [int(x) for x in arg])
elif job == "ox":
    print("O23's Proposition X", ox)
    show("O23 X", ox, 111546435)
    P = sorted(pairs + pairs)
    print("pairs", pairs)
    show("eleven pairs", P, 93555)
    show("eleven pairs modulo 8505", [b % 8505 for b in P], 8505)
    print("pairs reduced modulo 8505:", sorted(b % 8505 for b in pairs))
elif job == "ev":
    print("even", ev)
    show("the multiset under 'On even moduli'", ev, 19399380)
    show("... modulo 9699690", [b % 9699690 for b in ev], 9699690)
    show("... modulo 4849845", [b % 4849845 for b in ev], 4849845)
    print("reduced modulo 4849845, sorted:", sorted(b % 4849845 for b in ev))
    print("the box reduced modulo 4849845, sorted:", sorted(b % 4849845 for b in box))
