# tb3.py : referee tb's own recursion for the table of 26 to 200 elements (statements (I*) and (I°) of T200).
# Rules: tbrules.py (written from R's statements at the first look).  U(r): by a count of the patterns by (largest prime, s, one prime or more).
import csv, gzip
from math import comb, isqrt
import tbrules as R
import tbrun as V

E = '/home/agent3/lean/lift-check/even/'
SA = E + 'below/sa/np-star.tsv'
SA0 = E + 'below/sa/np-star.as-returned.tsv'
D200 = E + 'below/t200/'
EVEN = list(range(26, 201, 2))

def read_sa(path=SA):
    with open(path, encoding='utf-8') as f:
        rows = [l.rstrip('\n').split('\t') for l in f]
    head = rows[0]
    assert head[0] == 'm' and head[1] == 'NP*(m)', head[:2]
    ci = [i for i, h in enumerate(head) if h.startswith('NP° (without Lemma J')]
    star = {int(r[0]): int(r[1]) for r in rows[1:]}
    if not ci:            # the table as returned has no row NP°
        return star, None, None
    assert len(ci) == 1, ci
    circ = {int(r[0]): int(r[ci[0]]) for r in rows[1:]}
    return star, circ, ci[0] + 1

def primes_from5(n):
    return [p for p in range(5, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]

def U_grouped(m):
    """U(m) of R's Statement 3: sum over the patterns e prime to 3 with need(e) <= m of 2^m * T3(e, m), a whole number each.
    Patterns counted by the largest prime q, s = max (j_p - 1)(p - 1), and whether there is one prime or more."""
    ps = primes_from5(m)
    tot = 0; npat = 0
    def term(kp):          # 2^m * 2^(1-kp) * c*_(m - 2kp + 2)
        r = m - 2 * kp + 2
        if r >= 1:
            return 2 ** (kp - 1) * comb(r, r // 2)
        return 2 ** (m - kp)
    for qi, q in enumerate(ps):
        # one prime: ranks j >= 1, s = (j-1)(q-1), need = q + 2s
        j = 1
        while q + 2 * (j - 1) * (q - 1) <= m:
            s = (j - 1) * (q - 1)
            tot += term(s + q - 1); npat += 1
            j += 1
        # two primes or more with largest prime q
        smaller = ps[:qi]
        if not smaller:
            continue
        def cnt(S):         # patterns with largest prime q, at least one smaller prime, s <= S
            if S < 0: return 0
            prod = 1
            for p in smaller:
                prod *= 2 + S // (p - 1)
            return (1 + S // (q - 1)) * (prod - 1)
        S = 0
        while True:
            need = q + 1 if S == 0 else q + 2 * S
            if need > m:
                break
            c = cnt(S) - cnt(S - 1)
            if c:
                tot += c * term(S + q - 1 + 1); npat += c
            S += 1
    return tot, npat

def build(which='star', first=18, np_low=None, nu_low=None, opt=None, top=200, np_table=None, keep=False, os_given=True):
    """which: 'star' or 'circ' (sa's NP* or NP° at every even m >= 26).  Below 'first' the numbers of T24's "Given"
    (np_low / nu_low put other numbers in the places of NP(10..24) / NU(5..23)); os: T24's for r <= 13 (if os_given),
    the rule's with Remark O7 at 15, 17, the smaller of it and b; from 'first' on b and os by the rules."""
    b, NP, NU, os24 = R.read_t24()
    star, circ, _ = read_sa()
    tab = np_table if np_table is not None else (star if which == 'star' else circ)
    for m in range(26, top + 1, 2):
        NP[m] = tab[m]
    for r in range(25, top + 1, 2):
        NU[r] = UCACHE[r]
    if np_low: NP.update(np_low)
    if nu_low: NU.update(nu_low)
    b = {r: b[r] for r in b if r < first}
    T = R.Tab(b, NP, NU, {})
    T.os = {1: 0}
    T.capped = []
    for r in range(3, first, 2):
        rows, _ = R.form(T, r, opt)
        rule = max(o for (_, _, o, _) in rows)
        given = os24.get(r) if (os_given and r <= 13) else None
        T.os[r] = rule if given is None else min(rule, given)
        if T.os[r] > T.b[r]:
            T.capped.append((r, T.os[r], T.b[r])); T.os[r] = T.b[r]
    out = {}
    nrows = 0
    for m in range(first, top + 1):
        rows, took = R.form(T, m, opt)
        nrows += len(rows)
        if m % 2 == 0:
            big = max(n for (_, n, _, _) in rows)
            T.b[m] = R.Z(m) + big
            out[m] = dict(X=T.b[m], at=[sp for (sp, n, _, _) in rows if n == big], took=took, n=len(rows))
        else:
            bm = max(n for (_, n, _, _) in rows); om = max(o for (_, _, o, _) in rows)
            assert om <= bm
            T.b[m] = bm; T.os[m] = om
            out[m] = dict(b=bm, os=om, at=[sp for (sp, n, _, _) in rows if n == bm], osat=[sp for (sp, _, o, _) in rows if o == om], took=took, n=len(rows))
        if keep:
            out[m]['rows'] = rows
        # the finer lists of (c)
        kinds = {}
        for k, r in took:
            kinds.setdefault(k, []).append(r)
        if m % 2:
            assert max(kinds.get('NP', [0])) <= m - 1 and max(r for r in kinds['NU']) == m
            assert all(r <= m - 2 for r in kinds['NU'] if r != m) and max(kinds['b']) <= m - 2
            assert set(kinds.get('os', [])) <= {m - 2, m - 4}, (m, kinds.get('os'))
        else:
            assert max(kinds['NP']) == m and max(kinds.get('NU', [0])) <= m - 1 and max(kinds['b']) <= m - 2
            assert max(kinds.get('os', [0])) <= m - 3
    T.nrows = nrows
    return T, out

def share(X, m):
    return V.share_up(X, m)

def limit(m):
    L = isqrt((4 ** m - 1) // m)
    assert L * L * m < 4 ** m and (L + 1) ** 2 * m >= 4 ** m
    return L

UCACHE = {r: U_grouped(r)[0] for r in range(5, 200, 2)}
