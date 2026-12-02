# Referee's recomputation of the constants and counts of Statements 2 (d), 3 (f), 4, 4b (d) and of the table (Statement 5).
from refstruct import *
res, odd = all_structures()
print('structures with a pure signing:', len(res), '; multisets of full groups with an odd number outside:', odd)
bycase = {}
for (full, outside, g) in res:
    bycase.setdefault(case_of(full, outside, g), []).append((full, outside, g))
print('by case:', {k: len(v) for k, v in sorted(bycase.items())})
assert all(tool1(f, o) > 0 for f, o, g in res)
# case M
rows = []
for (full, outside, g) in bycase['M']:
    P = tool1(full, outside)
    x = EXC_M.get((full, outside), 0)
    big = [G for G in full if max(G) + min(G) >= 14]
    cls14 = [u for u in outside if u >= 14]
    assert (x > 0) == bool(big or cls14), (full, outside, g)
    assert sum(1 for G in full if G[0] % 2) >= 2
    rows.append((P + x + 2056, P, x, full, outside, g))
rows.sort(reverse=True)
print('case M, the six largest P + x + 2056:')
for r in rows[:6]:
    print('   ', r)
print('case M: structures with a full group of largest + least >= 14 or a class of >= 14 outside:',
      sorted({(f, o) for (_, _, _, f, o, g) in rows if EXC_M.get((f, o), 0)}))
print('case M: the largest largest+least of a full group:', max(max(G) + min(G) for (_, _, _, f, o, g) in rows for G in f),
      '; the largest class outside:', max([u for (_, _, _, f, o, g) in rows for u in o] + [0]))
# all structures with a class of one and at most four groups (M and O24): the exceptions
ex = sorted({(f, o) for c in ('M', 'O24') for (f, o, g) in bycase[c] if any(max(G) + min(G) >= 14 for G in f) or any(u >= 14 for u in o)})
print('M and O24 together, structures that leave Fact E:', ex, len(ex))
f, o, g = bycase['O24'][0]
print('O24:', f, o, g, tool1(f, o), tool1(f, o) + 16 + 2056)
# case E+
rows = []
for (full, outside, g) in bycase['E+']:
    P = tool1(full, outside)
    tp, tpp = eplus_parts(full, outside)
    H = full[0]
    assert all(s % 2 == 0 for s in H) and max(H) + min(H) <= 10 and max(outside) <= 14
    assert sum(1 for c in list(H) + list(outside) if c >= 10) <= 1 and max(H) <= 8
    rows.append((P + tp + tpp + 2056, P, tp, tpp, full, outside, g))
rows.sort(reverse=True)
print('case E+, the eight largest P + T+ + T\'\' + 2056:')
for r in rows[:8]:
    print('   ', r)
print('case E+, (2^5) with a class of fourteen:', [r for r in rows if r[4] == ((2, 2, 2, 2, 2),) and r[5] == (14,)])
print('case E+, (4,4,2,2,2) with a class of ten:', [r for r in rows if r[4] == ((4, 4, 2, 2, 2),) and r[5] == (10,)])
print('case E+, the largest T+ bound:', max(r[2] for r in rows), [(r[4], r[5]) for r in rows if r[2] == max(q[2] for q in rows)][:3])
# case V
rows = sorted(((tool1(f, o), f, o, g) for (f, o, g) in bycase['V']), reverse=True)
print('case V:', rows)
for P, f, o, g in rows:
    assert len(f) == 2 and all(s % 2 == 0 for G in f for s in G) and sum(o) <= 4
    assert all(max(G) <= 6 and max(G) + min(G) <= 8 for G in f)
# C5
for key, (xb, lower) in C5_KEYS.items():
    f, o, g = key
    assert key in bycase['C5']
    print('case C5:', key, 'Tool 1', tool1(f, o), 'bound', tool1(f, o) + xb + 2056, 'lower sizes', lower)
print('case C5 has', len(bycase['C5']), 'structures')
# case C
rows = sorted(((tool1(f, o), f, o, g) for (f, o, g) in bycase['C']), reverse=True)
print('case C: the largest Tool 1 numbers:', [r[0] for r in rows[:8]])
print('case C with a Tool 1 number of 2016 or more:', [r for r in rows if r[0] >= 2016])
# every structure with at least five groups and a class of one element that has Tool 1 > 1680
print('structures with >= 2 full groups, a class of one, >= 5 groups and Tool 1 > 1680:',
      [(tool1(f, o), f, o, g) for c in ('C', 'C5') for (f, o, g) in bycase[c] if tool1(f, o) > 1680])
print('10296 =', 2 * comb(13, 7) * 3, '; 8960 =', 2 * 4**3 * Z(8), '; 1632; 2016 =', 2 * comb(9, 5) * 8, 2 * Z(10) * 4)
