# tb2a.py : statement (I) as the revised text states it, held against the numbers typed here FROM THE TEXT's (I)(a),(b)
from math import isqrt
import tbrules as R
import tbrun as V
import tb2
T, res = tb2.build(18)
X = tb2.Xs(res)
print('X_I:', X, 'close:', tb2.closes(X), 'shares:', tb2.shares(X))
assert X == [12895052, 49766588, 194620736, 752257948, 2915874494, 11408821218, 44519516880]
assert all(tb2.closes(X))
print('b_I(18,20,22,24):', [T.b[r] for r in (18, 20, 22, 24)])
assert [T.b[r] for r in (18, 20, 22, 24)] == [59092, 224768, 861204, 3297596]
text = {19: (65832, 49036, 16668), 21: (249772, 184582, 62838), 23: (953916, 713014, 240278), 25: (3976288, 3039348, 1241204),
        27: (15376242, 11554192, 4664560), 29: (59074070, 44093906, 17713138), 31: (227724776, 170790342, 67629926),
        33: (880273090, 657416084, 259283380), 35: (3409738494, 2553460880, 996494992), 37: (13237760940, 9862140090, 3844076506)}
for r in range(19, 39, 2):
    assert (T.b[r], T.os[r], T.NUo[r]) == text[r], (r, T.b[r], T.os[r], T.NUo[r])
print('the ten triples (b_I, os_I, NU) for r = 19..37 are the text\'s: asserted')
assert (T.os[15], T.os[17]) == (3538, 13072)
print('os(15), os(17):', T.os[15], T.os[17])
# rows where the largest numbers stand
for r in range(15, 39, 2):
    if r < 18:
        rows, _ = R.form(T, r)
    else:
        rows = res[r]['rows']
    bm = max(n for _, n, _, _ in rows); om = max(o for _, _, o, _ in rows)
    print('  r = %d: %d rows; b at %s; os at %s' % (r, len(rows), [sp for sp, n, _, _ in rows if n == bm], [sp for sp, _, o, _ in rows if o == om]))
print('rows by size 18..38:', [len(res[m]['rows']) for m in range(18, 39)], 'sum', sum(len(res[m]['rows']) for m in range(18, 39)))
print('rows of 15 and 17:', len(R.splits(15)), len(R.splits(17)))
d38 = res[38]['at'][0]
lim = isqrt((4 ** 38 - 1) // 38)
print('38: largest row', d38[0], 'E', d38[1]['E'], 'S\'', d38[1]['II'], d38[1].get('by'), 'III', d38[1]['III'], 'room', lim - X[-1], 'room in per cent of the bound: %.3f' % (100 * (lim - X[-1]) / lim))
print('largest rows (I):', [res[m]['at'][0][0] for m in tb2.SIZES])
# what (I) takes of T24's Given: by the log of every size 18..38 and of 15, 17 (os(15), os(17))
took = set()
for m in range(18, 39):
    took |= res[m]['took']
for r in (15, 17):
    _, tk = R.form(T, r)
    took |= tk
T24b = sorted(r for k, r in took if k == 'b' and r <= 17)
T24np = sorted(r for k, r in took if k == 'NP' and r <= 24)
T24nu = sorted(r for k, r in took if k == 'NU' and r <= 23 and r % 2)
T24os = sorted(r for k, r in took if k == 'os' and r <= 13)
print('taken of T24: b', T24b, '| NP', T24np, '| NU', T24nu, '| os', T24os)
print('taken beyond: b up to', max(r for k, r in took if k == 'b'), '; os >= 15 taken:', sorted(r for k, r in took if k == 'os' and r >= 15))
# no os given at all
T2, res2 = tb2.build(18, os_given='none')
print('with no os given: os(3..13) =', [T2.os[r] for r in range(3, 15, 2)], '| X same:', tb2.Xs(res2) == X,
      '| b, os of (b) same:', all((T2.b[r], T2.os[r]) == (T.b[r], T.os[r]) for r in range(19, 39, 2)) and all(T2.b[r] == T.b[r] for r in (18, 20, 22, 24)),
      '| os(15), os(17):', T2.os[15], T2.os[17])
# with T24's os(15), os(17) (4384, 15344) in the place of the rule's: the variant that the author did not run
T3, res3 = tb2.build(18)
T3b, _ = tb2.build(18)
import tbrules
b_, NP_, NU_, os24 = R.read_t24()
def with_t24_os1517():
    b, NP, NU, o24 = R.read_t24()
    Tn, rn = tb2.build(18)   # fresh
    # rebuild by hand: set os(15), os(17) to T24's and form again from 18
    Tn.os[15], Tn.os[17] = o24[15], o24[17]
    for m in range(18, 25):
        rows, took = R.form(Tn, m)
        big = max(n for (_, n, _, _) in rows)
        if m % 2 == 0: Tn.b[m] = R.Z(m) + big
        else:
            Tn.b[m] = big; Tn.os[m] = max(o for (_, _, o, _) in rows)
    r = V.recursion(Tn)
    return Tn, r
T4, res4 = with_t24_os1517()
print('with T24\'s os(15) = 4384, os(17) = 15344: X same:', tb2.Xs(res4) == X, '| differing (b, os):',
      [(r, (T.b[r], T.os[r]), (T4.b[r], T4.os[r])) for r in range(19, 39, 2) if (T.b[r], T.os[r]) != (T4.b[r], T4.os[r])],
      [(r, T.b[r], T4.b[r]) for r in (18, 20, 22, 24) if T.b[r] != T4.b[r]])
# (I) at 40 and 42
T5, res5 = tb2.build(18, top=42)
for m in (40, 42):
    lim = isqrt((4 ** m - 1) // m)
    over = [(sp, R.Z(m) + n - lim) for (sp, n, _, _) in res5[m]['rows'] if (R.Z(m) + n) ** 2 * m >= 4 ** m]
    print('(I) at', m, ': rows', len(res5[m]['rows']), 'above the bound:', len(over), over, 'share of largest', V.share_up(res5[m]['X'], m), 'at', res5[m]['at'][0][0])
