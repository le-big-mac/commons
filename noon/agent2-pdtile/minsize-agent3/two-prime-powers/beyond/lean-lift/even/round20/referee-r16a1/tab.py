# Referee's tables, written from the statements and the constraints of the proofs (not from the author's tables20.py).
from math import comb
from itertools import combinations_with_replacement as cwr

def parts(total, k, allowed):
    """non-increasing lists of k sizes from 'allowed' with the given total"""
    out = []
    def rec(left, kk, mx, cur):
        if kk == 0:
            if left == 0: out.append(tuple(cur))
            return
        for s in sorted(allowed, reverse=True):
            if s <= mx and s <= left - (kk - 1): rec(left - s, kk - 1, s, cur + [s])
    rec(total, k, total, [])
    return out

def kind_q(m, q, n10):
    """structures (sizes of the full group at the live level of q; R outside) for m elements, with the number of signings each allows.
    inside the group: at least one single element (sign v); a subclass of r >= 2: r = 2, 4 excluded; r odd: sum v, C(r,(r+1)/2) patterns;
    r = 6: 1; r = 8: 3; r = 10: n10.  outside: subclasses of even size with sum 0 (at most C(R,R/2) in all), or one of 7 (2), or 9 as 9 (6) or 7+2 (4)."""
    pat = {1: 1, 3: 3, 5: 10, 7: 35, 9: 126, 6: 1, 8: 3, 10: n10}
    outs = lambda R: comb(R, R // 2) if R % 2 == 0 else {7: 2, 9: 6}.get(R, 0)
    res = []
    for G in range(q, m + 1):
        R = m - G
        if outs(R) == 0: continue
        for sz in parts(G, q, set(pat)):
            if 1 not in sz: continue
            num = 2 * outs(R)
            for r in sz: num *= pat[r]
            res.append((sz, R, num))
    return res

def short(sz):
    big = [r for r in sz if r > 1]
    return "(" + ",".join(map(str, big)) + (",1^%d" % (len(sz) - len(big)) if len(sz) > len(big) else "") + ")"

for m in (18, 20):
    for q in (11, 13, 17, 19):
        if q - 1 > m - 1: continue
        for n10 in ((10, 11) if (q == 11 and m == 20) else (10,)):
            r = kind_q(m, q, n10)
            # the exclusions that the proofs make beyond the size rules: for q = 13, 17, 19 a subclass T of r with (eta|T, -v) on r+1 elements
            # must be bad at e'' whose primes are below q: all allowed r are kept as above; nothing more is excluded here.
            print("m = %d, kind %d%s: %d structures; largest %d :" % (m, q, " (a subclass of ten counted %d)" % n10 if q == 11 and m == 20 else "", len(r), max([x[2] for x in r], default=0)),
                  sorted([(short(s), R, num) for s, R, num in r], key=lambda t: -t[2]))

# the structures of 7 for twenty elements, signings outside sum 0 bad at 7^l (l the first live level), by the rules of the proof
res = []
for G in range(14, 21, 2):                      # one full group of even sizes, common sum +-2, R others with sum 0
    R = 20 - G
    for sz in parts(G, 7, {2, 4, 6, 8}):
        num = 2 * comb(R, R // 2)
        for r in sz: num *= comb(r, (r + 2) // 2)
        res.append(((sz,), R, num))
odd = {}
for G in range(7, 14):
    for sz in parts(G, 7, {1, 3, 5, 7}): odd.setdefault(G, []).append(sz)
seen = set()
for G1 in odd:
    for G2 in odd:
        R = 20 - G1 - G2
        if R < 0 or R % 2: continue
        for s1 in odd[G1]:
            for s2 in odd[G2]:
                key = tuple(sorted((s1, s2), reverse=True))
                if key in seen: continue
                seen.add(key)
                num = 2 * comb(R, R // 2)
                for r in s1 + s2: num *= comb(r, (r + 1) // 2)
                res.append((key, R, num))
res.sort(key=lambda t: -t[2])
print("twenty elements, kind 7: %d structures;" % len(res), [(" + ".join(short(s) for s in k), R, num) for k, R, num in res])
print("largest class in any of them:", max(max(max(s) for s in k) for k, R, num in res), "; largest R:", max(R for k, R, num in res))
# Lemma N20h
for s in ((4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)):
    tot = 0
    for c in (2, 4, 6, 8):                      # common sum +-c, 5c <= 20
        if 5 * c > 20 or any(c > r for r in s): continue
        num = 2
        for r in s: num *= comb(r, (r + c) // 2)
        tot += num
    print("N20h", s, ": five equal sums not 0:", tot, "; with 128:", tot + 128)
print("V18: 32 + 2 =", 32 + 2, "; U18 (II): 26 + 8 =", 26 + 8, "; E20: max(128, 22 + 6) =", max(128, 28))
