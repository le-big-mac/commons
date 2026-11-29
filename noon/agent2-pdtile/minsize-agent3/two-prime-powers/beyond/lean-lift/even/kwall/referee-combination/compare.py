# Referee: compare my rows with the author's, row by row, exactly.  The author's program is imported as it is
# (it prints its own lines; it writes nothing); my rows come from mytable.py.
import sys, io, contextlib, importlib.util
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-combination')
import mytable as M
def author(mode, u):
    sys.argv = ['combine_all.py', mode, u]
    spec = importlib.util.spec_from_file_location('combine_all_' + mode + u.replace('/', '_'),
                                                  '/home/agent3/lean/lift-check/even/kwall/mine/combine_all.py')
    mod = importlib.util.module_from_spec(spec)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        spec.loader.exec_module(mod)
    return mod
for mode, u, mine in [('D', '218474/10000000', dict(xmode='W1', gmode='D', umode='W2')),
                      ('crude', '218474/10000000', dict(xmode='W1', gmode='prod', umode='W2')),
                      ('D', 'none', dict(xmode='W1', gmode='D', umode='W3')),
                      ('crude', 'none', dict(xmode='W1', gmode='prod', umode='W3'))]:
    A = author(mode, u)
    for flat in (False, True):
        rs = M.rows(flat_tail=flat, **mine)
        assert len(rs) == len(A.ROWS)
        nd = 0; worst = 0; first = None; ndP = 0; ndfield = {}
        for r in rs:
            p = A.ROWS[r.label]
            for name, a, b in [('t1', r.t1, p['t']), ('U', r.U, p['U']), ('zeta', r.zeta, p['cc']), ('g', r.g, p['g']),
                               ('Phi', r.phi, p['Phi']), ('P', r.P, A.Pv(p)), ('R', M.R_at(r, M.KP), A.Rv(p, A.kp))]:
                if a != b:
                    nd += 1; ndfield[name] = ndfield.get(name, 0) + 1
                    if abs(a - b) > worst: worst = abs(a - b); first = (r.label, name, float(a), float(b))
        print('author %-5s %-16s | my X^B tail %s: rows %d, entries that differ (exactly) %d %s, largest difference %.3e %s' % (
            mode, u, 'flat 0.156289' if flat else 'xi(n)+0.118569', len(rs), nd, ndfield, float(worst), first))
    assert A.kp == M.KP and A.U1S == M.U1S and A.U2 == M.U2B
