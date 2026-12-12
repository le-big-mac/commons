# capfit2.py : the checker's second look, run again by me (after the scores; not part of the sheet).  For three to seven rows, from
# my tables and counts by length: (A) the two groups of middles and the gap between them; (B) the row-2 bites on and off the line,
# the line's own share of the width times the number of rows, and the share above the line's own cut at the other widths;
# (C) at the widths on the line, the cut spread's middle against one flat number; (D) at the widths off the line: the middle,
# the cut spread's and the uncut spread's; the number of lost positions against the line of the six nearest other widths, and
# what the cut would leave; the largest gap between the width's own running sum of the spread and the cut and the uncut one.
import sys
D = '/home/agent2/chomp-rows/'; NB = 1000
def load(R, tab, hist):
    rows = [l.split('\t') for l in open(D + tab).read().split('\n') if l]; T = {}
    for r in rows[1:]:
        b = [tuple(map(int, x.split(':'))) for x in r[2].split()]; T[int(r[0])] = dict(lost=int(r[1]), t2=[t for i, t in b if i == 2], med=int(r[4]), mx=int(r[3]))
    H = {}
    for l in open(D + hist):
        rp, x, v, q = map(int, l.split())
        if rp == R: H.setdefault(x, {})[v] = q
    return T, H
def med_share(vals):
    v = sorted(vals); return v[len(v) // 2]
for R, tab, hist, LO, HI in ((3, 'box6-3.tsv', 'box6-3.hist', 100, 250), (4, 'box6-4.tsv', 'box6-4.hist', 100, 250), (5, 'box6-5.tsv', 'box6-5.hist', 100, 250), (6, 'box6-6.tsv', 'box6-6.hist', 100, 250), (7, 'box7-7.tsv', 'box7-7.hist', 70, 140)):
    T, H = load(R, tab, hist); lev = list(range(LO, HI + 1)); two = [a for a in lev if T[a]['t2']]; oth = [a for a in lev if not T[a]['t2']]; m = lambda a: T[a]['med'] / a
    line = med_share([T[a]['t2'][0] / a for a in two]); on = [a for a in two if T[a]['t2'][0] / a <= 1.2 * line]; off = [a for a in two if a not in on]
    print('%d ROWS, widths %d to %d: %d widths with a row-2 bite (%d on the line, %d off it), %d without' % (R, LO, HI, len(two), len(on), len(off), len(oth)))
    ms = sorted((m(a), a) for a in lev); gaps = sorted(((ms[i + 1][0] - ms[i][0], ms[i][0], ms[i + 1][0], i + 1) for i in range(len(ms) - 1)), reverse=True)
    g = gaps[0]; lowset = set(a for mm_, a in ms[:g[3]])
    print('  A. all %d middles in order: the widest gap is %.4f, between %.4f and %.4f (the next widest: %.4f); below it %d widths, above it %d; the widths below it are %s the row-2 widths on the line' % (len(ms), g[0], g[1], g[2], gaps[1][0], g[3], len(ms) - g[3], 'exactly' if lowset == set(on) else 'NOT exactly'))
    print('     row-2 widths (of %d) that lie below every width without a row-2 bite: %d; the lowest such other width has %.4f' % (len(two), sum(1 for a in two if m(a) < min(m(b) for b in oth)), min(m(b) for b in oth)))
    son = sum(T[a]['t2'][0] / a for a in on) / len(on)
    sh = [sum(q for v, q in H[a].items() if v > int(son * a)) / T[a]['lost'] for a in oth]
    print('  B. the bites on the line leave %.4f to %.4f of the width (mean %.4f; times the rows: %.3f); above that cut at the other widths: %.1f of 100 lost positions on average' % (min(T[a]['t2'][0] / a for a in on), max(T[a]['t2'][0] / a for a in on), son, son * R, 100 * sum(sh) / len(sh)))
    S = [0.0] * (NB + 1)
    for a in oth:
        for v, q in H[a].items(): S[min(NB, v * NB // a)] += q / a ** (R - 2)
    tot = sum(S)
    def cut_middle(c):
        k = min(NB, int(c * NB + 1e-9)); half = sum(S[:k + 1]) / 2; s = 0.0
        for i in range(k + 1):
            s += S[i]
            if s >= half: return (i + 0.5) / NB
    def below(c): return sum(S[:min(NB, int(c * NB + 1e-9)) + 1]) / tot
    flat = sum(m(a) for a in on) / len(on)
    print('  C. at the %d widths on the line: the cut spread\'s middle is %.4f from the width\'s own on average; one flat number (their mean, %.4f) is %.4f from it' % (len(on), sum(abs(cut_middle(T[a]['t2'][0] / a) - m(a)) for a in on) / len(on), flat, sum(abs(flat - m(a)) for a in on) / len(on)))
    def near(a, k=6): return sorted(oth, key=lambda b: (abs(b - a), b))[:k]
    def holds(a): nb = near(a); return (T[a]['lost'] / a ** (R - 2)) / (sum(T[b]['lost'] / b ** (R - 2) for b in nb) / len(nb))
    print('     the number of lost positions against the line of the six nearest other widths: the widths on the line hold %.3f of it on average; the cut would leave %.3f' % (sum(holds(a) for a in on) / len(on), sum(below(T[a]['t2'][0] / a) for a in on) / len(on)))
    sc = [holds(b) for b in oth]; mean_sc = sum(sc) / len(sc); sd = (sum((x - mean_sc) ** 2 for x in sc) / len(sc)) ** 0.5
    print('     (a width without a row-2 bite, held against ITS six nearest others: %.3f on average, spread %.3f)' % (mean_sc, sd))
    def ks(a, cut):
        c = T[a]['t2'][0] / a; k = min(NB, int(c * NB + 1e-9)); own = [0.0] * (NB + 1)
        for v, q in H[a].items(): own[min(NB, v * NB // a)] += q
        to = sum(own); ref_tot = sum(S[:k + 1]) if cut else tot; s1 = s2 = 0.0; worst = 0.0
        for i in range(NB + 1):
            s1 += own[i] / to; s2 += (S[i] if (not cut or i <= k) else 0.0) / ref_tot; worst = max(worst, abs(s1 - s2))
        return worst
    for a in off:
        c = T[a]['t2'][0] / a
        print('  D. off the line: width %d leaves %d (%.2f of the width): its own middle %.4f; the cut spread\'s %.4f; the uncut spread\'s %.4f; the lower group\'s mean %.4f' % (a, T[a]['t2'][0], c, m(a), cut_middle(c), cut_middle(1.0), flat))
        print('       lost positions against the six nearest others: it holds %.3f; the cut would leave %.3f.  The running sums of its spread: at most %.3f from the cut spread\'s, %.3f from the uncut one\'s' % (holds(a), below(c), ks(a, True), ks(a, False)))
    if not off: print('  D. no row-2 bite off the line in these widths')
T, H = load(7, 'box7-7.tsv', 'box7-7.hist'); a = 66; oth = [b for b in range(46, 70) if not T[b]['t2']]
print('SEVEN ROWS, below the scored widths: the bar of %d columns has the row-2 bite %s (%.2f of the width); its middle %.4f; the widths 46 to 69 without a row-2 bite: %.4f to %.4f' % (a, T[a]['t2'], T[a]['t2'][0] / a, T[a]['med'] / a, min(T[b]['med'] / b for b in oth), max(T[b]['med'] / b for b in oth)))
T, H = load(6, 'box6-6.tsv', 'box6-6.hist'); offall = [(b, T[b]['t2'][0], T[b]['t2'][0] / b) for b in range(30, 251) if T[b]['t2'] and T[b]['t2'][0] / b > 1.2 * 0.2850]
print('SIX ROWS, from 30 columns on: row-2 bites off the line: ' + '; '.join('%d leaves %d (%.2f)' % x for x in offall))
T4, H4 = load(4, 'box6-4.tsv', 'box6-4.hist'); T3, H3 = load(3, 'box6-3.tsv', 'box6-3.hist'); T5, H5 = load(5, 'box6-5.tsv', 'box6-5.hist')
for R, TT in ((3, T3), (4, T4), (5, T5)):
    v = [TT[b]['t2'][0] / b for b in range(30, 251) if TT[b]['t2']]; print('%d ROWS, from 30 columns on: the row-2 bites leave %.2f to %.2f of the width' % (R, min(v), max(v)))
