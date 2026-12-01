# Referee: the pieces (exact, from the definitions) of the best multisets of pairs that the second searches met, by case.
import re, glob
import cnt22 as L

for fn in sorted(glob.glob('srch-*.out')) + sorted(glob.glob('srch3-*.out')):
    n = None
    for line in open(fn):
        if line.startswith('modulus'):
            n = int(line.split()[1])
        if not line.lstrip().startswith('largest count met in case'):
            continue
        if n is None:
            n = 93555
        cs = line.split('case')[1].split(':')[0].strip()
        E = [int(x) for x in re.findall(r'\d+', line[line.index('['):])]
        cl = {}
        for e in E:
            cl.setdefault(e % 3, []).append(e)
        big = max(cl.values(), key=len)
        rest = [e for e in E if e not in big]
        if len(big) != 9 or len(rest) != 2:
            print(fn, cs, 'not of the row in this form', E)
            continue
        B = [x for e in big for x in (e, e)] + [rest[0]] * 2 + [rest[1]] * 2
        case, res, fails = L.check(B, n)
        print(fn, 'n', n, 'case', case, 'out0', res['out0'], 'T', res['T'], 'S', res['S'], 'W', res['W'], 'XW', res['XW'], 'Z', res['Z'], 'Np', res['Np'],
              'NA', res['NA'], res['NA2'], 'split18', res['split18'], 'trade', 4 * (res['XW'] - 8432) + res['S'], 'failures', fails, flush=True)
