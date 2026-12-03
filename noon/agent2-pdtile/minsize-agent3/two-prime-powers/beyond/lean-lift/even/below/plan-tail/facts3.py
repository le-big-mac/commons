# facts3.py : parts (3) and (4) of facts.py again (facts.py stopped at a share that never rises).
def rows(mode):
    ev, od = {}, {}
    for line in open('table-%s.tsv' % mode):
        if line.startswith('#'):
            continue
        c = line.rstrip('\n').split('\t')
        (ev if int(c[0]) % 2 == 0 else od)[int(c[0])] = c
    return ev, od


def last_rise(d, col):
    ms = sorted(d)
    r = [m for i, m in enumerate(ms[1:], 1) if float(d[m][col]) > float(d[ms[i - 1]][col])]
    return max(r) if r else 0


print('(3) the last size at which a share is larger than at the size two below (0: never), up to 400')
for mode in ('a', 'c', 'ab'):
    ev, od = rows(mode)
    print('  mode %s: excess o: %d; share: %d; o(400) = %s; odd sizes: b/M: %d, os/M: %d, U/M: %d; at 399: U/M %s, b/M %s at %s, os/M %s at %s' % (
        mode, last_rise(ev, 13), last_rise(ev, 10), ev[400][13], last_rise(od, 5), last_rise(od, 9), last_rise(od, 3),
        od[399][3], od[399][5], od[399][6], od[399][9], od[399][10]))
print('(4) the small classes of the largest row, by ranges of m')
for mode in ('a', 'c'):
    ev, od = rows(mode)
    cur = None
    out = []
    for m in sorted(ev):
        sp = ev[m][4]
        small = sp[sp.index(',') + 2:-1]
        if small != cur:
            if cur is not None:
                out.append('%d..%d: (%s)' % (start, prev, cur))
            cur, start = small, m
        prev = m
    out.append('%d..%d: (%s)' % (start, prev, cur))
    print('  mode %s, from 100 on: ' % mode + '; '.join(o for o in out if int(o.split('..')[1].split(':')[0]) >= 100))
    print('  mode %s, largest rows below 100: ' % mode + ' '.join('%d:%s' % (m, ev[m][4].replace(' ', '')) for m in sorted(ev) if m < 100))
