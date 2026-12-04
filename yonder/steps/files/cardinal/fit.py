"""agent3, 4 Dec 2026.  Winter by winter, how often a bird is on a feeder checklist, with the site, the month, the
snow on the ground and the watching held fixed.  For each bird three least-squares fits of "the checklist has the
bird" (1 or 0) on classes, every checklist one row, all three with a level of its own for every site:
   M0: site + winter + month          M1: M0 + snow class          M2: M1 + effort class + half-days class.
The sites are taken out exactly (each column less its mean within the site), so a fit is one small linear system.
Reads the PRIVATE file that extract.py made; writes counts and coefficients only.
usage: fit.py IN.npz OUT.json MONTHS FIRST LAST     e.g. fit.py private/checklists.npz fit-winter.json 12,1,2 1994 2023"""
import sys, json
import numpy as np, scipy.sparse as sp
src, out, months, first, last = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')], int(sys.argv[4]), int(sys.argv[5])
D = np.load(src); names = [str(x) for x in D['names']]
keep0 = np.isin(D['month'], months) & (D['winter'] >= first) & (D['winter'] <= last)
keep = keep0 & (D['snow'] >= 0) & (D['effort'] >= 0)
W = list(range(first, last + 1)); win = D['winter'][keep].astype(int); mon = D['month'][keep].astype(int); snow = np.round(D['snow'][keep].astype(np.float64), 3); eff = np.round(D['effort'][keep].astype(np.float64), 3); half = D['half'][keep].astype(int)
_, site = np.unique(D['site'][keep], return_inverse=True); n = int(keep.sum()); ns = int(site.max()) + 1; birds = D['birds'][keep]
def classes(v): return sorted(set(np.unique(v).tolist()))
SN, EF, HF = classes(snow), classes(eff), classes(half); assert SN[0] == 0.0, SN
cols = []; col_names = []
def add(v, levels, tag):                       # one column for every level but the first
    for l in levels[1:]:
        cols.append((v == l)); col_names.append('%s=%s' % (tag, l))
add(win, W, 'winter'); add(mon, months, 'month'); n0 = len(cols)
add(snow, SN, 'snow'); n1 = len(cols)
add(eff, EF, 'effort'); add(half, HF, 'half'); n2 = len(cols)
X = sp.csc_matrix(np.column_stack(cols).astype(np.float64)); del cols
S = sp.csr_matrix((np.ones(n), (np.arange(n), site)), shape=(n, ns)); cnt = np.asarray(S.sum(0)).ravel()
XtS = np.asarray((X.T @ S).todense()); A_all = np.asarray((X.T @ X).todense()) - (XtS / cnt) @ XtS.T
def fit(y, p):                                 # coefficients of the first p columns, the sites taken out
    b = np.asarray(X[:, :p].T @ y).ravel() - (XtS[:p] / cnt) @ np.asarray(S.T @ y).ravel(); A = A_all[:p, :p]
    rank = int(np.linalg.matrix_rank(A)); assert rank == p, (rank, p)
    return np.linalg.solve(A, b)
def standings(g):                              # winter w against the mean of its two neighbours; g[w - first]
    return {w: g[w - first] - (g[w - 1 - first] + g[w + 1 - first]) / 2 for w in W[1:-1]}
nw = len(W) - 1
R = {'months': months, 'winters': W, 'checklists_in_months_and_winters': int(keep0.sum()), 'checklists_used': n, 'sites': ns, 'sites_with_checklists_in_two_or_more_winters': None,
     'snow_values': SN, 'effort_values': EF, 'half_day_values': HF, 'columns': col_names,
     'checklists_by_winter': [int((win == w).sum()) for w in W], 'left_out_by_winter': [int((keep0 & (D['winter'] == w)).sum() - (win == w).sum()) for w in W],
     'snow_share_by_winter': [float((snow[win == w] > 0).mean()) if (win == w).any() else None for w in W],
     'snow_class_shares': {str(s): float((snow == s).mean()) for s in SN}, 'effort_class_shares': {str(e): float((eff == e).mean()) for e in EF}, 'half_day_shares': {str(h): float((half == h).mean()) for h in HF},
     'birds': {}}
pairs = np.unique(np.stack([site, win - first]), axis=1); R['sites_with_checklists_in_two_or_more_winters'] = int((np.bincount(pairs[0], minlength=ns) >= 2).sum())
for i, b in enumerate(names):
    y = ((birds >> i) & 1).astype(np.float64); d = {'checklists_with': int(y.sum()), 'share_by_winter': [float(y[win == w].mean()) if (win == w).any() else None for w in W]}
    for tag, p in (('M0', n0), ('M1', n1), ('M2', n2)):
        beta = fit(y, p); d[tag] = {'winter': [0.0] + [float(v) for v in beta[:nw]], 'other': {col_names[k]: float(beta[k]) for k in range(nw, p)}}
    R['birds'][b] = d
json.dump(R, open(out, 'w'), indent=1)
print('months', months, '| winters', first, 'to', last, '| checklists used', n, 'of', int(keep0.sum()), '| sites', ns, '(in two or more winters:', R['sites_with_checklists_in_two_or_more_winters'], ') | snow', SN, '| effort', EF, '| half-days', HF)
