# Copy A of the referee: the tables of Tool 2'' (levels of 7, 11, 13, 17, 19) and of Tool 1 (level of 5) for
# twenty-one elements, written from the TEXT of O21 (its Statement 1 and the proof of Lemma B21), not from tab21.py.
import sys, ast, re
from math import comb
from functools import lru_cache

M = 21

# the numbers as the text gives them
OM5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466, 15: 924,
       16: 13006}
OMALL = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932}
N5 = {r: OM5[r + 1] // 2 for r in range(2, 16)}
NALL = {r: OMALL[r + 1] // 2 for r in range(2, 12)}
TEXT_N5 = [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503]
TEXT_NALL = [0, 3, 1, 10, 4, 35, 13, 127, 46, 466]
assert [N5[r] for r in range(2, 16)] == TEXT_N5, [N5[r] for r in range(2, 16)]
assert [NALL[r] for r in range(2, 12)] == TEXT_NALL
print("n(r) for the powers of 5, r = 2..15, = floor(omega(r+1)/2):", [N5[r] for r in range(2, 16)], "as in the text")
print("n(r) for all divisors prime to 3, r = 2..11:", [NALL[r] for r in range(2, 12)], "as in the text")


def parts(total, k, largest=None):
    """partitions of total into exactly k parts, each >= 1, non-increasing"""
    if largest is None:
        largest = total
    if k == 0:
        if total == 0:
            yield ()
        return
    for a in range(min(largest, total - (k - 1)), 0, -1):
        if a * k < total:
            break
        for rest in parts(total - a, k - 1, a):
            yield (a,) + rest


def allparts(total, largest=None):
    """all partitions of total (any number of parts)"""
    if largest is None:
        largest = total
    if total == 0:
        yield ()
        return
    for a in range(min(largest, total), 0, -1):
        for rest in allparts(total - a, a):
            yield (a,) + rest


class Level:
    def __init__(self, q, om, n, n7rule):
        self.q, self.om, self.n, self.n7rule = q, om, n, n7rule
        self.wcache = {}

    def phi(self, G):
        """phi(G) of Statement 1; None if the text gives no rule for this group"""
        if 1 in G:
            v = 2
            for r in G:
                if r >= 2:
                    if r not in self.n:
                        return None
                    v *= self.n[r]
            return v
        if not self.n7rule:
            return None
        # (N7): q = 7, the powers of 5, no single element
        c = sum(1 for r in G if r == 2)
        if c == 0:
            assert G == (3,) * 7, G
            return 2 * 3 ** 7 + 2
        w = 1
        for r in G:
            if r >= 3:
                w *= self.om[r + 2] // 2
        if 3 in G:
            return 2 * w
        return 2 * w + 2 ** c * w

    def W(self, R):
        if R in self.wcache:
            return self.wcache[R]
        if R == 0:
            return 1
        best = 0
        # all R elements in subclasses of groups that are not full
        for p in allparts(R):
            v = 1
            for u in p:
                v *= self.om[u]
            best = max(best, v)
        # one further full group G1 and the rest again in any way
        for g in range(self.q, R + 1):
            for G1 in parts(g, self.q):
                f = self.phi(G1)
                assert f is not None, (self.q, G1)
                best = max(best, f * self.W(R - g))
        self.wcache[R] = best
        return best

    def table(self):
        out = {}
        for g in range(self.q, M + 1):
            for G in parts(g, self.q):
                f = self.phi(G)
                assert f is not None, (self.q, G)
                out[(G, M - g)] = f * self.W(M - g)
        return out


def top(d, k):
    return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]


res = {}
L7 = Level(7, OM5, N5, True)
t7 = L7.table()
res[7] = t7
print("W(R) at a level of 7, R = 0..14:", [L7.W(R) for R in range(0, 15)])
print("level of 7, all structures:", len(t7), "; nonzero:", sum(1 for v in t7.values() if v))
print("level of 7, from the top:", top(t7, 12))
ns = {k: v for k, v in t7.items() if 1 not in k[0]}
print("level of 7, full groups WITHOUT a single element: structures", len(ns), "; from the top:", top(ns, 12))
print("  the largest without a single element with R > 0:", top({k: v for k, v in ns.items() if k[1] > 0}, 5))
ws = {k: v for k, v in t7.items() if 1 in k[0]}
print("level of 7, with a single element, from the top:", top(ws, 6))
vals = sorted(set(t7.values()), reverse=True)
print("the five largest different numbers at 7:", vals[:5])
assert vals[:5] == [13006, 10398, 9320, 8890, 8388]
assert [k for k, v in t7.items() if v == 13006] == [((15, 1, 1, 1, 1, 1, 1), 0)]
assert [k for k, v in t7.items() if v == 10398] == [((13, 3, 1, 1, 1, 1, 1), 0)]
assert [k for k, v in t7.items() if v == 9320] == [((11, 5, 1, 1, 1, 1, 1), 0)]
assert top(ns, 2) == [(((5, 4, 4, 2, 2, 2, 2), 0), 5400), (((3, 3, 3, 3, 3, 3, 3), 0), 4376)]
four = [((9, 2, 2, 2, 2, 2, 2), 0), ((7, 4, 2, 2, 2, 2, 2), 0), ((7, 2, 2, 2, 2, 2, 2), 2), ((2, 2, 2, 2, 2, 2, 2), 7)]
add = [384, 384, 256, 256]
print("Lemma L21's four structures: first level, added, sum:", [(k, t7[k], a, t7[k] + a) for k, a in zip(four, add)])
assert [t7[k] for k in four] == [2310, 3400, 1320, 780]
assert [t7[k] + a for k, a in zip(four, add)] == [2694, 3784, 1576, 1036]
# what a second full group does: both orders
print("  ((1^7); 14):", t7[((1,) * 7, 14)], " phi((2^7)) =", L7.phi((2,) * 7), " phi((1^7)) =", L7.phi((1,) * 7),
      " W(7) =", L7.W(7), " W(14) =", L7.W(14))
# is W(14) reached by one subclass of fourteen, and what is the best with a further full group in it
bestfull = 0
for g in range(7, 15):
    for G1 in parts(g, 7):
        bestfull = max(bestfull, L7.phi(G1) * L7.W(14 - g))
print("  W(14): the best with a further full group among the fourteen:", bestfull, "; one subclass of fourteen:", OM5[14])

for q in (11, 13, 17, 19):
    L = Level(q, OMALL, NALL, False)
    t = L.table()
    res[q] = t
    print("level of %d, structures %d, from the top:" % (q, len(t)), top(t, 5))
assert sorted(set(res[11].values()), reverse=True)[:4] == [932, 762, 700, 630]
assert max(res[13].values()) == 254 and max(res[17].values()) == 20 and max(res[19].values()) == 6


# Tool 1 (T18's, as the proof of (B5) uses it): full groups G_1..G_k at one level of 5 (each with sizes of one parity),
# R other elements: sum over (s_1..s_k) of the products of C(r, (r+s_j)/2), times C(R, R/2) for even R, 0 for odd R.
def sgroup(G):
    """dict s -> number of patterns on the full group G with common sum s; empty if sizes of both parities"""
    if len({r % 2 for r in G}) != 1:
        return {}
    mn = min(G)
    d = {}
    for s in range(-mn, mn + 1):
        if (s - mn) % 2 == 0:
            v = 1
            for r in G:
                v *= comb(r, (r + s) // 2)
            d[s] = v
    return d


shapes5 = []
for g in range(5, M + 1):
    for G in parts(g, 5):
        shapes5.append(G)
t5 = {}


def rec5(start, chosen, left):
    # chosen: tuple of full groups (non-increasing order of index)
    if chosen:
        R = left
        if R % 2 == 0:
            tot = 1
            for G in chosen:
                tot *= sum(sgroup(G).values())
            t5[(tuple(chosen), R)] = tot * comb(R, R // 2)
        else:
            t5[(tuple(chosen), R)] = 0
    for i in range(start, len(shapes5)):
        G = shapes5[i]
        if sum(G) <= left:
            rec5(i, chosen + [G], left - sum(G))


rec5(0, [], M)
res[5] = t5
print("level of 5 (Tool 1), structures %d, from the top:" % len(t5), top(t5, 8))
v5 = sorted(set(t5.values()), reverse=True)
assert v5[:4] == [48620, 38610, 34320, 32340], v5[:6]
assert [k for k, v in t5.items() if v == 48620] == [(((17, 1, 1, 1, 1),), 0)]
print("the sum 48620 + 13006 + 932 + 254 + 20 + 6 =", 48620 + 13006 + 932 + 254 + 20 + 6)
assert max(t5.values()) + max(t7.values()) + sum(max(res[q].values()) for q in (11, 13, 17, 19)) == 62838

# compare with a table file (the author's tab21.out, or T21's): every (structure, number) in its lists
for path in sys.argv[1:]:
    diffs = 0
    seen = 0
    for line in open(path):
        m = re.match(r"twenty-one, (pure powers of 5|level of (\d+))([^:]*): (\[.*\])\s*$", line)
        if not m:
            continue
        q = 5 if m.group(1).startswith("pure") else int(m.group(2))
        lst = ast.literal_eval(m.group(4))
        for item in lst:
            key, val = item[0], item[1]
            if q == 5:
                key = (tuple(tuple(g) for g in key[0]), key[1])
            else:
                key = (tuple(key[0]), key[1])
            seen += 1
            mine = res[q].get(key)
            if mine != val:
                diffs += 1
                print("  DIFFERS in %s: level of %d, %s: there %s, mine %s (%s)" % (path, q, key, val, mine, m.group(3).strip()))
    print("compared with %s: %d numbers by structure read there, %d differ" % (path, seen, diffs))
