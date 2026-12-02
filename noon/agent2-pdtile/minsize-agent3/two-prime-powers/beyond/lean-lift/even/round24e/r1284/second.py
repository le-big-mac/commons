"""R1284: a second count of totals of lift25.py by another routine: twenty-four/exactmulti.py (count_multi: the
residues met in the middle, the two halves matched by a hash and every match compared entry by entry).  Reads the
multisets ("spec n:b*mu,...") and the totals from the output lines of lift25.py and asserts that the totals agree.
usage: second.py FILE:LINE [FILE:LINE ...]      LINE: the number of the output line (from 1)"""
import sys, re, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti

for arg in sys.argv[1:]:
    f, ln = arg.split(':'); line = open(f).read().splitlines()[int(ln) - 1]
    m = re.search(r'Z_(\d+): (\d+) bad signings', line); n = int(m.group(1)); want = int(m.group(2))
    spec = re.search(r'spec (\d+):(\S+)', line); assert int(spec.group(1)) == n
    items = [(int(x.split('*')[0]), int(x.split('*')[1])) for x in spec.group(2).split(',')]
    assert sum(mu for b, mu in items) == 24
    t0 = time.time(); total, first = exactmulti.count_multi(items, n)
    assert total == want, (arg, total, want)
    print('%s, line %s: Z_%d, %d residues: %d bad signings by exactmulti.count_multi; lift25.py has %d: EQUAL  [%d s]' % (f, ln, n, len(items), total, want, time.time() - t0), flush=True)
