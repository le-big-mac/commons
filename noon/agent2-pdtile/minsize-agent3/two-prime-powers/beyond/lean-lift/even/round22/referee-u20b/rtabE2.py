# Referee's item E5: which structures of one level of 5 are covered, and the largest Tool 1 number of the rest.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import rtab
from rtab import t5
def kindE(k):
    gs, R = k
    if len(gs) == 1 and all(x % 2 == 0 for x in gs[0]):
        g = gs[0]
        if R == 0:
            return 'heavy'
        if g[0] + g[-1] <= 12 and R <= 12:
            return 'E3 (one even full group, largest + least size <= 12)'
        return 'one even full group, largest + least size > 12'
    if len(gs) == 2 and R == 0 and all(x % 2 == 1 for g in gs for x in g):
        return 'vi' if sorted(gs) == sorted([(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]) else 'E2 (two odd full groups, all of B)'
    return 'rest'
kinds = {}
for k, v in t5.items():
    kinds.setdefault(kindE(k), []).append((v, k))
for kk in sorted(kinds):
    kinds[kk].sort(reverse=True)
    print(kk, ':', len(kinds[kk]), 'structures; from the top:', kinds[kk][:6])
print('total', sum(len(v) for v in kinds.values()))
tau = kinds['rest'][0][0]
print('largest Tool 1 number of the rest:', tau, '; + 2540 + 432 =', tau + 2540 + 432, '; + 2796 + 432 =', tau + 2796 + 432)
print('E2: largest:', kinds['E2 (two odd full groups, all of B)'][0][0], '+ 514 =', kinds['E2 (two odd full groups, all of B)'][0][0] + 514)
# the rest after E6, E7
def kindE2(k):
    kk = kindE(k)
    gs, R = k
    if kk == 'rest':
        if sorted(gs) == sorted([(1, 1, 1, 1, 1), (11, 1, 1, 1, 1)]) and R == 2:
            return 'E6'
        if sorted(gs) == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and R == 12:
            return 'E7'
    return kk
rest2 = sorted([(v, k) for k, v in t5.items() if kindE2(k) == 'rest'], reverse=True)
print('rest after E6, E7:', len(rest2), 'structures; from the top:', rest2[:8])
print('largest:', rest2[0][0], '; + 2540 + 432 =', rest2[0][0] + 2540 + 432)
# E3: Tool 1 + bound for T + 514, over the structures of E3
from rtab import Z, tool1
best = []
for v, k in kinds['E3 (one even full group, largest + least size <= 12)']:
    g, R = k[0][0], k[1]
    tb = 0
    if g[0] == 10:
        tb = 2 * Z(R)
        for x in g[1:]:
            tb *= Z(x)
    if R >= 10:
        p = 1
        for x in g:
            p *= Z(x)
        tb = max(tb, (8 * p) if R == 12 else 0, 2 * p * Z(R - 10))
    best.append((v + tb + 514, v, tb, k))
best.sort(reverse=True)
print('E3: Tool 1 + T + 514, from the top:', best[:6])
print('E3 with T > 0:', [b for b in best if b[2] > 0])
# twelve outside elements in at least two even classes
from rtab import parts
m = 0
for kk in range(2, 7):
    for sz in parts(12, kk):
        if all(x % 2 == 0 for x in sz):
            p = 1
            for x in sz:
                p *= Z(x)
            m = max(m, p)
print('E7: twelve others in at least two classes: at most 2 *', m, '=', 2 * m, '; + 2540 + 432 =', 2 * m + 2972)
