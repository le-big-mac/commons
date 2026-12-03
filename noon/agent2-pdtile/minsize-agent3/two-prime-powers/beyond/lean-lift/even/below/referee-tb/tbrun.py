# tbrun.py : referee tb's run of the recursion 25..38 and comparisons with the author's files (read only)
import sys, re
from math import comb, isqrt
import tbrules as R

AUTH = '/home/agent3/lean/lift-check/even/below/t26/'


def share_up(X, m, places=5):
    # ceil(X*sqrt(m)/2^m * 10^places) by integers: least k with k^2 * 4^m >= X^2 * m * 10^(2 places)
    lhs = X * X * m * 10 ** (2 * places)
    k = isqrt(lhs // 4 ** m)
    while k * k * 4 ** m < lhs:
        k += 1
    while k > 0 and (k - 1) * (k - 1) * 4 ** m >= lhs:
        k -= 1
    return k


def base(b24=3206110, over=None, os_mode='smaller'):
    b, NP, NU, os24 = R.read_t24()
    b = dict(b)
    b[24] = b24
    if over:
        b.update(over)
    for m in range(26, 44, 2):
        NP[m] = R.jnp(m)
    for r in range(25, 43, 2):
        NU[r] = R.U(r)[0]
    T = R.Tab(b, NP, NU, {})
    # os for 3..23: T24's or the rule's (O6) with O7, the smaller (os_mode 'smaller'), or T24's ('t24')
    T.os = {}
    T.os[1] = 0
    oslog = {}
    for r in range(3, 25, 2):
        rows, _ = R.form(T, r)
        rule = max(o for (_, _, o, _) in rows)
        # the same without O7
        rows0, _ = R.form(T, r, {'O7': False})
        rule0 = max(o for (_, _, o, _) in rows0)
        big = max(n for (_, n, _, _) in rows)
        given = os24.get(r)
        if os_mode == 'smaller':
            val = rule if given is None else min(rule, given)
        else:
            val = rule if given is None else given
        assert val <= b[r], (r, val, b[r])
        T.os[r] = val
        oslog[r] = (given, rule0, rule, val, big)
    return T, oslog


def recursion(T, top=38, opt=None, log=None):
    res = {}
    for m in range(25, top + 1):
        rows, took = R.form(T, m, opt)
        if m % 2:
            bm = max(n for (_, n, _, _) in rows)
            om = max(o for (_, _, o, _) in rows)
            T.b[m] = bm
            T.os[m] = om
            res[m] = dict(rows=rows, b=bm, os=om, took=took,
                          at=[sp for (sp, n, _, _) in rows if n == bm],
                          osat=[sp for (sp, _, o, _) in rows if o == om])
        else:
            big = max(n for (_, n, _, _) in rows)
            X = R.Z(m) + big
            T.b[m] = X
            res[m] = dict(rows=rows, X=X, took=took, at=[(sp, p) for (sp, n, _, p) in rows if n == big])
    return res


def parse_author(m):
    out = {}
    with open(AUTH + ('tables/' if m <= 38 else 'beyond/') + 'rows-%d.txt' % m, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            c = [t.strip() for t in line.split('|')]
            sp = tuple(int(t) for t in c[0].strip('()').split(','))
            out[sp] = c
    return out


def main():
    print('== inputs ==')
    jv = R.read_j()
    mine = [R.jnp(m) for m in range(26, 40, 2)]
    print('J printed row :', jv)
    print('J formula mine:', mine, 'equal:', jv == mine)
    assert jv == mine
    uv, uc = R.read_ru()
    mu = [R.U(m) for m in range(5, 41, 2)]
    print('R printed U    :', uv)
    print('my U(5..39)    :', [u for u, c in mu], 'equal:', uv == [u for u, c in mu])
    print('R pattern counts:', uc)
    print('my counts       :', [c for u, c in mu], 'equal:', uc == [c for u, c in mu])
    assert uv == [u for u, c in mu] and uc == [c for u, c in mu]
    print('U(41) mine:', R.U(41))

    T, oslog = base()
    print('== os below 25: r: (T24, (O6) alone, (O6)+O7, taken, largest row) ==')
    for r in sorted(oslog):
        print(r, oslog[r], 'exact b:', T.b[r])
    res = recursion(T)
    print('== odd sizes ==')
    for m in range(25, 38, 2):
        d = res[m]
        print(m, 'rows', len(d['rows']), 'NU', T.NUo[m], 'b', d['b'], 'at', d['at'], 'os', d['os'], 'at', d['osat'],
              'share(up)', share_up(d['b'], m))
    print('== even sizes ==')
    allclose = True
    for m in range(26, 39, 2):
        d = res[m]
        X = d['X']
        ok = X * X * m < 4 ** m
        allclose &= ok
        lim = isqrt((4 ** m - 1) // m)
        assert lim * lim * m < 4 ** m and (lim + 1) ** 2 * m >= 4 ** m
        print(m, 'rows', len(d['rows']), 'NP', T.NP[m], 'X', X, 'closes', ok, 'limit', lim, 'room', lim - X,
              'share(up)', share_up(X, m), 'at', [(sp, p['rule'], p.get('by'), p['E'], p['II'], p['III']) for sp, p in d['at']])
    print('ALL SEVEN CLOSE:', allclose)

    # row by row against the author's files
    print('== against the author\'s tables (row number; for odd also os; for even E, II, III) ==')
    tot = 0
    diff = 0
    for m in range(25, 39):
        au = parse_author(m)
        rows = res[m]['rows']
        assert set(au) == set(sp for sp, *_ in rows), m
        for sp, n, o, p in rows:
            c = au[sp]
            tot += 1
            if m % 2:
                a_num, a_os = int(c[6]), int(c[7])
                if (a_num, a_os) != (n, o):
                    diff += 1
                    print('DIFF', m, sp, (a_num, a_os), (n, o))
            else:
                a_E, a_II, a_III, a_N, a_num, a_tot = (int(c[i]) for i in range(2, 8))
                mineE, mineII, mineIII = p['E'], p['II'], p['III']
                if (a_num, a_tot) != (n, n + R.Z(m)) or a_N != T.NP[m]:
                    diff += 1
                    print('DIFF', m, sp, a_num, n)
                elif (a_E, a_II, a_III) != (mineE, mineII, mineIII):
                    diff += 1
                    print('DIFF-terms', m, sp, (a_E, a_II, a_III), (mineE, mineII, mineIII))
    print('rows compared:', tot, 'differences:', diff)

    # what each size took (sizes), beyond T24's Given
    print('== what each size took beyond T24\'s Given (b r<=23, NP r<=24, NU odd r<=23, os r<=21) ==')
    for m in range(25, 39):
        tk = res[m]['took']
        bey = sorted((k, r) for (k, r) in tk if (k == 'b' and r >= 24) or (k == 'NP' and r >= 26) or (k == 'NU' and r >= 25) or (k == 'os' and r >= 23))
        mx = {}
        for k, r in tk:
            mx[k] = max(mx.get(k, 0), r)
        print(m, 'max size taken:', mx, '| beyond:', bey if m <= 26 else '(%d numbers)' % len(bey))
        # the guard: nothing of the own size except NP(m) / NU(m)
        for k, r in tk:
            if k in ('b', 'os'):
                assert r <= m - 2, (m, k, r)
            if k == 'NP':
                assert r <= m, (m, k, r)
            if k == 'NU':
                assert r <= m, (m, k, r)
        if m % 2 == 0:
            assert not any(k == 'NU' and r >= m for k, r in tk)
    # evenness
    ev = all(v % 2 == 0 for d in (T.b, T.NP, T.NUo, T.os) for k, v in d.items() if k <= 38)
    print('all numbers b, NP, NU, os up to 38 even:', ev)
    return T, res


if __name__ == '__main__':
    main()
