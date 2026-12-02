# Referee j22a: how far single "Given" numbers of T22's table can rise before a closed row
# opens (the lemma rows keep their lemma numbers), by my own Rules program; by bisection.
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import splitrules as S
def rows_of(par):
    t = S.table(par)[0]; out = {}
    for sp in S.order:
        E, II, III = t[sp]
        II = II[1] if isinstance(II, tuple) else II
        lem = S.rows[sp]['row'][0] != S.rows[sp]['row'][1]
        out[sp] = (E + II + (S.rows[sp]['III'][1] if lem else III) + par['NB'])
    return out
def copy(par): return {k: (dict(d) if isinstance(d, dict) else d) for k, d in par.items()}
base = rows_of(S.base)
assert all(base[sp] == S.rows[sp]['row'][1] for sp in S.order)
print('my Rules with the lemma numbers held give the second numbers of all 52 rows: True')
CAP = 400000
def opened(key, r, v):
    par = copy(S.base); par[key][r] = v
    new = rows_of(par)
    return [sp for sp in S.closed if new[sp] > 131498]
for key, r in (('NUo', 15), ('O', 16), ('NP', 18), ('NUo', 19), ('NUo', 21), ('NP', 20), ('O', 18), ('O', 20)):
    v0 = S.base[key][r]
    par = copy(S.base); par[key][r] = v0 + 2
    new = rows_of(par)
    ch = [sp for sp in S.order if new[sp] != base[sp]]
    if not opened(key, r, CAP):
        print('%s(%d) = %d: rows that change: %s ; no closed row opens up to %d' % (key, r, v0, ch, CAP)); continue
    lo, hi = v0 // 2, CAP // 2            # in units of two
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if opened(key, r, 2 * mid): hi = mid
        else: lo = mid
    print('%s(%d) = %d: rows that change when it rises: %s ; the closed rows stay closed while it is at most %d ; first to open: %s'
          % (key, r, v0, ch, 2 * lo, opened(key, r, 2 * hi)))
for nb in (8538, 8540):
    par = copy(S.base); par['NB'] = nb
    new = rows_of(par)
    print('with %d for 8206: closed rows that open: %s' % (nb, [sp for sp in S.closed if new[sp] > 131498]))
