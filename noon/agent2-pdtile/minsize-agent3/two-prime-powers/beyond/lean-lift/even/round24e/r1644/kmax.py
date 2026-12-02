"""Role R1644: for each list, the largest K(a) and the largest bound nb(a) over the vectors z that are not even and proper
(Lemma K), and where; and the largest F by list (Lemma F) over ALL pairs (y, z), whether or not even and proper.
usage: kmax.py"""
import arith1644 as ar
for s in ar.lists:
    zs = [z for z in ar.VEC if all(zt <= st for zt, st in zip(z, s)) and not ar.heavy20(s, z)]
    k, zk = max((ar.K(tuple(st - zt for st, zt in zip(s, z))), z) for z in zs)
    n_, zn = max((ar.nb(tuple(st - zt for st, zt in zip(s, z))), z) for z in zs)
    fall = max(ar.F(s, y, z) for y in ar.VEC for z in ar.VEC if all(a + b <= c for a, b, c in zip(y, z, s)))
    fboth = max(ar.F(s, y, z) for y in ar.VEC for z in ar.VEC if all(a + b <= c for a, b, c in zip(y, z, s)) and ar.heavy20(s, y) and ar.heavy20(s, z))
    assert fall == fboth
    print('%s: largest K(a) = %d (z = %s); largest nb(a) = %d (z = %s), 6*nb = %d; largest F over all pairs = %d = over the pairs with both even and proper' % (str(s).replace(' ', ''), k, zk, n_, zn, 6 * n_, fall))
