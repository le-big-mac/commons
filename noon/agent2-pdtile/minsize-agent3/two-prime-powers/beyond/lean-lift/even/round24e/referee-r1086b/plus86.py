# Referee, second look: Theorem R1086+ (statement 11), every sum, form by form and list by list, from the statements.
import placeref as pr
def bounds2(kX, kY, kZ, c16=96, c14=22):
    SX, SY, SZ, a, b = pr.bounds(kX, kY, kZ, c16, c14)
    if a == 'inclass': SX = max(c16 * 70, 7280)
    if b == 'inclass': SY = max(c14 * 252, 6390)
    return SX, SY, SZ, a, b
def tab(fn, c16=96, c14=22):
    out = {}
    for L in pr.LISTS:
        best = -1
        for kZ in pr.vecs(6, L):
            rest = tuple(u - v for u, v in zip(L, kZ))
            for kY in pr.vecs(8, rest):
                kX = tuple(u - v for u, v in zip(rest, kY))
                SX, SY, SZ, a, b = fn(kX, kY, kZ, c16, c14)
                best = max(best, SX + SY + SZ)
        out[L] = best
    return out
S0 = tab(pr.bounds); S1 = tab(bounds2)
print('largest SX+SY+SZ by list, as returned:', list(S0.values()))
print('largest SX+SY+SZ by list, with S15982 :', list(S1.values()))
NB = dict(zip(pr.LISTS, pr.N24B))
def form(name, III, S, nh, nb=NB):
    rows = [393840 + III + S[L] + nb.get(L, NB[L]) for L in pr.LISTS]
    m = max(rows); arg = pr.LISTS[rows.index(m)]
    notheavy = 393840 + III + nh + 17440
    print(name, ': by list', rows, '; not heavy', notheavy, '; the row', max(m, notheavy), 'under', arg, '; below 501954 by', 501954 - max(m, notheavy), '; in all', 2704156 + max(m, notheavy))
    return rows
form('(i) as returned', 61472, S0, 20400)
form('(ii) with S15982', 61472, S1, 15982)
r3 = form('(iii) with clause (once)', 61376, S0, 20400)
form('(iv) with both', 61376, S1, 15982)
form('(v) N\'(X) empty, with S15982', 60176, S1, 15982)
form('(i) N\'(X) empty', 60176, S0, 20400)
print('each number of (iii) is 96 below Theorem R1086 (ii):', all(a - b == 96 for a, b in zip(form('(i) again', 61472, S0, 20400), r3)))
# without Remark N14' (30 for 22), each form
for nm, III, fn in (('(i)', 61472, pr.bounds), ('(ii)', 61472, bounds2), ('(iii)', 61376, pr.bounds), ('(iv)', 61376, bounds2), ('(v)', 60176, bounds2)):
    S = tab(fn, 96, 30)
    rows = {L: 393840 + III + S[L] + NB[L] for L in pr.LISTS}
    print('without N14\' form', nm, ': largest', max(rows.values()), 'lists above 501954:', [L for L in pr.LISTS if rows[L] > 501954], 'S under (6,6,4,4,4):', S[(6, 6, 4, 4, 4)])
# without N24's two propositions, each form
for nm, III, S, nh in (('(i)', 61472, S0, 20400), ('(ii)', 61472, S1, 15982), ('(iii)', 61376, S0, 20400), ('(iv)', 61376, S1, 15982), ('(v)', 60176, S1, 15982)):
    form('without T24, P24 ' + nm, III, S, nh, pr.N24B_WITHOUT)
    form('N24 as returned  ' + nm, III, S, nh, pr.N24B_ASRET)
# the two maxima of Statement S15982 again
from itertools import permutations
mx = max(pr.wsum(tuple(a - b for a, b in zip(P, kZ)), kZ, 8) for L in [(4,4,4,2,2),(6,4,2,2,2),(8,2,2,2,2)] for P in set(permutations(L)) for kZ in pr.vecs(6, P))
my = max(pr.wsum(tuple(a - b for a, b in zip(P, kZ)), kZ, 10) for L in [(4,4,2,2,2),(6,2,2,2,2)] for P in set(permutations(L)) for kZ in pr.vecs(6, P))
print('largest double sum over all ways to lay Z and X in a large union:', mx, '; Z and Y in a full union of fourteen:', my, '; 7280 =', mx + 560, '6390 =', my + 90, '15982 =', mx + 560 + my + 90 + 2312)
# by list of the large union: where the maxima are
for L in [(4,4,4,2,2),(6,4,2,2,2),(8,2,2,2,2)]:
    print('  sixteen', L, max(pr.wsum(tuple(a - b for a, b in zip(P, kZ)), kZ, 8) for P in set(permutations(L)) for kZ in pr.vecs(6, P)))
for L in [(4,4,2,2,2),(6,2,2,2,2)]:
    print('  fourteen', L, max(pr.wsum(tuple(a - b for a, b in zip(P, kZ)), kZ, 10) for P in set(permutations(L)) for kZ in pr.vecs(6, P)))
