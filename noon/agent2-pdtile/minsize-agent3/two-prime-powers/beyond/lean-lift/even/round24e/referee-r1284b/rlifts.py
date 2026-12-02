# rlifts.py -- the multisets of Remark L (the "spec" strings of the author's output lines, read as data) counted again
# by rcount.pieces; each total and each piece is held against the numbers printed on the author's line.
import re, sys, time
import rcount

D = '/home/agent3/lean/lift-check/even/round24e/r1284/'
t0 = time.time()
nfail = 0
tally = {}
for fn in ('lift-base.out', 'lift-pairs25.out', 'lift-singles25.out', 'lift-seven49.out', 'lift-eleven.out'):
    for ln, line in enumerate(open(D + fn).read().splitlines(), 1):
        m = re.search(r'spec (\d+:\S+)', line)
        if not m:
            continue
        n, B = rcount.parse_spec(m.group(1))
        a = re.search(r"Z_(\d+): (\d+) bad signings; outside F_0 (\d+) = .*?; E (\d+), S' (\d+) = (\d+) \+ (\d+) \+ (\d+) \(S_X, S_Y, S_ZD\), III° (\d+), N' (\d+);", line)
        want = [int(x) for x in a.groups()]
        R = rcount.pieces(n, B)
        got = [R['n'], R['total'], R['out'], R['E'], R['Sp'], R['S_X'], R['S_Y'], R['S_ZD'], R['IIIo'], R['Np']]
        fb = re.search(r'first bad at: ([^;]*);', line).group(1)
        fbw = {int(x.split(':')[0]): int(x.split(':')[1]) for x in fb.split(',')}
        ok = got == want and fbw == R['first'] and not R['fails']
        if not ok:
            nfail += 1
        nsingle = sum(1 for b in set(B) if B.count(b) == 1)
        key = (fn, n, R['total'], R['Np'], R['Sp'], R['IIIo'], R['Pi'], R['Wt'], R['WY'])
        tally[key] = tally.get(key, 0) + 1
        print("%s line %d: Z_%d, %d single elements: total %d, E %d, S' %d = %d + %d + %d, III° %d, N' %d; |Pi| %d; Wt %d; W_Y %d; %s; fails of the statements: %s  [%d s]"
              % (fn, ln, n, nsingle, R['total'], R['E'], R['Sp'], R['S_X'], R['S_Y'], R['S_ZD'], R['IIIo'], R['Np'], R['Pi'], R['Wt'], R['WY'],
                 "EQUAL to the author's line (total, pieces, first bad at)" if got == want and fbw == R['first'] else "DIFFERS from the author's line: %s against %s" % (got, want),
                 R['fails'] if R['fails'] else 'none', time.time() - t0), flush=True)
print("by file: (file, modulus, total, N', S', III°, |Pi|, Wt, W_Y): lines")
for k, v in sorted(tally.items()):
    print("  ", k, ":", v)
print("lines that differ or fail:", nfail)

# ---- the 24 lifts of lift-singles25b.out: no "spec" there; rebuilt from the digits printed on each line
# (the twelve elements of Y u Z in the order 1216, 1216, 3646, 3646, 5356, 5356, 4636, 4636, 731, 731, 5591, 5591;
#  X with second digit 0, and in the lines marked "X split" one of the two elements at 2430 with second digit 1)
XP = [1242, 2430, 7830, 2919, 4377, 3408]
G = [g for g in [1216, 3646, 5356, 4636, 731, 5591] for _ in (0, 1)]


def lift5(b, t):
    for k in range(5):
        c = b + 8505 * k
        if (c % 25) // 5 == t:
            return c
    raise ValueError


tally = {}
nfail2 = 0
for ln, line in enumerate(open(D + 'lift-singles25b.out').read().splitlines(), 1):
    m = re.match(r'second digits of the twelve elements of Y u Z \[([0-9, ]+)\] \((\d+) pairs split\)(, X split)?: (\d+) bad signings; first bad at 25: (\d+)', line)
    if not m:
        continue
    dig = [int(x) for x in m.group(1).split(',')]
    xs = m.group(3) is not None
    B = []
    for j, x in enumerate(XP):
        for copy in (0, 1):
            B.append(lift5(x, 1 if (xs and j == 1 and copy == 1) else 0))
    for i, g in enumerate(G):
        B.append(lift5(g, dig[i]))
    R = rcount.pieces(42525, B)
    ok = R['total'] == int(m.group(4)) and R['first'].get(25, 0) == int(m.group(5)) and not R['fails']
    nfail2 += not ok
    key = ('X split' if xs else 'X whole', R['total'], R['Np'], R['Sp'], R['IIIo'])
    tally[key] = tally.get(key, 0) + 1
    print("lift-singles25b.out line %d (%s): total %d, first bad at 25: %d, N' %d, S' %d, III° %d: %s; fails: %s [%d s]" % (
        ln, 'X split' if xs else 'X whole', R['total'], R['first'].get(25, 0), R['Np'], R['Sp'], R['IIIo'],
        'EQUAL to the line' if ok else 'DIFFERS', R['fails'] if R['fails'] else 'none', time.time() - t0), flush=True)
for k, v in sorted(tally.items()):
    print("  ", k, ":", v)
print("lines of lift-singles25b.out that differ or fail:", nfail2)
