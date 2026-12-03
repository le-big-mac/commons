# Role R, last replacements. By program:
# (1) the rows of T24's printed table that carry a second number (marked there), and which number Statement 4 gives;
# (2) what the rows of an even total (Statement 4) and of an odd total (Statement 2, with (O6) and Remark O7) take of
#     the classes, and what of it lies beyond the numbers of T24's "Given", for 25 to 38 elements;
# (3) the number of (O6) against the row's number, first split by first split, odd m up to 23;
# (4) the moduli of the families of count_r.py by their primes beside 3, and in which runs a signing of D was met
#     in a row of three classes of one parity.
import re, glob
from rules4_r import *

T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'
two = []; nrows = 0
for l in open(T24, encoding='utf-8'):
    if not re.match(r'^\| \(\d+(,\d+)*\) \|', l): continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    sp = tuple(int(t) for t in c[0].strip('()').split(','))
    if sum(sp) != 24: continue
    nrows += 1
    cells = [i for i in range(1, 6) if ';' in c[i]]
    if cells:
        E, II, III, kind = even_row(sp); mine = (E, II, III, NP[24], NP[24] + E + II + III)
        firsts = tuple(int(c[i].split(';')[0].replace('†', '').strip()) for i in range(1, 6))
        seconds = {i: int(c[i].split(';')[1].replace('†', '').strip()) for i in cells}
        two.append((sp, [('equal sums', 'II other', 'III', "N'", 'row')[i - 1] for i in cells], mine == firsts, all(mine[i - 1] != seconds[i] for i in cells), '†' in l))
print(f"(1) T24's table: {nrows} rows; rows in which a cell holds two numbers: {len(two)}")
for sp, cells, eqfirst, nosecond, dag in two:
    print(f"    {sp}: cells {cells}; marked with a dagger: {dag}; Statement 4 gives the first number in all five columns: {eqfirst}; it gives none of the second numbers: {nosecond}")
assert all(t[2] and t[3] and t[4] for t in two)

GIVEN = {('b', r) for r in range(1, 24)} | {('NP', r) for r in range(2, 25, 2)} | {('NU', r) for r in range(1, 24, 2)} | {('os', r) for r in range(1, 22, 2)}
def nu(r): return ('NU', r) if r % 2 else ('NP', r)      # NU(r) = Z(r) + NP(r) for even r
def needs_even(sp):
    m = sum(sp); out = {('NP', m)}
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1): return out, '(R1)'
    if len(sp) == 2:
        a, c = sp
        if a % 2 == 0: return out | {('b', a), ('b', c)}, '(R2)'
        return out | {('b', a), ('os', a), ('b', c), ('os', c)}, '(R3)'
    x, y, z = sp
    if z == 1: return out | {nu(x + 1), nu(y + 1)}, '(R5)'
    if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
        return out | {('NP', x + y), ('NP', x + z), ('NP', y + z), ('b', x), ('b', y), ('b', z)}, "(R4), (R4'), (R2)"
    ev = [t for t in sp if t % 2 == 0][0]; od = [t for t in sp if t % 2]
    return out | {('NU', ev + od[0]), ('NU', ev + od[1]), ('NP', od[0] + od[1]), ('b', ev), ('b', od[0]), ('os', od[0]), ('b', od[1]), ('os', od[1])}, "(R6), (R6'')"
def needs_odd(sp):
    m = sum(sp); out = {('NU', m)}
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1): return out, '(O1)'
    if len(sp) == 2:
        a, c = sp; od, ev = (a, c) if a % 2 else (c, a)
        out |= {('b', a), ('b', c)}
        if ev in (2, 4): out |= {('os', od)}             # Remark O7, for the rule for os only
        return out, '(O2)'
    x, y, z = sp
    if x % 2 and y % 2 and z % 2:
        out |= {('NP', x + y), ('NP', x + z), ('NP', y + z)}
        if z >= 2: out |= {('b', x), ('b', y), ('b', z)}
        return out, '(O3)' if z >= 2 else '(O3), (O5)'
    if z == 1: return out | {('NU', x + 1), ('NU', y + 1), ('NP', x + y)}, '(O5), (O4)'
    od = [t for t in sp if t % 2][0]; ev = [t for t in sp if t % 2 == 0]
    return out | {('NU', od + ev[0]), ('NU', od + ev[1]), ('NP', ev[0] + ev[1]), ('b', od), ('b', ev[0]), ('b', ev[1])}, '(O4)'
def fmt(s): return ', '.join(f"{k}({r})" for k, r in sorted(s, key=lambda t: (t[0], t[1]))) or 'nothing'

print("(2) what the rows take beyond the numbers of T24's \"Given\" (b(r), r <= 23; NP(r), even r <= 24; NU(r), odd r <= 23; os(r), odd r <= 21)")
print("    twenty-six elements, row by row (rows that take nothing beyond NP(26) are counted only):")
plain = 0
for sp in splits(26):
    nd, rule = needs_even(sp); beyond = nd - GIVEN - {('NP', 26)}
    if beyond: print(f"      {sp} by {rule}: {fmt(beyond)}")
    else: plain += 1
print(f"      {len(splits(26))} first splits; every one takes NP(26); {plain} take nothing else beyond the \"Given\"")
for m in range(25, 39):
    allb = set(); rows = splits(m)
    for sp in rows:
        nd, rule = (needs_even(sp) if m % 2 == 0 else needs_odd(sp)); allb |= nd - GIVEN
    print(f"    m = {m} ({len(rows)} first splits): {fmt(allb)}")
print("    os(23): by (O6) 737202, with Remark O7 701110 (oddrows_r.out), or b(23) =", B[23])
oo = open('oddrows_r.out', encoding='utf-8').read()
assert 'm=23: rows  56; largest row  953916 at (21, 1, 1); exact b(m)  947100; not below: True; os by the rule  737202' in oo and 'm=23: os with O7  701110' in oo

print("(3) the number of (O6) against the row's number, every first split of odd m = 3, ..., 23 (numbers of T24's \"Given\" for the classes)")
nr = 0; os7 = {1: 0}
for m in range(3, 24, 2):
    best7 = -1; bestrow = -1
    for sp in splits(m):
        II, III, IIo, kind = odd_row(sp); nr += 1
        assert IIo <= II, (sp, IIo, II)                       # (O6) number of the row at most the row's number
        III7 = III
        if kind == 'two classes':
            a, c = sp; od, ev = (a, c) if a % 2 else (c, a)
            if ev in (2, 4): III7 = B[ev] * os7[od]; assert III7 <= III
        best7 = max(best7, NUo[m] + IIo + III7); bestrow = max(bestrow, NUo[m] + II + III)
    os7[m] = best7
    assert best7 <= bestrow and os7[m] <= B[m], m           # with Remark O7: os at most the largest row, and at most b(m)
print(f"    {nr} rows: the (O6) number is at most the row's number in every one; with Remark O7 the largest (O6) number is at most the largest row's number and at most b(m), for every m (asserted)")

print("(4) the moduli of the families of count_r.py (read off its generators) by the number of primes beside 3")
def pb3(n):
    out = set(); p = 5
    while n > 1:
        while n % 3 == 0: n //= 3
        if n == 1: break
        while n % p == 0: out.add(p); n //= p
        p += 2
    return len(out)
fam = {'planted': sorted({3 * p * f for p in (5, 7) for f in (1, 3, p, (7 if p == 5 else 5))}), 'plantedD': sorted({15 * f for f in (1, 3, 5)}),
       'random': sorted({9, 15, 27, 45, 75, 105, 135, 225, 315}), 'big': [15]}
for k, v in fam.items(): print(f"    {k}: " + ", ".join(f"Z_{n} ({pb3(n)})" for n in v))
onep = sorted({n for v in fam.values() for n in v if pb3(n) <= 1}); twop = sorted({n for v in fam.values() for n in v if pb3(n) >= 2})
print("    at most one prime beside 3: " + ", ".join(f"Z_{n}" for n in onep) + "; two primes beside 3: " + ", ".join(f"Z_{n}" for n in twop))
print("    runs of count_r.py with a signing of D in a row of three classes of one parity (the lines 'rule D (table), three even/odd classes'):")
for f in sorted(g for g in glob.glob('count-*.out') if g != 'count-summary.out'):
    tx = open(f, encoding='utf-8').read(); got = []
    for par in ('even', 'odd'):
        mm = re.search(rf'^rule D \(table\), three {par} classes +(\d+) +(\d+) ', tx, re.M)
        got.append(int(mm.group(2)) if mm else 0)
    print(f"      {f}: three even classes {got[0]}, three odd classes {got[1]}")
