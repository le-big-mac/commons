# full comparison of the author's tables (imported, not changed) with the referee's own
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/t17')
sys.dont_write_bytecode = True
import tables17 as A
import rtab
def norm5(d):
    out = {}
    for (gs, R), v in d.items():
        out[(tuple(sorted((tuple(sorted(g, reverse=True)) for g in gs), reverse=True)), R)] = v
    return out
def cmp(name, a, b, only_nonzero=False):
    ka, kb = set(a), set(b)
    diff = [(k, a.get(k), b.get(k)) for k in sorted(ka | kb) if a.get(k, 0 if only_nonzero else None) != b.get(k, 0 if only_nonzero else None)]
    print('%s: author %d structures, mine %d, differences%s: %d %s' % (name, len(a), len(b), ' (a missing structure counted as 0)' if only_nonzero else '', len(diff), diff[:6]))
mine5 = rtab.pure5_table(17); mine11e = rtab.pure5_table(11)
cmp('seventeen, pure powers of 5', norm5(A.T5_17), mine5, True)
cmp('eleven, pure powers of 5', norm5(A.T5_11), mine11e, True)
cmp('twelve, pure powers of 5, sum not 0', norm5(A.T5_12), rtab.pure5_table(12, True), True)
t7, _, _ = rtab.make_level(7, rtab.P5MAX, 17); t7.update(rtab.HAND7)
t11, _, _ = rtab.make_level(11, rtab.NMAX, 17)
t13, _, _ = rtab.make_level(13, rtab.NMAX, 17)
t17, _, _ = rtab.make_level(17, rtab.NMAX, 17)
def normq(d):
    return {(tuple(sorted(s, reverse=True)), R): v for (s, R), v in d.items()}
cmp('seventeen, level of 7', normq(A.T7_17), t7, True)
cmp('seventeen, level of 11', normq(A.T11_17), t11, True)
cmp('seventeen, level of 13', normq(A.T13_17), t13, True)
cmp('seventeen, level of 17', normq(A.T17_17), t17, True)
print('author N5POW == mine:', A.N5POW == {r: v for r, v in rtab.make_level(7, rtab.P5MAX, 17)[2].items() if r >= 2},
      ' OM5POW == mine:', A.OM5POW == {u: rtab.P5MAX[u] for u in range(1, 11)},
      ' NANY == mine:', A.NANY == {r: rtab.NMAX[r + 1] // 2 for r in range(2, 8)}, ' OMANY == mine:', A.OMANY == {u: rtab.NMAX[u] for u in range(1, 7)})
