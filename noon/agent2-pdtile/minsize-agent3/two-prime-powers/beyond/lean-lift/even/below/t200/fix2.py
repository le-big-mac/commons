# fix2.py -- adds to core200.recursion the start of T26 (II) (form='II'): b(1..23) of T24's "Given", b(24) handed in,
# os(r) for r <= 23 the smaller of T24's number and the rule's; sizes from 25.  Used only to compare with the plan's table.
p = 'core200.py'
s = open(p).read()
old = "def recursion(given, NPhigh, NUhigh, top, opt=ALL_ON, both=True, rowfile=None, start=18, check_lists=True, near=True):\n"
new = "def recursion(given, NPhigh, NUhigh, top, opt=ALL_ON, both=True, rowfile=None, start=18, check_lists=True, near=True,\n              form='I', b24=None):\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = """    for r in (15, 17):
        best, bestos, n, took = form_odd(H, r, opt, both=both)
        H.osv[r] = bestos[0]
        assert bestos[0] <= H.bv[r]
        res[('os', r)] = bestos
        took_given |= {(k, t) for k, t in took if not (k == 'os' and t > 13)}
"""
new = """    if form == 'I':
        for r in (15, 17):
            best, bestos, n, took = form_odd(H, r, opt, both=both)
            H.osv[r] = bestos[0]
            assert bestos[0] <= H.bv[r]
            res[('os', r)] = bestos
            took_given |= {(k, t) for k, t in took if not (k == 'os' and t > 13)}
    else:
        assert form == 'II' and start == 25 and b24 is not None
        for r in range(18, 24):
            H.bv[r] = gB[r]
        H.bv[24] = b24
        for r in range(15, 24, 2):
            best, bestos, n, took = form_odd(H, r, opt, both=both)
            H.osv[r] = min(bestos[0], gOS[r]) if r in gOS else bestos[0]
            assert H.osv[r] <= H.bv[r]
            res[('os', r)] = (H.osv[r], bestos[1], bestos[2])
"""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
