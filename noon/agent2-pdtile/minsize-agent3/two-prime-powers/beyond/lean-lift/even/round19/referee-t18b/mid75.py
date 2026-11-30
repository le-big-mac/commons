# The middle case of Lemma E666 (7) (168 < |N_5 \ F0| <= 256) and some structures of the last case:
# a structure of 5 given by cells (size, residue modulo 25); EVERY way of dealing the cells to three classes of six
# modulo 3 (up to permuting the three classes), on Z_75; then the dealings with the largest |S'| lifted to Z_525 with
# placements modulo 7.  Every multiset counted exactly (ref18core.analyse), every clause asserted.
# usage: mid75.py NAME
import sys, time, itertools
from ref18core import analyse, factor

STRUCT = {
    '44422+2': [(4, 0), (4, 5), (4, 10), (2, 15), (2, 20), (2, 1)],
    '64222+2': [(6, 0), (4, 5), (2, 10), (2, 15), (2, 20), (2, 1)],
    '82222+2': [(8, 0), (2, 5), (2, 10), (2, 15), (2, 20), (2, 1)],
    '91111+11111': [(9, 0), (1, 5), (1, 10), (1, 15), (1, 20), (1, 1), (1, 6), (1, 11), (1, 16), (1, 21)],
    '73111+11111': [(7, 0), (3, 5), (1, 10), (1, 15), (1, 20), (1, 1), (1, 6), (1, 11), (1, 16), (1, 21)],
    '71111+31111': [(7, 0), (1, 5), (1, 10), (1, 15), (1, 20), (3, 1), (1, 6), (1, 11), (1, 16), (1, 21)],
    '44433': [(4, 0), (4, 1), (4, 2), (3, 3), (3, 4)],
    '63333': [(6, 0), (3, 1), (3, 2), (3, 3), (3, 4)],
    '54333': [(5, 0), (4, 1), (3, 2), (3, 3), (3, 4)],
    '83322': [(8, 0), (3, 1), (3, 2), (2, 3), (2, 4)],
}
name = sys.argv[1]
cells = STRUCT[name]
assert sum(c[0] for c in cells) == 18


def crt(co, pp):
    x, mod = 0, 1
    for r, q in zip(co, pp):
        while x % q != r:
            x += mod
        mod *= q
    return x


def check(B, n, stat):
    r = analyse(B, n)
    assert r['split'] == (6, 6, 6), B
    assert r['cover'] and r['E'] == 7184 and r['E_in_II'], (B, r)
    n1, n2, n3 = r['nc']
    assert all(x in (0, 4, 6, 8) for x in r['nc']), (B, r)
    assert 2 * r['Sp'] <= n1 * n2 + n1 * n3 + n2 * n3, (B, r)
    assert r['Sp'] + r['Np'] <= 552, (B, r)
    assert r['out'] <= 8984, (B, r)
    if r['N5_out'] > 256:
        raise AssertionError(('heavy here?', B, r))
    elif r['N5_out'] > 168:
        assert r['Np'] <= 288, (B, r)
        assert r['Sp'] + r['Np'] <= 384, (B, r)
    else:
        assert r['Np'] <= 456, (B, r)
        # the referee's sharpening of the last case: all three n_c = 8 only with N_5 \ F0 empty; else |S'| <= 80
        if sorted(r['nc']) == [8, 8, 8]:
            assert r['N5_out'] == 0, (B, r)
        else:
            assert r['Sp'] <= 80
    stat['cnt'] += 1
    stat['N5'].add(r['N5_out'])
    if r['Sp'] > stat['Sp']:
        stat['Sp'] = r['Sp']; stat['bSp'] = (B, r['Sp'], r['Np'], r['nc'])
    stat['Np'] = max(stat['Np'], r['Np'])
    if r['Sp'] + r['Np'] > stat['sum']:
        stat['sum'] = r['Sp'] + r['Np']; stat['bsum'] = (B, r['Sp'], r['Np'], r['nc'])
    nv = tuple(sorted(r['nc'], reverse=True))
    stat['nv'][nv] = max(stat['nv'].get(nv, 0), r['Sp'])
    return r


def new_stat():
    return dict(cnt=0, Sp=0, Np=0, sum=0, bSp=None, bsum=None, nv={}, N5=set())


deals = set()


def rec(i, cap, acc):
    if i == len(cells):
        if cap == (0, 0, 0):
            best = min(tuple(tuple(comp[p] for p in perm) for comp in acc) for perm in itertools.permutations(range(3)))
            deals.add(best)
        return
    size = cells[i][0]
    for a in range(min(size, cap[0]) + 1):
        for b in range(min(size - a, cap[1]) + 1):
            c = size - a - b
            if c <= cap[2]:
                rec(i + 1, (cap[0] - a, cap[1] - b, cap[2] - c), acc + [(a, b, c)])


rec(0, (6, 6, 6), [])
deals = sorted(deals)
t0 = time.time()
st75 = new_stat()
res = []
pp75 = [3, 25]
for D in deals:
    state = [(c, cells[i][1]) for i in range(len(cells)) for c in range(3) for _ in range(D[i][c])]
    B = sorted(crt(co, pp75) for co in state)
    r = check(B, 75, st75)
    res.append((r['Sp'], sum(1 for x in r['nc'] if x), D))
print('structure', name, cells, ': dealings up to permuting the three classes:', len(deals), '; all counted on Z_75, seconds', round(time.time() - t0))
print('  |N_5 \\ F0| met:', sorted(st75['N5']), '; largest |S\'|', st75['Sp'], '; largest |N\'|', st75['Np'], '; largest sum', st75['sum'])
print('  (n-vector: largest |S\'|):', dict(sorted(st75['nv'].items(), reverse=True)))
print('  largest |S\'| at', st75['bSp'])
# lifts to Z_525: the dealings with the most n_c nonzero and the largest |S'|, with placements modulo 7
res.sort(reverse=True)
PATS = ['DZZ', 'ZDZ', 'ZZD', 'DDZ', 'DZD', 'ZDD', 'DZY', 'ZDY', 'YZD', 'DYZ', 'ZYD', 'YDZ', 'PPP', 'QQQ', 'RRR']
st525 = new_stat()
pp525 = [3, 25, 7]
t1 = time.time()
for sp, nz, D in res[:60] + res[60::max(1, len(res) // 60)]:
    if time.time() - t1 > 240:
        break
    for pat in PATS:
        state = []
        for c in range(3):
            u = 0
            for i in range(len(cells)):
                for _ in range(D[i][c]):
                    ch = pat[c]
                    r7 = 0 if ch == 'Z' else 1 if ch == 'Y' else 1 + u if ch == 'D' else i % 7 if ch == 'P' else (i + c) % 7 if ch == 'Q' else (i // 2) % 7
                    state.append((c, cells[i][1], r7))
                    u += 1
        B = sorted(crt(co, pp525) for co in state)
        check(B, 525, st525)
print('  lifted to Z_525 with placements modulo 7:', st525['cnt'], 'multisets; |N_5 \\ F0| met:', sorted(st525['N5']), '; largest |S\'|', st525['Sp'],
      '; largest |N\'|', st525['Np'], '; largest sum', st525['sum'])
print('  (n-vector: largest |S\'|):', dict(sorted(st525['nv'].items(), reverse=True)))
print('  largest sum at', st525['bsum'])
print('no assertion failed')
