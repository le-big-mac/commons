# checks for the plan's text: the last m with 0.0034766*2^m <= 0.035*C(m,m/2); constants against the unrounded number;
# every row of the plan's first table against table1.out; odd sizes' range in the best run; beta(23)*sqrt(23)
from math import comb, sqrt
import re
last = max(m for m in range(26, 200, 2) if 0.0034766 * 2 ** m <= 0.035 * comb(m, m // 2))
print("last even m with 0.0034766*2^m <= 0.035*C(m,m/2):", last)
print("0.375*0.009270180645395 = %.9f (< 0.0034766: %s); 0.5*0.009271 = %.7f" % (0.375 * 0.009270180645395, 0.375 * 0.009270180645395 < 0.0034766, 0.5 * 0.009271))
print("beta(23)*sqrt(23) = %.5f" % (947100 / 2 ** 23 * sqrt(23)))
plan = open('plan-below.md').read()
tab = [l for l in open('table1.out') if l.startswith('| ') and l[2].isdigit()]
miss = 0; found = 0
for l in tab:
    cells = [c.strip() for c in l.strip().strip('|').split('|')]
    m = cells[0]
    pl = [x for x in plan.split('\n') if x.startswith(f'| {m} |') and x.count('|') == 7]
    if not pl: continue
    pc = [c.strip() for c in pl[0].strip().strip('|').split('|')]
    found += 1
    if pc != cells: miss += 1; print("differs:", pc, cells)
print("rows of the plan's first table found in table1.out:", found, "differing:", miss)
odd = [float(mm.group(2)) for mm in (re.match(r"m= *(\d+) \(odd\) bound\*sqrt\(m\)/2\^m = ([0-9.]+)", l) for l in open('run-best-200.out')) if mm]
print("odd sizes 25 to 199 in the best run: from %.4f to %.4f" % (min(odd), max(odd)))
worst_odd = [l for l in open('run-best-200.out') if re.match(r"m= *\d+ bound", l) and re.search(r"worst row \((\d+), (\d+)(, (\d+))?\)", l) and any(int(t) % 2 for t in re.search(r"worst row \(([\d, ]+)\)", l).group(1).split(','))]
print("even sizes in the best run whose largest row has an odd class:", len(worst_odd))
