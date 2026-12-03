# v3_last.py -- the last replacements: what the referees drew at their second looks, formed again by my functions,
# and the look-ups at the final texts.  Exact integers and fractions.
import time
from fractions import Fraction as F
import tail_lib as tl

t0 = time.time()
HYP = dict(tl.HYP)
N = tl.Numbers('circ', dict(HYP))
W, V, U = HYP['W'], HYP['V'], HYP['U']


def dn(x, d):
    q = (x.numerator * 10 ** d) // x.denominator
    return '%d.%0*d' % (q // 10 ** d, d, q % 10 ** d)


def up(x, d):
    q = -((-x.numerator * 10 ** d) // x.denominator)
    return '%d.%0*d' % (q // 10 ** d, d, q % 10 ** d)


def sh(r):
    if r <= 200:
        return F(N.b[r], tl.M(r)), F(N.os[r], tl.M(r))
    return W, V


def fac(y, z, ox):
    by, sy = sh(y); bz, sz = sh(z)
    return by * bz - (by - sy) * (bz - sz) / 2 + ox * by * bz


print('(1) the factor of the plan\'s I9 at (201, 25), the even class above 200 (O/Z = 1/4)')
f = fac(201, 25, U)
print('    %s = %s rounded down, %s rounded up' % (f, dn(f, 9), up(f, 6)))
print('(2) referee l2ab: the same factor with an even class of table size (x + z >= 201, x <= 200)')
cnt = 0; worst = F(0); maxox = F(0)
for z in (7, 25, 27, 29):
    xs = [x for x in range(2, 201, 2) if x + z >= 201]
    for x in xs:
        ox = F(N.b[x] - tl.Z(x), tl.Z(x))
        k = fac(201, z, ox)
        cnt += 1; worst = max(worst, k); maxox = max(maxox, ox)
    print('    z = %d: %d even table sizes x, from %d to %d' % (z, len(xs), min(xs), max(xs)))
print('    %d rows in all; largest factor %s (rounded up), below 0.69: %s; largest O(x)/Z(x) there: %s (rounded up)' % (
    cnt, up(worst, 6), worst < F(69, 100), up(maxox, 6)))
for x in (202, 400, 2000):
    ox = F(N.gO(x), tl.Z(x))
    print('    x = %d (hypothesis number): factor above 0.69 at z = 7, 25, 27, 29: %s' % (
        x, [fac(201, z, ox) > F(69, 100) for z in (7, 25, 27, 29)]))
print('(3) referees l2ab and l2ac: the row (m - 202, 190, 12) and the form that J4a bounds')


def rowform(m, row=True):
    form = N.gNU(m) + (N.gNU(m - 12) << 12) + N.gb(m - 202) * N.b[190] * N.b[12]
    if not row:
        return None, form
    k, v, w = tl.odd_row(N, (m - 202, 190, 12))
    return v, form


prev = None
for m in (24513, 24515, 24517, 24519, 24521, 24523, 30001, 100001):
    v, fm = rowform(m)
    Mm = tl.M(m)
    print('    m = %d: row / M = %.6f, form / M = %.6f; row < form: %s; row = form: %s' % (m, v / Mm, fm / Mm, v < fm, v == fm))
ok = True; nst = 0
for a, b in ((601, 3001), (24119, 24919)):
    pv = None
    for m in range(a, b + 1, 2):
        v, fm = rowform(m, row=False)
        cur = (fm, tl.M(m))
        if pv is not None:
            nst += 1
            ok &= cur[0] * pv[1] < pv[0] * cur[1]
        pv = cur
print('    the form falls from each odd m to the next, 601 to 3001 and 24119 to 24919 (%d steps): %s' % (nst, ok))
rise = True; eq = True
pv = None
for m in range(24119, 24920, 2):
    v, fm = rowform(m)
    if m < 24519:
        rise &= v < fm
        if pv is not None:
            rise &= v * pv[1] > pv[0] * tl.M(m)
    else:
        eq &= v == fm
    pv = (v, tl.M(m))
print('    every odd m from 24119 to 24919: below 24519 the row is below the form and rises: %s; from 24519 on row = form: %s' % (rise, eq))
print('    for the argument: M(601) > 2^590: %s; 2^203 / M(601) < 17/(10 * 601 * 603): %s' % (
    tl.M(601) > 2 ** 590, F(2 ** 203, tl.M(601)) < F(17, 10 * 601 * 603)))
print('(4) Remark O7 at the row (m - 2, 2): number without the remark above (11/20) M(m) at every odd m from 203 to 3001')
ok = True
for m in range(203, 3002, 2):
    num = N.gNU(m) + N.gb(m - 2) * N.b[2]
    k, v, w = tl.odd_row(N, (m - 2, 2))
    assert v == num
    ok &= 20 * num > 11 * tl.M(m)
print('    %s; and (0.565110 - 0.55) M(203) > 3: %s; M(m-2)/M(m) = (m+1)/(4m) at 203, 601: %s' % (
    ok, F(15110, 10 ** 6) * tl.M(203) > 3, [F(tl.M(m - 2), tl.M(m)) == F(m + 1, 4 * m) for m in (203, 601)]))
print('(5) referee l2ac: the row (1156, 17, 9) of 1182 with U = 0.253314')
for nn in (32445, 32446):
    h = dict(HYP); h['nu'] = F(nn, 10 ** 6); h['U'] = F(253314, 10 ** 6)
    Nx = tl.Numbers('circ', h)
    k, v = tl.even_row(Nx, (1156, 17, 9))
    print('    nu = 0.0%d: within U Z(m): %s' % (nn, v * 10 ** 6 <= 253314 * tl.M(1182)))
print('(6) look-ups at the texts (line breaks taken out): places as returned, places final')
B = '/home/agent3/lean/lift-check/even/below/'
P = {'T200': 't200/', 'N': 'n1/', 'L1': 'l1/', 'R': 'r/'}
fin = {k: open(B + p + 'result.final.md', encoding='utf-8').read() for k, p in P.items()}
ret = {k: open(B + P[k] + 'result.as-returned.md', encoding='utf-8').read() for k in ('T200', 'N', 'L1')}
Q = [('T200', 'b(1), …, b(17)'), ('T200', 'NP(2), …, NP(24)'), ('T200', 'NU(1), …, NU(23)'), ('T200', 'os(3), …, os(13)'),
     ('T200', 'Statement 3: |N(B)| ≤ U(r) for every odd r, taken here for r = 25, 27, …, 199'),
     ('N', 'Let m₀ ∈ {202, 400, 1002}'), ('L1', 'Let r be odd, r ≥ 201. Then:'),
     ('T200', 'no os(15), os(17)'), ('T200', 'No number of a numbered statement has changed'),
     ('T200', 'what is changed or added after the second looks has been read by nobody'),
     ('T200', 'Without `kpairs/p2`\'s Lemma J (ii) and Lemma J′ (and then without Lemma A4): |N′(B)| ≤ 2^m·U°(m)'),
     ('N', 'what the last replacements changed has been read by nobody'),
     ('N', 'Theorem N (a) and (b) give NP(r) ≤ ν̄(r)·Z(r) for every even r > 200'),
     ('R', 'have been read by nobody'), ('L1', 'Changed after the second looks'), ('L1', 'Read by nobody')]
for k, q in Q:
    print('    %-5s %s  %d  %s' % (k, ret[k].replace('\n', ' ').count(q) if k in ret else '-', fin[k].replace('\n', ' ').count(q), q[:90]))
ls = fin['L1'].split('\n')
i63 = [l for l in ls if l.startswith('**For a text that takes Statements 1, 2 and 6**')][0]
j = i63.index('keeping the parities apart')
print('    L1, after the quoted clause of caution (2): %s' % i63[j:j + 420])
t = [l for l in fin['T200'].split('\n') if l.startswith('**(ii′)')][0]
print('    T200 (ii′), its head: %s' % t[:330])
print('    T200 (ii′): "Added after the second looks" in that line: %d' % t.count('dded after the second looks'))
n9 = [l for l in fin['N'].split('\n') if l.startswith('Remark N9 (for the texts')]
k9 = fin['N'].split('\n').index(n9[0])
print('    N, Remark N9, the lines after its head:')
for l in fin['N'].split('\n')[k9:k9 + 4]:
    print('        ' + l[:700])
rl = ret['L1'].split('\n'); a = [i for i, l in enumerate(rl) if l.startswith('## 2. The statements')][0]
b = [i for i, l in enumerate(rl) if l.startswith('## 3. The proofs')][0]
lines = [l for l in rl[a:b] if l.strip()]
fset = set(ls)
fa = [i for i, l in enumerate(ls) if l.startswith('## 2. The statements')][0]
fb = [i for i, l in enumerate(ls) if l.startswith('## 3. The proofs')][0]
flines = [l for l in ls[fa:fb] if l.strip()]
print('    L1: my range has %d lines, the first is the heading: %s; without it %d, of which %d stand; lines of the final statements not '
      'in the text as returned: %d' % (len(lines), lines[0].startswith('## 2.'), len(lines) - 1,
                                       sum(1 for l in lines[1:] if l in fset), sum(1 for l in flines if l not in set(rl))))
print('%.1f s' % (time.time() - t0))
