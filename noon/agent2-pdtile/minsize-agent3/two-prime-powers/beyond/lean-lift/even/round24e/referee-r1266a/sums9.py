# Second look, referee r1266a: the sums of Lemma S1266 (b'), Lemma S1266+ (c), (d) and Theorem R1266+, list by list,
# written from the statements (not from the author's chk1266.py or ff1266.py).
# N24's thirteen numbers are typed from the table of Lemma N24 (b) in round-n24/n24/result.final.md.
import itertools
from math import comb

E, III = 392480, 64096
NB = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
      (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096,
      (10,8,2,2,2): 26696}
NB_without = dict(NB); NB_without.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126})
assert len(NB) == 13 and all(sum(s) == 24 and all(x % 2 == 0 for x in s) for s in NB)
NOTHEAVY = 24868          # N24 (c); H24's Statement 6 has 17440
nA = {(4,4,4,4,2): 544, (6,4,4,2,2): 512, (6,6,2,2,2): 482, (8,4,2,2,2): 480, (10,2,2,2,2): 484}
pure = {L: 2 * comb(L[0], L[0] // 2 + 1) * comb(L[1], L[1] // 2 + 1) * comb(L[2], L[2] // 2 + 1) * comb(L[3], L[3] // 2 + 1) * comb(L[4], L[4] // 2 + 1) for L in nA}
print("five equal sums +-2, by list:", pure, "; x_A by subtraction:", {L: nA[L] - pure[L] for L in nA})
assert [pure[L] for L in nA] == [512, 480, 450, 448, 420] and [nA[L] - pure[L] for L in nA] == [32, 32, 32, 32, 64]
xA = {L: nA[L] - pure[L] for L in nA}

# (b')
print("(b'): neither large:", 28 * 456, "; one large, by its list:", {L: 24 * 456 + 4 * nA[L] for L in nA})
assert 28 * 456 == 12768 and [24 * 456 + 4 * nA[L] for L in nA] == [13120, 12992, 12872, 12864, 12880]
# S1266+ (c), (d)
n66, n84 = 72 + 254 + 26 + 8, 254 + 26 + 8
print("S1266+ (c):", n66, n84, "; (d):", 20 * n66 + 4 * 544 + 4 * n66, 20 * n84 + 4 * 544 + 4 * n84, "; neither large:", 28 * n66, 28 * n84,
      "; 24*511 + 4*544 =", 24 * 511 + 4 * 544, "<= 14450:", 24 * 511 + 4 * 544 <= 14450)
assert (n66, n84) == (360, 288) and 24 * n66 + 4 * 544 == 10816 and 24 * n84 + 4 * 544 == 9088 and 28 * n66 == 10080 and 28 * n84 == 8064

# the list of Lemma S1266 (c): both unions large; FF by the formula of the statement
def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)
def FF(kX, kY, kZ):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(5):
                prod *= sum(p(kX[c], s) * p(kY[c], s - 2 * u) * p(kZ[c], s - 2 * u2) for s in range(-kX[c], kX[c] + 1))
                if prod == 0:
                    break
            tot += prod
    return tot
def comps(total, parts=5):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in comps(total - x, parts - 1):
            yield (x,) + rest
largeset = {}
for L in nA:
    for perm in set(itertools.permutations(L)):
        largeset[perm] = L
kYs = list(comps(6))
best = {}      # sorted list s -> (largest bound for S', largest FF)
ntri = 0
for kX in comps(12):
    okY = [kY for kY in kYs if tuple(a + b for a, b in zip(kX, kY)) in largeset]
    for kY in okY:
        LY = largeset[tuple(a + b for a, b in zip(kX, kY))]
        for kZ in okY:
            LZ = largeset[tuple(a + b for a, b in zip(kX, kZ))]
            ntri += 1
            ff = FF(kX, kY, kZ)
            bound = ff + 20 * (xA[LY] + xA[LZ]) + 4 * (nA[LY] + nA[LZ])
            s = tuple(sorted((a + b + c for a, b, c in zip(kX, kY, kZ)), reverse=True))
            b0 = best.get(s, (0, 0))
            best[s] = (max(b0[0], bound), max(b0[1], ff))
print("triples of vectors with both unions large:", ntri, "; lists s:", len(best))
both = {s: best[s][0] for s in best}
print("both large, the bound for |S'| by heavy list:", {s: both.get(s) for s in NB})
print("largest FF under the two top lists:", best[(6,6,4,4,4)][1], best[(8,4,4,4,4)][1], "; largest bound for |S'| of all:", max(both.values()))
assert both[(6,6,4,4,4)] == 7680 and both[(8,4,4,4,4)] == 7680 and both[(10,4,4,4,2)] == 9344 and max(both.values()) == 13072
m41 = max(both[s] + (NB[s] if s in NB else 17440) for s in both)
m41w = max(both[s] + (NB_without[s] if s in NB else 17440) for s in both)
print("largest |S'| + |N'(B)| with both large:", m41, "; without N24's two propositions:", m41w)
assert m41 == 41128 and m41w == 41160

# Theorem R1266+, list by list: the largest sum over the cases (neither large / one large by its list / both large)
def Sbound(s, plus):
    cases = {}
    top = {(6,6,4,4,4): n66, (8,4,4,4,4): n84}
    if plus and s in top:
        n = top[s]
        cases["neither large"] = 28 * n
        for L in nA:
            cases["one large %s" % (L,)] = 24 * n + 4 * nA[L]
    else:
        cases["neither large"] = 28 * 456
        for L in nA:
            cases["one large %s" % (L,)] = 24 * 456 + 4 * nA[L]
    if s in both:
        cases["both large"] = both[s]
    return cases
print("list | Theorem R1266 (ii) | with Lemma S1266+ | the largest sum of another case (with S1266+)")
tot_old, tot_new, second = {}, {}, {}
for s in NB:
    c_old, c_new = Sbound(s, False), Sbound(s, True)
    tot_old[s] = E + III + max(c_old.values()) + NB[s]
    tot_new[s] = E + III + max(c_new.values()) + NB[s]
    vals = sorted(set(c_new.values()), reverse=True)
    second[s] = E + III + (vals[1] if len(vals) > 1 else vals[0]) + NB[s]
    print("  ", s, tot_old[s], tot_new[s], second[s], "  the largest case:", max(c_new, key=c_new.get))
notheavy = E + III + 13120 + NOTHEAVY
print("not heavy (with N24 (c)'s 24868):", notheavy, "; with H24's 17440:", E + III + 13120 + 17440)
assert [tot_old[s] for s in NB] == [500624, 500480, 499496, 498752, 498632, 498248, 497912, 497312, 496680, 496952, 496840, 496792, 496392]
assert tot_new[(6,6,4,4,4)] == 498320 and tot_new[(8,4,4,4,4)] == 496448 and tot_new[(10,4,4,4,2)] == 499496
top = max(max(tot_new.values()), notheavy)
print("Theorem R1266+: the largest sum:", top, "at", [s for s in NB if tot_new[s] == top], "; in all", top + comb(24, 12), "; below 501954 by", 501954 - top)
assert top == 499496 and top + comb(24, 12) == 3203652 and 501954 - top == 2458
# every other multiset: the largest sum when the case (10,4,4,4,2) with one union (4,4,4,4,2) and the other not large is taken out
others = [tot_new[s] for s in NB if s != (10,4,4,4,2)] + [second[(10,4,4,4,2)], notheavy]
print("every other multiset at most:", max(others))
assert max(others) == 499368
# without Lemma S1266+: 500624 needs (6,6,4,4,4) with one union (4,4,4,4,2) and the other not large; every other at most
c66 = Sbound((6,6,4,4,4), False)
v66 = sorted(set(c66.values()), reverse=True)
others_old = [tot_old[s] for s in NB if s != (6,6,4,4,4)] + [E + III + v66[1] + NB[(6,6,4,4,4)], notheavy]
print("without Lemma S1266+: every multiset other than 'the top list with one union (4,4,4,4,2), the other not large' at most:", max(others_old))
assert max(others_old) == 500496
# the Rules' S' for the two top lists and for the others
print("with the Rules' 15232: the two top lists", E + III + 15232 + 30928, E + III + 15232 + 30784, "; every other", E + III + 15232 + 29800)
# standing: the sums that change without N24's two propositions
print("without N24's two propositions:", {s: E + III + 13120 + NB_without[s] for s in NB if NB_without[s] != NB[s]}, "; both large:", E + III + m41w, "(with:", E + III + m41, ")")
print("every assertion passed")
