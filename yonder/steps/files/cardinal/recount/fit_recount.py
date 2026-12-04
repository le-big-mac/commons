# The fits of the brief, sites taken out by algebra (Frisch-Waugh-Lovell): with D the sites' indicator columns and X the
# other columns, the coefficients of X solve  (X'X - X'D (D'D)^-1 D'X) b = X'y - X'D (D'D)^-1 D'y ,
# which is the least-squares fit of y on X and a level for every site.  D'D is diagonal (checklists a site).
# usage: fit_recount.py COMPACT_NPZ NOAA_DIR OUT_JSON
import sys, os, json
import numpy as np
import scipy.sparse as sp

npz, noaa, outjson = sys.argv[1:4]
z = np.load(npz)
loc = z['loc']; state = z['state']; month = z['month'].astype(np.int64); winter = z['winter'].astype(np.int64)
snow = z['snow']; effort = z['effort']; half = z['half'].astype(np.int64)
card = z['card'].astype(np.float64); junc = z['junc'].astype(np.float64); states = [str(s) for s in z['states']]
N = len(loc)
WINTERS = list(range(1994, 2024))
used = np.isfinite(snow) & np.isfinite(effort)
print('checklists in the box, Nov-Apr, winters 1994-2023:', N, '; with a snow and an effort entry:', int(used.sum()))
print('  no snow entry:', int((~np.isfinite(snow)).sum()), '; no effort entry:', int((~np.isfinite(effort)).sum()))

# ---- temperature: statewide monthly values, less the state's and month's mean over the thirty winters
T = {}
for f in sorted(os.listdir(noaa)):
    st, m = f[:-4].split('-')
    with open(os.path.join(noaa, f), encoding='utf-8', errors='replace') as fh:
        lines = fh.read().splitlines()
    assert lines[2].strip() == 'Date,Value', (f, lines[2])
    d = {}
    for l in lines[3:]:
        if l.strip():
            a, b = l.split(',')
            assert int(a[4:]) == int(m), (f, a)
            d[int(a[:4])] = float(b)
    T[('US-' + st, int(m))] = d
file_states = sorted({k[0] for k in T})
assert len(file_states) == 18 and len(T) == 108
print('states with files:', file_states)


def temperature(baseline):
    """per checklist: value for its state, month and calendar year, less the mean; nan where the state has no file"""
    tab = np.full((len(states), 13, 2025 - 1994 + 1), np.nan)
    for (st, m), d in T.items():
        if st not in states:
            print('no checklist of', st)
            continue
        if baseline == 'winters':      # Nov, Dec: years 1994..2023; Jan..Apr: years 1995..2024
            yrs = range(1994, 2024) if m >= 11 else range(1995, 2025)
        else:                          # the other reading: calendar years 1994..2023 for every month
            yrs = range(1994, 2024)
        base = float(np.mean([d[y] for y in yrs]))
        for y in range(1994, 2025):
            if y in d:
                tab[states.index(st), m, y - 1994] = d[y] - base
    calyear = winter + (month < 11)
    return tab[state, month, calyear - 1994]


temp = temperature('winters')
temp_alt = temperature('calendar')
in18 = np.isin(state, [states.index(s) for s in file_states if s in states])
assert np.isfinite(temp[in18]).all() and not np.isfinite(temp[~in18]).any()

FACT = {'winter': winter, 'month': month, 'snow': snow, 'effort': effort, 'half': half}
REF = {'winter': 1994, 'snow': 0.0}


def design(sel, names, tempvec=None):
    """sparse indicator columns of the named classes over the selected checklists, one level of each left out"""
    n = int(sel.sum())
    rows = []; cols = []; vals = []; labels = []
    p = 0
    for nm in names:
        if nm == 'temp':
            rows.append(np.arange(n)); cols.append(np.full(n, p)); vals.append(tempvec[sel]); labels.append(('temp', None))
            p += 1
            continue
        v = FACT[nm][sel]
        lev, inv = np.unique(v, return_inverse=True)
        counts = np.bincount(inv)
        ref = REF.get(nm, lev[0])
        r = int(np.nonzero(lev == ref)[0][0])
        if nm == 'winter':
            assert list(lev) == WINTERS, lev
        print(f'    {nm}: levels {[float(x) if nm in ("snow", "effort") else int(x) for x in lev]}, counts {counts.tolist()}, left out {ref}')
        newcol = np.full(len(lev), -1)
        k = 0
        for j in range(len(lev)):
            if j != r:
                newcol[j] = p + k; k += 1
                labels.append((nm, float(lev[j]) if nm in ('snow', 'effort') else int(lev[j])))
        keep = inv != r
        rows.append(np.nonzero(keep)[0]); cols.append(newcol[inv[keep]]); vals.append(np.ones(int(keep.sum())))
        p += k
    X = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, p))
    return X, labels


def normal_eq(sel, X, ys):
    """the site-free normal equations for each y"""
    u, g = np.unique(loc[sel], return_inverse=True)
    S = len(u); n = len(g)
    cnt = np.bincount(g, minlength=S).astype(np.float64)
    D = sp.csr_matrix((np.ones(n), (np.arange(n), g)), shape=(n, S))
    Sx = np.asarray((D.T @ X).todense())                 # sums of each column over each site
    A = np.asarray((X.T @ X).todense()) - Sx.T @ (Sx / cnt[:, None])
    bs = []
    for y in ys:
        Sy = np.bincount(g, weights=y, minlength=S)
        bs.append(np.asarray(X.T @ y).ravel() - Sx.T @ (Sy / cnt))
    return A, bs, S, int((cnt >= 2).sum())


def solve(A, b, labels, names):
    """coefficients of the model that holds the named classes; returns dict label -> coefficient"""
    idx = [i for i, (nm, _) in enumerate(labels) if nm in names]
    As = A[np.ix_(idx, idx)]
    ev = np.linalg.eigvalsh(As)
    assert ev[0] > 1e-9 * ev[-1], ('not of full rank', names, ev[:3])
    beta = np.linalg.solve(As, b[idx])
    resid = np.abs(As @ beta - b[idx]).max()
    print(f'      {"+".join(names)}: {len(idx)} columns, condition {ev[-1] / ev[0]:.3g}, largest equation residual {resid:.2e}')
    return {labels[i]: float(bv) for i, bv in zip(idx, beta)}


def winter_effects(coef):
    return [0.0] + [coef[('winter', w)] for w in WINTERS[1:]]


M0 = ['winter', 'month']; M1 = M0 + ['snow']; M2 = M1 + ['effort', 'half']; M3 = M2 + ['temp']
out = {}

# ---- "winter": December, January, February together
print('\nPART winter (Dec-Feb)')
sel = used & np.isin(month, [12, 1, 2])
X, labels = design(sel, M2)
A, (bc, bj), S, S2 = normal_eq(sel, X, [card[sel], junc[sel]])
print('  used checklists', int(sel.sum()), '; sites', S, '; sites with two or more', S2)
print('  used checklists by winter:', np.bincount(winter[sel] - 1994, minlength=30).tolist())
sw = winter[sel]; ss = snow[sel] > 0
share = [float(ss[sw == w].mean()) for w in WINTERS]
part = {'checklists_used': int(sel.sum()), 'sites': S, 'snow_share': share}
for bird, b in (('cardinal', bc), ('junco', bj)):
    print('   ', bird)
    c0 = solve(A, b, labels, M0); c1 = solve(A, b, labels, M1); c2 = solve(A, b, labels, M2)
    part[bird] = {'M0': winter_effects(c0), 'M1': winter_effects(c1), 'M2': winter_effects(c2),
                  'snow_coefficients_M2': {'%g' % lv: c2[(nm, lv)] for (nm, lv) in labels if nm == 'snow'}}
    print('      M2 other coefficients:', {f'{nm}:{lv}': round(c2[(nm, lv)], 5) for (nm, lv) in labels if nm != 'winter'})
out['winter'] = part

# ---- "months": each of the four alone, no month term
out['months'] = {}
for m in (11, 12, 1, 2):
    print(f'\nPART month {m}')
    sel = used & (month == m)
    X, labels = design(sel, ['winter'])
    A, (bc, bj), S, S2 = normal_eq(sel, X, [card[sel], junc[sel]])
    print('  used checklists', int(sel.sum()), '; sites', S, '; sites with two or more', S2)
    print('  used checklists by winter:', np.bincount(winter[sel] - 1994, minlength=30).tolist())
    out['months'][str(m)] = {'checklists_used': int(sel.sum()),
                             'cardinal_M0': winter_effects(solve(A, bc, labels, ['winter'])),
                             'junco_M0': winter_effects(solve(A, bj, labels, ['winter']))}

# ---- "temperature": December to February, the eighteen states
print('\nPART temperature (Dec-Feb, eighteen states)')
sel = used & np.isin(month, [12, 1, 2]) & in18
X, labels = design(sel, M3, temp)
A, (bc,), S, S2 = normal_eq(sel, X, [card[sel]])
print('  used checklists', int(sel.sum()), '; sites', S, '; sites with two or more', S2)
print('  used checklists by winter:', np.bincount(winter[sel] - 1994, minlength=30).tolist())
print('  temperature over these checklists: mean %.3f, sd %.3f, min %.1f, max %.1f' % (
    temp[sel].mean(), temp[sel].std(), temp[sel].min(), temp[sel].max()))
c0 = solve(A, bc, labels, M0); c2 = solve(A, bc, labels, M2); c3 = solve(A, bc, labels, M3)
out['temperature'] = {'checklists_used': int(sel.sum()),
                      'cardinal': {'M0': winter_effects(c0), 'M2': winter_effects(c2), 'M3': winter_effects(c3),
                                   'temperature_coefficient_M3': c3[('temp', None)]}}
print('  temperature coefficient M3:', c3[('temp', None)])

# the other reading of the mean (calendar years 1994-2023 for every month): how far does M3 move?
Xa, la = design(sel, M3, temp_alt)
Aa, (ba,), _, _ = normal_eq(sel, Xa, [card[sel]])
c3a = solve(Aa, ba, la, M3)
dw = np.abs(np.array(winter_effects(c3a)) - np.array(winter_effects(c3))).max()
print('  other mean (calendar years 1994-2023): largest change of an M3 winter effect %.2e, temperature coefficient %.6g' % (
    dw, c3a[('temp', None)]))

# sites whose used checklists carry more than one state code
pairs = np.unique(np.stack([loc[used], state[used]], axis=1), axis=0)
print('\nsites with more than one state code among used checklists:', int((np.bincount(pairs[:, 0]) > 1).sum()))

with open(outjson, 'w') as fh:
    json.dump(out, fh, indent=1)
print('written', outjson)
for part in ('winter', 'temperature'):
    for bird in ('cardinal', 'junco'):
        if bird in out[part]:
            for k, v in out[part][bird].items():
                if isinstance(v, list):
                    print(part, bird, k, ' '.join('%.4f' % x for x in v))
                else:
                    print(part, bird, k, v)
print('snow share', ' '.join('%.3f' % x for x in out['winter']['snow_share']))
for m in out['months']:
    for k in ('cardinal_M0', 'junco_M0'):
        print('month', m, k, ' '.join('%.4f' % x for x in out['months'][m][k]))
