# Second look: R16b's Fact K, Lemma I6, Lemma S20+ held against A_X, and against the eighteens A = C u P, A' = C u P' of B_X and of B_Y
# (reduced modulo 5005, the part of 15015 prime to 3: N' and Exc depend on the residues modulo it only).
import rc, chk, chk2
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
BY = [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]
def parts(B):
    cl = {}
    for b in B: cl.setdefault(b % 3, []).append(b)
    big = [v for v in cl.values() if len(v) == 16]; small = [v for v in cl.values() if len(v) == 2]
    assert len(big) == 1 and len(small) == 2, cl
    return big[0], small[0], small[1]
def show(name, A, n):
    st = chk2.new18k()
    nprime, exc = chk2.check18k(A, n, st)
    og = rc.one_full_group(A, n, 5)
    ds, cl = chk.classes(A, n)
    ex = []
    for Dall, s, cnt in cl:
        D = [d for d in Dall if d > 1 and d % 3 != 0]
        if s and D and len(chk.minimal(D)) >= 2: ex.append((s, sorted(chk.minimal(D)), cnt))
    print(name, ": |N'| =", nprime, "; |Exc| =", exc, "; classes modulo 5:", sorted([sum(1 for b in A if b % 5 == c) for c in range(5)], reverse=True),
          "; live levels of 5:", rc.live_levels(A, n, 5), "; one full group at 5:", og, "; signings without a least divisor (sum, minimal divisors, number with the mirror):", ex,
          "; all assertions passed (E18+, U18 (I), (II), (III); Fact K, Lemma I6)")
show("A_X", AX, 5005)
for nm, B in (("B_X", BX), ("B_Y", BY)):
    C, P1, P2 = parts(B)
    if nm == "B_Y": assert C == BY[:16] and sorted(P1 + P2) == sorted(BY[16:])
    for tag, P in (("C u " + str(P1), P1), ("C u " + str(P2), P2)):
        show(nm + ": " + tag, [b % 5005 for b in C + P], 5005)
