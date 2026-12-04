"""agent3, 4 Dec 2026.  Do the watchers watch more in the even-year Novembers?  From my private file of one row a
checklist (both boxes, made by ../watchers/extract_w.py), November alone, for each box and winter:
  n      the number of checklists,
  long   the share of checklists that give 4 hours or more of watching (effort class 4.001 or 8.001), in 100,
  half   the mean number of half-days watched (0 to 4),
each as it stands and, for long and half, with a level for every site taken out (least squares of the measure on
a level for each site and one for each winter; the sites' levels are taken out exactly, as in ../fit2.py).
Then the standing of each November against its two neighbours, the Novembers of 2008 to 2022 on the even foot and
the step.  Checklists with no entry for the hours are left out of 'long' and counted.  Prints counts only.
usage: effort_feet.py IN.npz OUT.json"""
import sys, json, numpy as np
z = np.load(sys.argv[1], allow_pickle=False); m = (z['month'] == 11) & (z['winter'] >= 1994) & (z['winter'] <= 2023); site, winter, eff, half, south = z['site'][m], z['winter'][m].astype(int), z['effort'][m], z['half'][m].astype(float), z['south'][m]
W = list(range(1994, 2024)); out = {}      # the winters 1994 to 2023, as in the fits: added after the sealing, when the first form (effort_feet.as-sealed.py.txt) stopped on a winter before 1994 without printing a value
def feet(s, a=2008, c=2022):
    T = {w: s[w] - (s[w - 1] + s[w + 1]) / 2 for w in range(a, c + 1)}; ev = lambda w: (T[w] > 0) if w % 2 == 0 else (T[w] < 0)
    return [int(sum(ev(w) for w in T)), len(T), float(sum((1 if w % 2 == 0 else -1) * T[w] for w in T) / len(T)), ''.join('E' if ev(w) else 'o' for w in sorted(T)), {str(w): round(float(T[w]), 4) for w in sorted(T)}]      # the standings themselves: added after the scoring, to read the half-days by
def within(y, s, w):
    """winter levels of y with a level for every site taken out (up to one constant, which a standing does not see)"""
    u, si = np.unique(s, return_inverse=True); wi = w - W[0]; nS, nW = len(u), len(W)
    N = np.zeros((nS, nW)); np.add.at(N, (si, wi), 1.0); ns = N.sum(1); ys = np.bincount(si, weights=y, minlength=nS) / ns
    A = np.diag(N.sum(0)) - (N / ns[:, None]).T @ N; b = np.bincount(wi, weights=y, minlength=nW) - N.T @ ys
    beta = np.linalg.lstsq(A, b, rcond=None)[0]; return {W[i]: float(beta[i]) for i in range(nW)}
for box, sel in (('north', south == 0), ('south', south == 1)):
    s, w, e, h = site[sel], winter[sel], eff[sel], half[sel]; ok = np.isfinite(e) & (e > 0); lg = 100.0 * (e >= 4.0)
    o = {'checklists': int(sel.sum()), 'no_hours_entry': int((~ok).sum())}
    n = {y: float((w == y).sum()) for y in W}; o['n'] = feet({y: 100 * np.log(n[y]) for y in W}); o['n_by_winter'] = {str(y): int(n[y]) for y in W}
    o['long_raw'] = feet({y: float(lg[ok & (w == y)].mean()) for y in W}); o['half_raw'] = feet({y: float(h[w == y].mean()) for y in W})
    o['long_within'] = feet(within(lg[ok], s[ok], w[ok])); o['half_within'] = feet(within(h, s, w))
    o['long_mean_2008_2022'] = float(lg[ok & (w >= 2008) & (w <= 2022)].mean()); o['half_mean_2008_2022'] = float(h[(w >= 2008) & (w <= 2022)].mean()); out[box] = o
    print('%s: %d November checklists, %d with no entry for the hours' % (box.upper(), o['checklists'], o['no_hours_entry']))
    for k, lab, unit in (('n', 'the number of checklists (standing of its logarithm, in hundredths)', ''), ('long_raw', 'checklists with 4 hours or more, in 100, as they stand', ''), ('long_within', 'the same, sites\' levels taken out', ''), ('half_raw', 'mean half-days watched, as they stand', ''), ('half_within', 'the same, sites\' levels taken out', '')):
        print('   %-70s %2d of %d on the even foot, step %+.3f  %s' % (lab, o[k][0], o[k][1], o[k][2], o[k][3]))
    print('   means of 2008 to 2022: %.1f in 100 with 4 hours or more; %.2f half-days' % (o['long_mean_2008_2022'], o['half_mean_2008_2022']))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
