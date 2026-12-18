"""halley.py check|real: Halley's figures of 1693 made again from his own table (sheet: ~/halley/sheet/sheet.md).
  check: the gate (his twelve sums of seven and his total from the typed table); the annuity by the sum he describes against the same by a
         backward recursion, on his table and on a made-up one (the living falling by one a year from 86: de Moivre's later supposition),
         for which the value is also had in closed form.
  real:  the list: the fifteen annuity values by PLAIN and TAIL and the variants; the six lines; then every other figure of the paper.
Writes nothing but its print."""
import os, sys, math
H = os.path.expanduser('~/halley/')
def rd(f): return [l.rstrip('\n').split('\t') for l in open(H + 'data/' + f, encoding='utf-8') if not l.startswith('#') and l.strip()]
T = {int(a): int(v) for a, v in rd('table.tsv')}; SUMS = rd('sums.tsv'); ANN = [(int(a), float(v)) for a, v in rd('annuity.tsv')]; PV = {int(a): float(v) for a, v in rd('pv.tsv')}; THREE = rd('three.tsv')
V = 1.0 / 1.06
def tail(total=107.0, first=85, last=100):
    w = {a: float(last + 1 - a) for a in range(first, last + 1)}; s = sum(w.values()); return {a: total * w[a] / s for a in w}
def living(table, extra=None):
    L = dict(table)
    if extra: L.update(extra)
    return L
def annuity(L, x, v=V, due=False, pv=None):
    """the sum over the years t of the present value of 1 after t years times the living at x + t over the living at x (due: payments at each year's beginning, the first certain)"""
    top = max(L); s = 1.0 if due else 0.0
    for t in range(1, top - x + 1):
        p = (pv(t) if pv else v ** t); s += p * L[x + t] / L[x] * (1.0 if not due else 1.0)
    if due: s -= 0.0
    return s
def annuity_back(L, x, v=V):
    top = max(L); a = 0.0
    for y in range(top - 1, x - 1, -1): a = v * L[y + 1] / L[y] * (1.0 + a)
    return a
def his_pv(t):
    """his printed present values; between the fifth years after 40, by equal ratios (he says: 'interpoling for the intermediate years')"""
    if t in PV: return PV[t]
    lo = max(k for k in PV if k < t); hi = min(k for k in PV if k > t); return PV[lo] * (PV[hi] / PV[lo]) ** ((t - lo) / (hi - lo))

def gate():
    for a, s in SUMS[:12]:
        a = int(a); assert sum(T[k] for k in range(a - 6, a + 1)) == int(s), (a, s)
    assert sum(int(s) for a, s in SUMS[:12]) + int(SUMS[12][1]) == int(SUMS[13][1]) == 34000 and len(T) == 84 and sorted(T) == list(range(1, 85))
    print('THE GATE: the typed table gives his twelve sums of seven ages and, with his 107 after 84, his total of 34000')

def main():
    mode = sys.argv[1]; gate()
    if mode == 'check':
        L = living(T); worst = max(abs(annuity(L, x) - annuity_back(L, x)) for x in range(1, 84)); print('his table: the sum he describes against a backward recursion, ages 1 to 83: largest difference %.2e' % worst); assert worst < 1e-9
        M = {a: 86 - a for a in range(1, 86)}          # made-up: the living fall by one a year and none is left at 86
        # the closed form for such a table with n years to run: (1 - (1 + i) a_n / n) / i, a_n the annuity certain; at n = 1 it is nought, at n = 2 it is v / 2
        for x in (10, 40, 70):
            n = 86 - x; closed = (1.0 - 1.06 * ((1.0 - V ** n) / 0.06) / n) / 0.06; got = annuity(M, x); print('made-up table (the living falling by one a year), age %d: the sum %.6f, in closed form %.6f' % (x, got, closed)); assert abs(got - closed) < 1e-9
        tl = tail(); assert abs(sum(tl.values()) - 107.0) < 1e-9 and tl[85] > tl[100] > 0; print('the tail: 107 persons on the ages 85 to 100 by equal steps: %.1f at 85, %.1f at 100' % (tl[85], tl[100]))
        assert abs(his_pv(41) - V ** 41) < 2e-4 and his_pv(40) == PV[40]
        print('ALL CHECKS PASS'); return
    LP = living(T); LT = living(T, tail())
    print(); print('THE ANNUITIES (six in the hundred): age, his print; PLAIN (ages to 84), less his; TAIL (his 107 on 85 to 100), less his; beside, not judged: payment at the year\'s beginning; the person of age x taken as the row x + 1; PLAIN with his own printed present values')
    dp = []; dt = []
    for x, h in ANN:
        p = annuity(LP, x); t = annuity(LT, x); due = 1.0 + annuity(LP, x); nxt = annuity(LP, x + 1); hp = annuity(LP, x, pv=his_pv); dp.append(p - h); dt.append(t - h)
        print('   %2d  %5.2f | %6.3f %+.3f | %6.3f %+.3f | %6.3f %+.3f; %6.3f %+.3f; %6.3f %+.3f' % (x, h, p, p - h, t, t - h, due, due - h, nxt, nxt - h, hp, hp - h))
    n02 = sum(abs(d) <= 0.02 + 1e-12 for d in dp); n10 = sum(abs(d) <= 0.10 + 1e-12 for d in dp); old = [d for (x, h), d in zip(ANN, dp) if x in (60, 65, 70)]; both = [(x, a, b) for (x, h), a, b in zip(ANN, dp, dt) if abs(a) > 0.05 and abs(b) > 0.05]
    a36 = annuity(LP, 36)
    print('N1: within 0.02 by PLAIN: %d of 15 (asked: 12 or more)' % n02)
    print('N2: within 0.10 by PLAIN: %d of 15 (asked: all)' % n10)
    print('N3: PLAIN less his at 60, 65, 70: %+.3f, %+.3f, %+.3f (asked: all below)' % tuple(old))
    print('N4: the sum of the absolute differences: PLAIN %.3f, TAIL %.3f (asked: TAIL smaller)' % (sum(abs(d) for d in dp), sum(abs(d) for d in dt)))
    print('N5: values more than 0.05 from his under both: %s (asked: at least one)' % (', '.join('age %d (%+.3f, %+.3f)' % b for b in both) or 'none'))
    print('N6: PLAIN at age 36: %.3f (asked: 10.9 to 11.1); at age 10: %.3f ("almost 13 1/2")' % (a36, annuity(LP, 10)))
    print(); print('THE OTHER FIGURES OF THE PAPER')
    print('p. 598: 6193 born and 5869 buried in five years: %.1f and %.1f a year (he: 1238 and 1174); the difference %.0f (he: 64); 1238 less 348 = %d (he: 890); 890 less 198 = %d (he: 692)' % (6193 / 5, 5869 / 5, 1238 - 1174, 1238 - 348, 890 - 198))
    u18 = sum(T[k] for k in range(1, 18)); o56 = sum(T[k] for k in range(57, 85)) + 107
    print('p. 601: under 18: %d (he: 11997); above 56: %d (he: 3950); together %d (he: 15947); the residue to 34000: %d (he: 18053); half %.1f (he: 9027); 9027 over 34000 = %.4f (he: 9/34, "somewhat more than a quarter")' % (u18, o56, u18 + o56, 34000 - u18 - o56, (34000 - u18 - o56) / 2, 9027 / 34000))
    print('p. 601: a person of 25: %d living, %d of 26: %d to %d, or %.1f to 1 (he: 560 to 7 or 80 to 1)' % (T[25], T[26], T[26], T[25] - T[26], T[26] / (T[25] - T[26])))
    print('p. 601-602: a man of 40 lives 7 years: %d of 47, %d of 40, the difference %d: %.2f to 1 (he: 377 to 68 or 5 1/2 to 1)' % (T[47], T[40], T[40] - T[47], T[47] / (T[40] - T[47])))
    half = T[30] / 2; a = max(k for k in T if T[k] >= half)
    print('p. 602: a person of 30: %d, the half %.1f; the table has %d at %d and %d at %d (he: "between 57 and 58 Years", so 27 to 28 years to live)' % (T[30], half, T[a], a, T[a + 1], a + 1))
    for x, his in ((20, '100 to 1'), (50, '38 to 1')):
        print('p. 602: a man of %d dies not in a year: %d to %d, or %.1f to 1 (%.1f to 1 if the living of %d are set against the dead); he: %s' % (x, T[x + 1], T[x] - T[x + 1], T[x + 1] / (T[x] - T[x + 1]), T[x] / (T[x] - T[x + 1]), x, his))
    for x in range(45, 56): pass
    print('        the ages at which the table gives 38 to 1 within a half: %s' % ', '.join('%d (%.1f)' % (x, T[x + 1] / (T[x] - T[x + 1])) for x in range(2, 84) if abs(T[x + 1] / (T[x] - T[x + 1]) - 38.0) <= 0.5))
    print('p. 603: the logarithm\'s complement: 10 - log10(1.06) = %.6f (he: 9,974694)' % (10 - math.log10(1.06)))
    print('p. 605: two lives of 18 and 35 after 8 years: %d and %d; dead %d and %d (he: 610, 490, 50, 73); %d x %d = %d (he: 298900); %d x %d = %d (he: 3650); the difference %d (he: 295250); living %d and %d (he: 560, 417)'
          % (T[18], T[35], T[18] - T[26], T[35] - T[43], T[18], T[35], T[18] * T[35], T[18] - T[26], T[35] - T[43], (T[18] - T[26]) * (T[35] - T[43]), T[18] * T[35] - (T[18] - T[26]) * (T[35] - T[43]), T[26], T[43]))
    bad = [(k, v, V ** k) for k, v in sorted(PV.items()) if abs(v - V ** k) > 0.00005 + 1e-12]
    print('p. 609: the 52 present values against 1.06 to the power: %d are the power to four places; not so: %s' % (len(PV) - len(bad), '; '.join('%d years %.4f (the power %.5f)' % b for b in bad)))
    N3 = T[10] * T[30] * T[40]; print('p. 609: three lives of 10, 30, 40: %d x %d x %d = %d (he: 661, 531, 445, 156190995)' % (T[10], T[30], T[40], N3))
    for row in THREE:
        t = int(row[0]); d = [int(x) for x in row[1:4]]; mine = [T[10] - T[10 + t], T[30] - T[30 + t], T[40] - T[40 + t]]; prod = mine[0] * mine[1] * mine[2]; pv = float(row[5]); res = float(row[6]); calc = pv * prod / N3
        alt = ''
        if abs(calc - res) > 6e-9:
            want = res * N3 / pv; alt = ' NOT SO: his fourth term asks a product of %.0f (15112 would give %.8f)' % (want, pv * 15112 / N3) if t == 3 else ' NOT SO: his fourth term asks a product of %.0f' % want
        print('   year %d: dead %s (he: %s); the product %d%s; %.4f x %d / %d = %.8f (he: %.8f)%s' % (t, mine, d, prod, (' (he: %s)' % row[4]) if row[4] else '', pv, prod, N3, calc, res, alt))
    print('p. 610: an annuity certain for 90 years: %.4f (he: 16,58); 34000 over 1174 = %.2f (he: "about a 30th part die yearly")' % ((1 - V ** 90) / 0.06, 34000 / 1174))
    print('p. 604: "7 years purchase" is 1 in %.2f, or %.2f in the hundred (he: 14 per cent)' % (7.0, 100 / 7.0))
main()
