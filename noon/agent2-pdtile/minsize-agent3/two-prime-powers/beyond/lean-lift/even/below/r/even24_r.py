# Role R, Statement 4 at m = 24 with the numbers of T24's "Given": every row against T24's printed table
# (read from T24's text by this program: the lines "| (..." of Theorem A24; in a cell "A; B †" the first number is by the Rules).
import re
from rules4_r import *
T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'
tab = {}
for l in open(T24, encoding='utf-8'):
    if not re.match(r'^\| \(\d+(,\d+)*\) \|', l): continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    sp = tuple(int(t) for t in c[0].strip('()').split(','))
    if sum(sp) != 24: continue
    first = lambda s: int(s.split(';')[0].replace('†', '').strip())
    second = lambda s: int(s.split(';')[1].replace('†', '').strip()) if ';' in s else None
    assert sp not in tab
    tab[sp] = (first(c[1]), first(c[2]), first(c[3]), first(c[4]), first(c[5]), second(c[2]), second(c[5]), c[7])
rows = [s for s in splits(24)]
print(f"T24's table: {len(tab)} rows read; first splits of 24 by my listing: {len(rows)}; the same set: {set(tab) == set(rows)}")
same = 0; diff = []; kinds = {}
for sp in rows:
    E, II, III, kind = even_row(sp)
    mine = (E, II, III, NP[24], NP[24] + E + II + III)
    kinds[kind] = kinds.get(kind, 0) + 1
    if mine == tab[sp][:5]: same += 1
    else: diff.append((sp, mine, tab[sp][:5]))
print(f"Statement 4 with (R0) to (R6) and (R4'), the numbers of T24's \"Given\" (os(21) = 248462): rows equal to the table in all five columns (equal sums, II other, III, N', row): {same} of {len(rows)}")
for d in diff: print("  DIFFERENT:", d)
print("rows by rule:", sorted(kinds.items()))
# (R6'') beside (R6)
six = []
for sp in rows:
    E, II, III, kind = even_row(sp)
    if kind != '(R6)': continue
    E2, II2, III2, _ = even_row(sp, with6pp=True)
    if II2 < II: six.append((sp, II, II2, NP[24] + II2 + III2))
print(f"rows of one even and two odd classes: {kinds.get('(R6)', 0)}; (R6'') smaller than (R6) in {len(six)}:")
for s in six: print(f"  {s[0]}: II {s[1]} by (R6), {s[2]} by (R6''); the row with (R6''): {s[3]}; T24's table has for II: {tab[s[0]][1]}" + (f"; {tab[s[0]][5]} †, row {tab[s[0]][6]} †" if tab[s[0]][5] is not None else ""))
# rule D at 24
ch = [sp for sp in rows if even_row(sp, withD=True)[:3] != even_row(sp)[:3]]
print(f"rule D changes {len(ch)} rows of 24")
# halves: which numbers of the "Given" are odd
print("odd numbers among b(1..23):", [r for r in range(1, 24) if B[r] % 2], "; among NP:", [r for r in NP if NP[r] % 2], "; among NU (odd r):", [r for r in NUo if NUo[r] % 2], "; among os:", [r for r in OS_T24 if OS_T24[r] % 2])
