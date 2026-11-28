# Theorem 2 on two primes: EVERY decoration whose places O* are a cross (tree of two lines) minus its centre or not,
# with multiplicities 1..M on the simple points and 0..M at the centre (0 = the centre removed, when it is not the
# place 0), up to the symmetries that fix the place 0 (permutations of each coordinate fixing the coordinate 0;
# they preserve K_d for every d | g and so every v_d): multisets of multiplicities on the interchangeable points.
# For each: exact numbers of signings with v_g new at g, by parity (mask method of th2_lib, validated).
import sys, itertools
from fractions import Fraction as Fr
from th2_lib import *
g = int(sys.argv[1]); M = int(sys.argv[2]); PL = int(sys.argv[3]) if len(sys.argv) > 3 else 0
zz = Z(g); p, q = zz.ps; n = 2; cache = {}
half = zz.prodf / 2
N = 0; kinds = {}; fails = []; best_wrong = (Fr(0), None); best_new_iii = (Fr(0), None); best_new = (Fr(0), None)
allodd_wrong = 0; plain_checked = 0; plain_bad = 0; eq_new = 0
def run(pos, centre, simp_p, simp_q):
    # centre: coordinate tuple; simp_p: simple points of the p-line other than 0; same for q
    global N, best_wrong, best_new_iii, best_new, allodd_wrong, plain_checked, plain_bad, eq_new
    rp = range(1, M + 1)
    cen_opts = [None] if centre == (0, 0) else range(0, M + 1)
    for mp in itertools.combinations_with_replacement(rp, len(simp_p)):
        for mq in itertools.combinations_with_replacement(rp, len(simp_q)):
            for mc in cen_opts:
                places = [zz.back[z] for z in simp_p] + [zz.back[z] for z in simp_q]
                mult = list(mp) + list(mq)
                if mc: places.append(zz.back[centre]); mult.append(mc)
                cn, cw, tot = shares(zz, places, mult, cache)
                N += 1; kinds[pos] = kinds.get(pos, 0) + 1
                pn = Fr(cn, tot); pw = Fr(cw, tot)
                # parities of u_p, u_q as the text's (ii) says (fixed by D): from the simple points
                par_p = set(x % 2 for x in mp); par_q = set(x % 2 for x in mq)
                cons = len(par_p) == 1 and len(par_q) == 1
                if cons and mc is not None:
                    cons = ((mc if mc else 0) - min(par_p) - min(par_q)) % 2 == 0
                elems = []
                for y, m_ in zip(places, mult): elems += [y] * m_
                if not cons:
                    if cn: fails.append(("new value with inconsistent parities", elems))
                else:
                    ne = (0 in par_p) + (0 in par_q)
                    if ne == 0:
                        if cw: allodd_wrong += 1; fails.append(("all odd but wrong parity", elems))
                    else:
                        if pn > best_new_iii[0]: best_new_iii = (pn, elems)
                        if pn > half: fails.append(("(iii) fails", elems, pn / zz.prodf))
                    if ne == 2 and cw: fails.append(("two even but wrong parity", elems))
                if pw > half: fails.append(("THEOREM 2 FAILS", elems, pw / zz.prodf))
                if pn > zz.prodf: fails.append(("Lemma C fails", elems))
                if pn == zz.prodf: eq_new += 1
                if pw > best_wrong[0]: best_wrong = (pw, elems)
                if pn > best_new[0]: best_new = (pn, elems)
                if PL and len(elems) <= PL:
                    b = plain(zz, elems); plain_checked += 1
                    if (b[0], b[1]) != (cn, cw): plain_bad += 1
# 0 at the centre
run("0 at the centre", (0, 0), [(x, 0) for x in range(1, p)], [(0, y) for y in range(1, q)])
# 0 a simple point of the p-line: centre (1, 0), the q-line is {(1, y)}
run("0 simple on the %d-line" % p, (1, 0), [(x, 0) for x in range(2, p)], [(1, y) for y in range(1, q)])
# 0 a simple point of the q-line
run("0 simple on the %d-line" % q, (0, 1), [(x, 1) for x in range(1, p)], [(0, y) for y in range(2, q)])
print("Z_%d (primes %d, %d): every cross through the place 0, multiplicities 1..%d on simple points, centre 0..%d (0 = removed): %d decorations up to the symmetries fixing 0, by position of 0: %s" % (g, p, q, M, M, N, kinds))
print("  failures: %d %s" % (len(fails), fails[:5]))
print("  largest P(new at g)/prod f = %s (equal to 1 in %d decorations)" % (best_new[0] / zz.prodf, eq_new))
print("  largest P(new at g, v != r + n mod 2)/prod f = %s at %s" % (best_wrong[0] / zz.prodf, best_wrong[1]))
print("  largest P(new at g)/prod f when some u_p is even (case (iii), claimed <= 1/2) = %s at %s" % (best_new_iii[0] / zz.prodf, best_new_iii[1]))
print("  compared with a plain listing of all signings (decorations of at most %d elements): %d, disagreements %d" % (PL, plain_checked, plain_bad))
