# adds up the counts of my runs by kind
import re, glob, ast
def load(fn):
    out = {}
    for ln in open(fn):
        ln = ln.rstrip()
        if ln.startswith('failures:'): out['failures'] = ln; continue
        m = re.match(r"^(\(.*\)|[^(].*?) (\d+)$", ln)
        if m: out[m.group(1)] = int(m.group(2))
        else: out.setdefault('other lines', []).append(ln)
    return out
def total(files, label):
    tot = {}; fl = []
    for fn in files:
        o = load(fn); fl.append(o.get('failures'))
        for k, v in o.items():
            if isinstance(v, int): tot[k] = tot.get(k, 0) + v
    print("==", label, files, "failures lines:", fl)
    return tot
t = total(sorted(glob.glob('t_l3-1*.out')), 'Lemma 3')
kinds = sorted(set(ast.literal_eval(k)[1] for k in t if k.startswith("('dec'")))
for kd in kinds:
    g = lambda what: t.get(str((what, kd)), 0)
    print("  %-30s decorations %6d  pairs %6d  positive share %5d  with e>=1 %4d  equality in (i) %5d  in (ii) %4d  right side positive, left 0: %d" % (kd, g('dec'), g('pair'), g('pos'), g('pos e>=1'), g('eq (i)'), g('eq (ii)'), g('rhs pos, lhs 0')))
print("  all kinds: decorations %d, pairs %d, positive %d, e>=1 %d, eq (i) %d, eq (ii) %d" % tuple(sum(t.get(str((w, kd)), 0) for kd in kinds) for w in ('dec', 'pair', 'pos', 'pos e>=1', 'eq (i)', 'eq (ii)')))
t = total(sorted(glob.glob('t_A-2*.out')), 'Lemma 1, 2, Theorem A')
for k in sorted(t): print("  ", k, t[k])
for fn in sorted(glob.glob('t_A-2*.out')):
    for ln in open(fn):
        if ln.startswith('max'): print("   ", fn, ln.strip())
t = total(sorted(glob.glob('t_C-3*.out')), 'Proposition C')
for k in sorted(t): print("  ", k, t[k])
