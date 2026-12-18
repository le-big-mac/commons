"""AFTER-LOOKS, third set (16 Dec 2026, after the pages were staged): Halley's second paper of the same year ("Some further Considerations on
the Breslaw Bills of Mortality", Phil. Trans. 17, pp. 654-656), read on the scan, says how the work may be shortened: "by Tables of
Logarithms ready computed, to exhibit the Rationes of N to Y in each single Life, for every third, fourth or fifth Year of Age, as occasion
shall require; and these Logarithms being added to the Logarithms of the present Value of Money payable after so many Years, will give a
Series of Numbers, the Sum of which will shew the Value of the Annuity sought."
 1. Its figures from the table: half the born dead in seventeen years (1238 reduced to 616); nearly 15000 persons above 16 and under 45;
    1238 born yearly "little more than a sixth part" of 7000 women.
 2. Would a reckoning by every third, fourth or fifth year give his fifteen prices? Tried in the plainest forms I can think of, all named:
    the yearly terms (present value times the living of the later age over the living of the buyer's) taken at every k-th year from the
    buyer's age and filled in between, (a) by straight lines, (b) by equal ratios (straight lines in the logarithms); the years after the
    last such node up to 84 (i) taken exactly, (ii) left out, (iii) filled by a line falling to nought at 85.
    For each: the fifteen values less his print. A form is worth telling only if it brings his prices from 20 to 70 within his rounding.
usage: looks3.py"""
import os, math
H = os.path.expanduser('~/halley/')
def rd(f): return [l.rstrip('\n').split('\t') for l in open(H + 'data/' + f, encoding='utf-8') if not l.startswith('#') and l.strip()]
T = {int(a): int(v) for a, v in rd('table.tsv')}; ANN = [(int(a), float(v)) for a, v in rd('annuity.tsv')]; HIS = dict(ANN); V = 1.0 / 1.06
print('1. THE SECOND PAPER\'S FIGURES: the table has %d at age 17 (he: "1238 being in that time reduced to 616"; half of 1238 is %d); persons above 16 and under 45 (ages 17 to 44): %d (he: "nearly 15000"); 1238 over 7000 = %.3f, a sixth is %.3f (he: "little more than a sixth part")'
      % (T[17], 1238 // 2, sum(T[a] for a in range(17, 45)), 1238 / 7000.0, 1 / 6.0))
def term(x, t): return V ** t * T[x + t] / T[x] if x + t <= 84 else 0.0
PLAIN = {x: sum(term(x, t) for t in range(1, 85 - x)) for x in HIS}
def short(x, k, how, end):
    last = ((84 - x) // k) * k; s = 0.0
    for j in range(0, last, k):
        a, b = term(x, j), term(x, j + k)
        for i in range(1, k + 1):
            f = i / float(k); s += (a + (b - a) * f) if how == 'lines' else a * (b / a) ** f
    if end == 'exact': s += sum(term(x, t) for t in range(last + 1, 85 - x))
    elif end == 'to nought':
        a = term(x, last); n = 85 - x - last
        s += sum(a * (1 - i / float(n)) for i in range(1, n))
    return s
print(); print('2. BY EVERY k-TH YEAR: his print less the shortened sum, at his fifteen ages; then the greatest difference over the eleven ages 20 to 70, and how many of the eleven are within 0.005')
print('   %-46s %s' % ('the form', ' '.join('%6d' % x for x, h in ANN)))
print('   %-46s %s' % ('the exact yearly sum to 84', ' '.join('%+6.3f' % (h - PLAIN[x]) for x, h in ANN)))
best = None
for k in (3, 4, 5):
    for how in ('lines', 'ratios'):
        for end in ('exact', 'left out', 'to nought'):
            d = {x: h - short(x, k, how, end) for x, h in ANN}; old = [d[x] for x in range(20, 71, 5)]; mx = max(abs(v) for v in old); n5 = sum(abs(v) <= 0.005 for v in old)
            nm = 'every %d years, by %s, the end %s' % (k, how, end)
            print('   %-46s %s   | %.3f, %d of 11' % (nm, ' '.join('%+6.3f' % d[x] for x, h in ANN), mx, n5))
            if best is None or mx < best[0]: best = (mx, nm, n5)
print('   the nearest of these eighteen forms over 20 to 70: %s (greatest difference %.3f, %d of 11 within 0.005); the exact sum: greatest %.3f' % (best[1], best[0], best[2], max(abs(HIS[x] - PLAIN[x]) for x in range(20, 71, 5))))
