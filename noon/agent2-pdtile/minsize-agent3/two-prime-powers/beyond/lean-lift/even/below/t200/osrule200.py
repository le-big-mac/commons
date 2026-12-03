# osrule200.py -- remark: os(3), ..., os(13) formed by (O6) with Remark O7 as well (no os given at all).
import inputs200, core200
given = inputs200.t24_given()
star, circ = inputs200.sa_rows()
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
for nm, NP in (('star', star), ('circ', circ)):
    base = core200.recursion(given, NP, U, 200, both=False, near=False)
    r = core200.recursion(given, NP, U, 200, both=True, near=False, osrule=tuple(range(3, 18, 2)))
    low = [r[('os', s)][0] for s in range(3, 18, 2)]
    dx = [m for m in range(18, 201, 2) if r[m]['X'] != base[m]['X']]
    db = [s for s in range(19, 200, 2) if r[s]['b'] != base[s]['b']]
    do = [s for s in range(19, 200, 2) if r[s]['os'] != base[s]['os']]
    print('%s: os(3), ..., os(17) by the rule: %s; taken of the "Given": os %s; X(m) changes at %d even sizes of 18 to 200, b(r) at %d odd sizes of 19 to 199, os(r) at %d' % (
        nm, low, sorted(t for k, t in r['took_given'] if k == 'os'), len(dx), len(db), len(do)))
