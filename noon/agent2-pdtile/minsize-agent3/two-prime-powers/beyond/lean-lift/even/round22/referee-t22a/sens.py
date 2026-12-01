# Referee: which rows of the table depend on which number of the "Given" (O, NP, NU, os), and how far each number
# could grow (in steps of 2) before a closed row opens.  The numbers by lemma (LEM) are kept as they are.
import rulelib as R
from rulelib import parts, LIMIT
def PP(a, c):
    v = R.O[a]*R.O[c]*2 - (R.O[a]-R.os_[a])*(R.O[c]-R.os_[c])
    return v//2
R.PP = PP
base = {sp: R.row(sp) for sp in parts}
closed = [sp for sp in parts if base[sp]['row'] <= LIMIT]
def rows_now(): return {sp: R.row(sp)['row'] for sp in parts}
for name, table in (('O', R.O), ('NP', R.NP), ('NU', R.NUodd), ('os', R.os_)):
    for k in sorted(table):
        old = table[k]
        def at(v):
            table[k] = v; r = rows_now(); table[k] = old
            return r
        cap = (R.O[k] - old)//2 if name == 'os' else 10**6        # in steps of 2
        r2 = at(old + 2) if cap >= 1 else base
        ch = [sp for sp in parts if (r2[sp] if cap >= 1 else base[sp]['row']) != base[sp]['row']]
        chc = [sp for sp in ch if sp in closed]
        ok = lambda m: all(at(old + 2*m)[sp] <= LIMIT for sp in closed)
        if cap < 1: lim = 'it is at its trivial value'
        elif ok(cap): lim = 'all closed rows stay closed at every value tried (up to %d)' % (old + 2*cap)
        else:
            a, b = 0, cap
            while b - a > 1:
                m = (a + b)//2
                if ok(m): a = m
                else: b = m
            r = at(old + 2*b); first = [sp for sp in closed if r[sp] > LIMIT]
            lim = 'all closed rows stay closed up to %d; at %d the first to open: %s' % (old + 2*a, old + 2*b, first)
        print('%s(%d) = %d: rows whose number changes if it grows by 2: %d, closed ones among them: %d%s; %s' % (
            name, k, old, len(ch), len(chc), (' ' + str(chc)) if 0 < len(chc) <= 8 else '', lim))
