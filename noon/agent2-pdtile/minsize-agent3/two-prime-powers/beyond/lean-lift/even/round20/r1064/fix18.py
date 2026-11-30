s = open('fmt.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
rep("""qs = ["S'", "S'+N'", "S' u N'", "N'", "W(A)+|N'(A)|", "(b)", "(b2)", "(a) under 44444", "(b1) under 44444"]""",
    """qs = ["S'", "S'+N'", "N'", "W(A)+|N'(A)|", "(b)", "(b2)", "(a) under 44444", "(b1) under 44444"]
assert all(max(v for v, _, _ in r["S'+N'"]) == max(v for v, _, _ in r["S' u N'"]) for r in T)""")
rep("""out = ['| quantity | ' + ' | '.join('run %s: largest met (structure of 5, modulus)' % nm for nm, _ in runs) + ' |', '|---|' + '---|' * len(runs)]
def best(r, q, flt=None):
    c = [t for t in r.get(q, []) if flt is None or flt(t[1])]
    if not c: return '—'
    v, st, n = max(c); return '%d (%s, Z_%s)' % (v, st, n)""",
    """out = ['| quantity (largest met; with the structure of 5 and the modulus) | ' + ' | '.join('run %s' % nm for nm, _ in runs) + ' |', '|---|' + '---|' * len(runs)]
def best(r, q, flt=None):
    c = [t for t in r.get(q, []) if flt is None or flt(t[1])]
    if not c: return '—'
    v, st, n = max(c)
    if flt is not None: return '%d' % v
    return '%d (%s, Z_%s)' % (v, st.replace(', ', ',').replace('not one full group of 5', 'not one full group'), n)""")
rep("""open('tbl-ts.md', 'w').write('\\n'.join(out) + '\\n\\n' + ' '.join('Run %s: %s.' % (nm, h(f)) for nm, f in runs) + '\\n')""",
    """open('tbl-ts.md', 'w').write('\\n'.join(out) + '\\n\\n' + ' '.join('Run %s: %s.' % (nm, h(f)) for nm, f in runs) + ' (|S′ ∪ N′| had the same largest values as |S′| + |N′| in every run: asserted by `fmt.py`.)\\n')""")
rep("""out = ['| quantity | ' + ' | '.join('run %s: largest met (where, modulus)' % nm for nm, _ in runs) + ' |', '|---|' + '---|' * len(runs)]""",
    """h0 = h
def h(f):
    l = h0(f)
    return l if l.startswith('multisets checked') else [x for x in rd(f).split('\\n') if x.startswith('multisets checked')][0]
out = ['| quantity (largest met; where; modulus) | ' + ' | '.join('run %s' % nm for nm, _ in runs) + ' |', '|---|' + '---|' * len(runs)]""")
open('fmt.py', 'w').write(s); print('fmt.py changed')
