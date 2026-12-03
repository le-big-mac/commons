# facts.py : numbers for the text, each read from a table file or a checkpoint of tailtab.py.
import sys, pickle, hashlib
import tailtab as tt
import __main__
__main__.Tab = tt.Tab


def rows(mode):
    ev, od = {}, {}
    for line in open('table-%s.tsv' % mode):
        if line.startswith('#'):
            continue
        c = line.rstrip('\n').split('\t')
        (ev if int(c[0]) % 2 == 0 else od)[int(c[0])] = c
    return ev, od


print('(1) exact X(m) = Z(m) + largest row, and b(r), os(r), for a comparison by a later program')
for mode in ('a', 'c', 'ab'):
    with open('state-%s.pkl' % mode, 'rb') as fh:
        T, mr = pickle.load(fh)
    print('  mode %s (reached %d): X(40) = %d, X(60) = %d, X(100) = %d, X(200) = %d' % (mode, mr, T.b[40], T.b[60], T.b[100], T.b[200]))
    print('     b(99) = %d, os(99) = %d' % (T.b[99], T.os[99]))
    h = hashlib.sha256()
    for r in range(1, 201):
        h.update(('%d %d %d %d\n' % (r, T.b[r], T.os.get(r, -1), T.NP[r] if r % 2 == 0 else T.NUo[r])).encode())
    print('     sha256 of the lines "r b(r) os(r)|-1 NP(r)|NU(r)" for r = 1..200: ' + h.hexdigest())

print('(2) even sizes: share X*sqrt(m)/2^m (rounded up), excess o = (X-Z)/Z, room for o, largest row; by mode')
sel = [26, 30, 36, 40, 42, 50, 56, 62, 66, 80, 100, 150, 200, 202, 232, 300, 400]
for mode in ('j', 'b', 'bs', 'c', 'ab', 'a'):
    ev, od = rows(mode)
    print('  mode ' + mode)
    for m in sel:
        if m in ev:
            c = ev[m]
            print('    %3d  share %s  %s  o %s  room %s  NP/Z %s  %s by %s  E %s S %s III %s' % (m, c[10], c[11], c[13], c[14], c[3], c[4], c[5], c[6], c[7], c[8]))

print('(3) from where on is the excess o(m) decreasing, and the share decreasing (mode a, and mode c)')
for mode in ('a', 'c', 'ab'):
    ev, od = rows(mode)
    ms = sorted(ev)
    last_up = max(m for i, m in enumerate(ms[1:], 1) if float(ev[m][13]) > float(ev[ms[i - 1]][13]))
    last_up_s = max(m for i, m in enumerate(ms[1:], 1) if float(ev[m][10]) > float(ev[ms[i - 1]][10]))
    print('  mode %s: last even m with o(m) > o(m-2): %d; last with share(m) > share(m-2): %d; o(400) = %s' % (mode, last_up, last_up_s, ev[400][13]))
    oms = sorted(od)
    lb = max(m for i, m in enumerate(oms[1:], 1) if float(od[m][5]) > float(od[oms[i - 1]][5]))
    lo = max(m for i, m in enumerate(oms[1:], 1) if float(od[m][9]) > float(od[oms[i - 1]][9]))
    print('     odd sizes: last r with b/M(r) > b/M(r-2): %d; last with os/M rising: %d; at 399: U/M %s, b/M %s at %s, os/M %s at %s' % (
        lb, lo, od[399][3], od[399][5], od[399][6], od[399][9], od[399][10]))

print('(4) which rows are the largest, by ranges (mode a): the small classes of the largest row, with the range of m')
ev, od = rows('a')
cur = None
for m in sorted(ev):
    sp = ev[m][4]
    small = sp[sp.index(',') + 1:] if ',' in sp else ''
    if small != cur:
        if cur is not None:
            print('    m = %d..%d: (m - t,%s' % (start, prev, cur))
        cur, start = small, m
    prev = m
print('    m = %d..%d: (m - t,%s' % (start, prev, cur))
