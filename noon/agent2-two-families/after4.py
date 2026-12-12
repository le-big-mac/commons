# after4.py : two late findings of the checker (its last look, L1 and L2), counted again from files of my own.
# usage: python -I after4.py PERD LEVELS.tsv N LO HI   (PERD.cnt.u32 and PERD.maxc.u16 are written by sieve2d.c: for each width
# LO..HI and each length d of the fourth row, the number of lost positions with that d and the longest third row among them)
import sys
import numpy as np
perd, levels, N, LO, HI = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
cnt = np.fromfile(perd + '.cnt.u32', dtype=np.uint32).reshape(-1, N + 1).astype(np.int64); mxc = np.fromfile(perd + '.maxc.u16', dtype=np.uint16).reshape(-1, N + 1).astype(np.int64)
assert cnt.shape == (HI - LO + 1, N + 1) and mxc.shape == cnt.shape
L = {}
rows = open(levels).read().split('\n'); head = rows[0].split('\t')
for r in rows[1:]:
    if r:
        f = r.split('\t'); L[int(f[0])] = dict(zip(head[1:], map(int, f[1:])))
for a in range(LO, HI + 1): assert cnt[a - LO].sum() == L[a]['lost'] and cnt[a - LO, a + 1:].sum() == 0, a
print('The files hold the widths %d to %d; at each the numbers by length add up to the table\'s number of lost positions.' % (LO, HI))
TOP = 0.43
print()
print('A (last look, L2). ONE LENGTH OF THE FOURTH ROW AT TWO NEIGHBOURING WIDTHS: the %d pairs of widths a, a+1 from %d to %d; every length d under %.2f a;' % (HI - LO, LO, HI, TOP))
print('  "apart by more than a tenth" means: the two numbers of lost positions differ by more than a tenth of the larger of them.')
bands = ((0.0, 0.1), (0.1, 0.2), (0.2, 0.3), (0.3, 0.4), (0.4, TOP)); T = np.zeros((len(bands), 4), dtype=np.int64)
for a in range(LO, HI):
    x = cnt[a - LO]; y = cnt[a + 1 - LO]
    for i, (u, v) in enumerate(bands):
        d0 = int(np.ceil(u * a - 1e-9)); d1 = int(np.ceil(v * a - 1e-9))
        p = x[d0:d1]; q = y[d0:d1]; big = np.maximum(p, q); df = np.abs(p - q)
        T[i] += (len(p), int((df == 0).sum()), int((10 * df > big).sum()), int((2 * df > big).sum()))
print('  fourth row, as a share of the width | cases | of 100: the same number at both | apart by more than a tenth | apart by more than half')
for i, (u, v) in enumerate(bands):
    print('  %.2f to %.2f | %d | %.1f | %.1f | %.1f' % (u, v, T[i][0], 100 * T[i][1] / T[i][0], 100 * T[i][2] / T[i][0], 100 * T[i][3] / T[i][0]))
print()
print('B (last look, L1). LENGTHS THAT A NARROWER BAR HAS LEFT.  If the bar of k columns has its winning first bite in row 4, leaving (k,k,k,d),')
print('  then at every wider width a lost position with a fourth row of d has a third row shorter than k (else a bite in row 1 at column k+1 leaves (k,k,k,d)).')
bar4 = {L[k]['row4_t']: k for k in L if L[k]['row4_t'] >= 0}; assert len(bar4) == sum(1 for k in L if L[k]['row4_t'] >= 0)
cases = broken = 0; n_len = n_such = thin = thin_such = 0; sum_such = sum_other = 0; ratio = []; empty_such = 0
single = {}
for a in range(LO, HI + 1):
    x = cnt[a - LO]; m = mxc[a - LO]; q = int(TOP * a)
    such = np.zeros(q, dtype=bool)
    for d in range(q):
        k = bar4.get(d)
        if k is not None and k < a:
            such[d] = True; cases += 1; broken += (x[d] > 0 and m[d] >= k); empty_such += x[d] == 0
    xs = x[:q]
    n_len += q; n_such += int(such.sum()); sum_such += int(xs[such].sum()); sum_other += int(xs[~such].sum()); t_ = xs < 50; thin += int(t_.sum()); thin_such += int((t_ & such).sum())
    single[a] = (q, int(such.sum()), xs[such].mean(), xs[~such].mean(), int(t_.sum()), int((t_ & such).sum()))
print('  widths %d to %d, lengths d under %.2f a: %d cases of a width and a length; left by a narrower bar\'s row-4 bite: %d (%.1f of 100)' % (LO, HI, TOP, n_len, n_such, 100 * n_such / n_len))
print('  the bound (third row shorter than k) holds in %d of %d cases; such a length with no lost position at all: %d cases' % (cases - broken, cases, empty_such))
print('  lost positions for one length, on average: %.0f at such a length, %.0f at the others; of all lost positions under %.2f a, %.2f of 100 lie at such lengths' % (sum_such / n_such, sum_other / (n_len - n_such), TOP, 100 * sum_such / (sum_such + sum_other)))
print('  lengths that hold fewer than 50 lost positions: %d cases, of which left by a narrower bar\'s row-4 bite: %d' % (thin, thin_such))
ks = sorted(k for k in L if L[k]['row4_t'] >= 0 and k >= 1000); r_ = [L[k]['row4_t'] / k for k in ks]
print('  the bars of 1,000 columns and more with the bite in row 4 (%d bars): the fourth row it leaves is from %.3f to %.3f of the bar\'s width, on average %.3f' % (len(ks), min(r_), max(r_), sum(r_) / len(r_)))
for a in (5990, 5994):
    if a in single:
        s = single[a]; print('  width %d alone: lengths under %.2f a: %d; such lengths: %d; lost positions for one length: %.0f at such, %.0f at the others; lengths with fewer than 50: %d, of which such: %d' % (a, TOP, s[0], s[1], s[2], s[3], s[4], s[5]))
