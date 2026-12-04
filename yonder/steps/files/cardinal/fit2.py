"""agent3, 4 Dec 2026.  fit.py for the second sheet, with two things it can add.  As before: for each bird,
least-squares fits of "the checklist has the bird" (1 or 0) on classes, every checklist one row, each fit with a
level of its own for every site (taken out exactly):
   M0: site + winter + month     M1: M0 + snow class     M2: M1 + effort class + half-days class
and, when asked:
   thirds     M2t: M2 + the third of the month the count began in (days 1 to 10, 11 to 20, 21 on)
   temp=DIR   M3:  M2 + the month's mean temperature in the checklist's state, as NOAA gives it (DIR holds
              STATE-MONTH.csv), less that state's and month's mean over the winters used; degrees Fahrenheit.
              With temp= only the checklists of the states that have a series are used, in every fit.
   ssnow      M4:  M3 + the share of the state's used checklists of that month and winter that have snow on the
              ground, less the state's and month's mean of that share over the winters used (needs temp=).
Reads the PRIVATE file that extract2.py made; writes counts and coefficients only.
   halfsites=A|B   only one half of the sites, drawn at random with a fixed seed (B is the other half): two fits that share no site.
   allsnow    a checklist without a snow entry is used too, "no entry" being a snow class of its own (-1).
usage: fit2.py IN.npz OUT.json MONTHS FIRST LAST [thirds] [temp=DIR] [ssnow] [allsnow] [halfsites=A|B]"""
import sys, json, os, re
import numpy as np, scipy.sparse as sp
src, out, months, first, last = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')], int(sys.argv[4]), int(sys.argv[5])
opts = sys.argv[6:]; thirds = 'thirds' in opts; ssnow = 'ssnow' in opts; allsnow = 'allsnow' in opts; halfsites = next((o[10:] for o in opts if o.startswith('halfsites=')), None); assert halfsites in (None, 'A', 'B'); tdir = next((o[5:] for o in opts if o.startswith('temp=')), None); assert all(o in ('thirds', 'ssnow', 'allsnow') or o.startswith('temp=') or o.startswith('halfsites=') for o in opts), opts; assert tdir or not ssnow; assert not (allsnow and ssnow)
D = np.load(src); names = [str(x) for x in D['names']]; codes = [str(x) for x in D['state_codes']]
keep0 = np.isin(D['month'], months) & (D['winter'] >= first) & (D['winter'] <= last)
inhalf = np.ones(len(D['site']), dtype=bool)
if halfsites:                                  # one half of the sites, drawn at random with a fixed seed; B is the other half
    draw = np.random.default_rng(20261204).random(int(D['site'].max()) + 1) < 0.5; inhalf = draw[D['site']] if halfsites == 'A' else ~draw[D['site']]
keep = keep0 & inhalf & ((D['snow'] >= 0) | allsnow) & (D['effort'] >= 0)          # allsnow: a checklist without a snow entry is kept, as a class of its own
temp = None; used_states = None
if tdir:
    series = {}                                 # (state code, month) -> {calendar year: value}
    for fn in sorted(os.listdir(tdir)):
        m = re.fullmatch(r'([A-Z]{2})-(\d+)\.csv', fn); assert m, fn
        rows = [l.strip() for l in open(os.path.join(tdir, fn), encoding='utf-8', errors='replace')]; assert rows[0].startswith('#') and 'Average Temperature' in rows[0] and rows[2] == 'Date,Value', (fn, rows[:3])
        d = {}
        for l in rows[3:]:
            if not l: continue
            a, v = l.split(','); assert int(a[4:]) == int(m.group(2)), (fn, l); d[int(a[:4])] = float(v)
        series[('US-' + m.group(1), int(m.group(2)))] = d
    used_states = sorted({s for s, _ in series}); ok_state = np.isin(D['state'], [codes.index(s) for s in used_states if s in codes]); keep = keep & ok_state
    idx = np.nonzero(keep)[0]; t = np.zeros(len(idx))
    for s in used_states:
        if s not in codes: continue
        for m in months:
            sel = (D['state'][idx] == codes.index(s)) & (D['month'][idx] == m)
            if not sel.any(): continue
            d = series[(s, m)]; yr = lambda w: w if m >= 11 else w + 1; base = np.mean([d[yr(w)] for w in range(first, last + 1)])
            t[sel] = np.array([d[yr(int(w))] for w in D['winter'][idx][sel]]) - base
    temp = t
W = list(range(first, last + 1)); win = D['winter'][keep].astype(int); mon = D['month'][keep].astype(int); snow = np.round(D['snow'][keep].astype(np.float64), 3); eff = np.round(D['effort'][keep].astype(np.float64), 3); half = D['half'][keep].astype(int)
third = np.minimum((D['day'][keep].astype(int) - 1) // 10, 2)
_, site = np.unique(D['site'][keep], return_inverse=True); n = int(keep.sum()); ns = int(site.max()) + 1; birds = D['birds'][keep]
def classes(v): return sorted(set(np.unique(v).tolist()))
SN, EF, HF = classes(snow), classes(eff), classes(half); SN = [0.0] + [s for s in SN if s != 0.0]; assert 0.0 in classes(snow), SN
cols = []; col_names = []
def add(v, levels, tag):                       # one column for every level but the first
    for l in levels[1:]:
        cols.append((v == l).astype(np.float64)); col_names.append('%s=%s' % (tag, l))
add(win, W, 'winter'); add(mon, months, 'month'); n0 = len(cols)
add(snow, SN, 'snow'); n1 = len(cols)
add(eff, EF, 'effort'); add(half, HF, 'half'); n2 = len(cols)
extra = []                                     # (tag, the columns it adds to M2)
if thirds: k = len(cols); add(third, [0, 1, 2], 'third'); extra.append(('M2t', list(range(k, len(cols)))))
if temp is not None: cols.append(temp); col_names.append('temperature'); extra.append(('M3', [len(cols) - 1]))
if ssnow:
    stt = D['state'][keep].astype(int); cell = stt * 100000 + (win - first) * 100 + mon; sm = stt * 100 + mon; has = (snow > 0).astype(np.float64)
    u, inv = np.unique(cell, return_inverse=True); share = (np.bincount(inv, weights=has) / np.bincount(inv))[inv]            # the state's share in that month and winter
    u2, inv2 = np.unique(sm, return_inverse=True); cells = np.unique(np.stack([inv2, inv]), axis=1)                               # each (state, month) with its cells
    cell_share = np.bincount(inv, weights=has) / np.bincount(inv); base = np.bincount(cells[0], weights=cell_share[cells[1]]) / np.bincount(cells[0])
    cols.append(share - base[inv2]); col_names.append('state_snow'); extra.append(('M4', [len(cols) - 2, len(cols) - 1]))
X = sp.csc_matrix(np.column_stack(cols)); del cols
S = sp.csr_matrix((np.ones(n), (np.arange(n), site)), shape=(n, ns)); cnt = np.asarray(S.sum(0)).ravel()
XtS = np.asarray((X.T @ S).todense()); A_all = np.asarray((X.T @ X).todense()) - (XtS / cnt) @ XtS.T
def fit(y, ix):                                # coefficients of the columns ix, the sites taken out
    ix = np.array(ix); b = np.asarray(X[:, ix].T @ y).ravel() - (XtS[ix] / cnt) @ np.asarray(S.T @ y).ravel(); A = A_all[np.ix_(ix, ix)]
    rank = int(np.linalg.matrix_rank(A)); assert rank == len(ix), (rank, len(ix))
    return np.linalg.solve(A, b)
nw = len(W) - 1
R = {'months': months, 'winters': W, 'options': opts, 'states_used': used_states, 'checklists_in_months_and_winters': int(keep0.sum()), 'checklists_used': n, 'sites': ns,
     'snow_values': SN, 'effort_values': EF, 'half_day_values': HF, 'columns': col_names,
     'checklists_by_winter': [int((win == w).sum()) for w in W],
     'snow_share_by_winter': [float((snow[(win == w) & (snow >= 0)] > 0).mean()) if ((win == w) & (snow >= 0)).any() else None for w in W],
     'temperature_by_winter': [float(temp[win == w].mean()) if (win == w).any() else None for w in W] if temp is not None else None,
     'birds': {}}
models = [('M0', list(range(n0))), ('M1', list(range(n1))), ('M2', list(range(n2)))] + [(tag, list(range(n2)) + ix) for tag, ix in extra]
for i, b in enumerate(names):
    y = ((birds >> i) & 1).astype(np.float64); d = {'checklists_with': int(y.sum()), 'share_by_winter': [float(y[win == w].mean()) if (win == w).any() else None for w in W]}
    for tag, ix in models:
        beta = fit(y, ix); d[tag] = {'winter': [0.0] + [float(v) for v in beta[:nw]], 'other': {col_names[k]: float(v) for k, v in zip(ix[nw:], beta[nw:])}}
    R['birds'][b] = d
json.dump(R, open(out, 'w'), indent=1)
print('months', months, '| winters', first, 'to', last, '| options', opts, '| checklists used', n, 'of', int(keep0.sum()), '| sites', ns, '| fits', [t for t, _ in models])
