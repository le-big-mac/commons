# Referee: case C and C5 of the table: no full group with largest + least size above 12, no class outside above 12
# (so the paragraph "When T'' is empty" of the text applies to every structure with five groups or more).
from refstruct import *
res, odd = all_structures()
rows = [(tool1(f, o), f, o, g) for (f, o, g) in res if case_of(f, o, g) in ('C', 'C5')]
mx = max(max(G) + min(G) for (_, f, o, g) in rows for G in f)
mo = max(u for (_, f, o, g) in rows for u in o)
print('cases C and C5:', len(rows), 'structures; the largest largest+least of a full group:', mx, '; the largest class outside:', mo)
assert mx <= 12 and mo <= 12
print('the structures of case C with Tool 1 number 1680:')
for r in sorted(rows, reverse=True):
    if r[0] == 1680:
        print('   ', r)
print('numbers of groups in case C:', sorted({len(f) + g for (_, f, o, g) in rows}))
print('4b with 280 for 1202:', 2016 + 280 + 2056, '; (2^5) with a class of fourteen with 32 for 34:', 6864 + 32 * 32 + 68 + 2056)
