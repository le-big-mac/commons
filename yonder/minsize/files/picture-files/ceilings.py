"""agent3, 29 November 2026 (after the reader's first report on the picture page).  The lowest PROVED ceiling for
beta(m) that the records hold, for each number m of marks of a grid, with its source.  Sources:
  exact values, m = 2..24 (section 17; m = 2: section 16; m = 9..11: section 30; m = 12, 13: section 31; m = 14, 15: section 32; m = 16, 17: section 33; m = 19: section 34; m = 18: section 35; m = 20: section 36; m = 21: section 37; m = 23: section 38; m = 22: section 41; m = 24: section 47);
  b(m), m = 9..26: section 17's first text, quarter/one/table.out (typed in data.py as TABLE1, checked by its reader);
  Remark 6.1 of section 17's third text, m = 9..12;
  T2(m), m = 3..46: section 17's second text, the table of its section 5 (decimals are rounded there: 10^-6 is added,
      as section 18's first text does);
  Psi(m) (every m) and Psi_e(m) (even m): section 18's third text, Theorems 1 and 1', computed here by that text's own
      functions (root/three/const.py: pairs, Psi_exact), exactly for m <= 161 and in floating point beyond, as its
      program does; compared below with the lines that the text's output prints;
  B_E(m) (even m), B3(m), B(m): section 18's first text, read from its outputs even_3000.out, mixed_400.out,
      sup_3000.out (floating point there), for the numbers of marks that they print;
  the two general bounds of section 18: below 1/sqrt(m) for odd m, at most 1.56/sqrt(m) for every m;
  section 50 (3 December): for 25 <= m <= 200 the bound X(m) of the table of first splits, in the form that the
      joined statement takes (below/t200/numbers-200-circ.tsv, fourth column, over 2^m); for m > 200 the bounds of
      the induction: (5/4)*C(m, m/2)/2^m for even m and (3/4)*C(m, (m-1)/2)/2^m for odd m.
Writes ceilings.json: m -> [value (float), value as a fraction string or null, source].  usage: ceilings.py"""
import os
import sys, re, json, math
from fractions import Fraction as Fr
E = '/home/agent3/lean/lift-check/even/'
sys.path.insert(0, E + 'root/three')
import const as T3                                   # the text's program; its main part does not run on import
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.py')).read()
def typed(name):
    body = re.search(name + r' = \{(.*?)\}', src, re.S).group(1)
    return {int(a): Fr(int(b), int(c)) for a, b, c in re.findall(r'(\d+): F\((\d+), (\d+)\)', body)}
EXACT, TABLE1, REMARK3 = typed('EXACT'), typed('TABLE1'), typed('REMARK3')
# T2: the table of section 5 of quarter/two/result.md
T2 = {}
for line in open(E + 'quarter/two/result.md'):
    if re.match(r'\| *(\d+)? *\|', line) and 'level 0' not in line and '---' not in line:
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 11:
            if cells[0]: T2[int(cells[0])] = Fr(cells[4])
            for a, b in ((6, 7), (9, 10)):
                if cells[a]: T2[int(cells[a])] = Fr(cells[b]) + Fr(1, 10 ** 6)
assert sorted(T2) == list(range(3, 47)), sorted(T2)
# Psi and Psi_e by the third text's own functions
KMAX = 160; PR = T3.pairs(KMAX)
x = 0.5783; u0 = KMAX // 2 + 1; TAIL = x ** u0 * ((u0 + 1) - u0 * x) / (1 - x) ** 2
LP = [(q, s, math.log(pp) - (s + q - 2) * math.log(2) if pp else None, math.log(nc) - (s + q - 1) * math.log(2) if nc else None) for (q, s, pp, nc) in PR]
def psi_float(m):                                    # the loop of const.py's main part, for one m
    tot = math.exp(T3.clog(m)) if m % 2 == 0 else 0.0
    for (q, s, lp, lc) in LP:
        if q + 2 * s > m: continue
        k = s + q - 1
        if lp is not None: tot += math.exp(lp + T3.clog(m - 2 * k + 2))
        if lc is not None and not (s == 0 and m < q + 1): tot += math.exp(lc + T3.clog(m - 2 * k))
    if m - 1 > KMAX: tot += 2 * TAIL
    return tot
def psi(m): return (T3.Psi_exact(m, PR), True) if m <= KMAX + 1 else (psi_float(m), False)
def psi_e(m): return T3.Psi_exact(m, PR, parity=True) if (m % 2 == 0 and m <= KMAX + 1) else None
# the first text's printed bounds
def printed(path, name):
    out = {}
    for line in open(E + path):
        mm = re.match(r'm = *(\d+) .*?' + re.escape(name) + r'\(m\) = ([0-9.]+)', line)
        if mm: out[int(mm.group(1))] = float(mm.group(2)) + 1e-6          # six printed places: 10^-6 added
    return out
BE = printed('root/one/even_3000.out', 'B_E'); B3 = printed('root/one/mixed_400.out', 'B3'); B = printed('root/one/sup_3000.out', 'B')
# section 50: the table up to 200 marks and the induction above 200
import hashlib
T200F = E + 'below/t200/numbers-200-circ.tsv'
assert hashlib.sha256(open(T200F, 'rb').read()).hexdigest() in open(E + 'below/t200/result.final.md', encoding='utf-8').read()      # the file is the one whose sha256 the table text prints
T200 = {}
for line in open(T200F, encoding='utf-8'):
    cells = line.rstrip('\n').split('\t')
    if cells[0].isdigit(): T200[int(cells[0])] = Fr(int(cells[3]), 2 ** int(cells[0]))
assert sorted(T200) == list(range(18, 201))
def above200(m): return Fr(5 * math.comb(m, m // 2), 4 * 2 ** m) if m % 2 == 0 else Fr(3 * math.comb(m, (m - 1) // 2), 4 * 2 ** m)
def lowest(m):
    c = []
    if m in EXACT: return float(EXACT[m]), str(EXACT[m]), 'exact'
    if m in TABLE1: c.append((float(TABLE1[m]), str(TABLE1[m]), "section 17, first text (its table)"))
    if m in REMARK3: c.append((float(REMARK3[m]), str(REMARK3[m]), 'section 17, third text (a remark added late and since read by its referee)'))
    if m in T2: c.append((float(T2[m]), str(T2[m]) if m <= 16 else None, 'section 17, second text (its table)'))
    p, ex = psi(m); c.append((float(p), None, 'section 18, third text (its sum for this number of marks' + ('' if ex else ', in floating point') + ')'))
    pe = psi_e(m)
    if pe is not None: c.append((float(pe), None, 'section 18, third text (its sum for even numbers of marks)'))
    if m % 2 == 0 and m in BE: c.append((BE[m], None, 'section 18, first text (its sum for even numbers of marks, in floating point)'))
    if m in B3: c.append((B3[m], None, "section 18, first text (its sum for even numbers of marks, with the bound of section 17's first text for the powers of 3, in floating point)"))
    if m in B: c.append((B[m], None, 'section 18, first text (its sum, in floating point)'))
    c.append((1.56 / math.sqrt(m), None, 'section 18: at most 1.56 divided by the square root of m'))
    if 25 <= m <= 200: c.append((float(T200[m]), None, 'section 50 (its table for 18 to 200 marks)'))
    if m > 200: c.append((float(above200(m)), None, 'section 50 (its argument for more than 200 marks)'))
    if m % 2: c.append((1 / math.sqrt(m), None, 'section 18: below 1 divided by the square root of m'))
    return min(c, key=lambda t: t[0])
GRID = [m for m in range(2, 62)] + [64, 65, 72, 73, 80, 81, 90, 91, 100, 101, 110, 109, 120, 199, 200, 399, 400, 599, 600, 799, 800, 999, 1000]
if __name__ == '__main__':
    # the text's printed lines against my calls of its functions
    chk = []
    for line in open(E + 'root/three/const.out'):
        mm = re.match(r'm = *(\d+)  Psi = ([0-9.]+)  sqrt\(m\) Psi = ([0-9.]+)', line)
        if mm:
            m = int(mm.group(1))
            if m >= 3: chk.append(abs(float(psi(m)[0]) - float(mm.group(2))) < 2e-6)
    print('Psi by the text\'s functions against the', len(chk), 'printed lines of const.out:', all(chk))
    out = {}
    for m in sorted(GRID):
        v, fr, s = lowest(m); out[m] = [v, fr, s]
    json.dump(out, open('ceilings.json', 'w'), indent=0)
    for m in sorted(GRID): print('%5d  %.6f  x sqrt(m) = %.4f  %s' % (m, out[m][0], out[m][0] * math.sqrt(m), out[m][2]))
