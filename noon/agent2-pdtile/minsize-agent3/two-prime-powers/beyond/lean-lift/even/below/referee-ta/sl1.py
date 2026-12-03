# Referee ta, second look, run 1: statement (I) by my own program (before the author's tables-I and formc26.out are opened).
import sys, pickle
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *
from rtab2 import run_I, Ucache

bad = 0


def res(ok, text):
    global bad
    if not ok:
        bad += 1
    print('RESULT %s: %s' % ('holds' if ok else 'FAILS', text))


EV = list(range(26, 39, 2))
S, R = run_I(18, 42, keep=True)
pickle.dump((R, dict(b=S.b, NP=S.NP, NUo=S.NUo, os=S.os)), open('/home/agent3/lean/lift-check/even/below/referee-ta/mytableI.pkl', 'wb'))
print('STATEMENT (I), start at 18')
print('os below the start:', [(r, S.os[r]) for r in range(3, 18, 2)], '; os(15), os(17) formed at', R[('os', 15)][1], R[('os', 17)][1], 'rows', R[('os', 15)][2], R[('os', 17)][2])
for m in range(18, 43):
    q = R[m]
    if m % 2 == 0:
        t = q['at'][0]
        X = q['X']
        extra = ''
        if m >= 26:
            lx = largestX(m)
            extra = ' largestX %d room %d closes %s share up %s room pct %.3f' % (lx, lx - X, closes(X, m), fmt5(share_up(X, m)), 100.0 * (lx - X) / lx)
        print(' m', m, 'splits', q['n'], 'NP', q['NP'], 'largest', [a['split'] for a in q['at']], 'E', t['E'], "S'", t['II'], t['by'], 'III', t['III'], 'X', X, extra)
    else:
        print(' r', m, 'splits', q['n'], 'NU', q['NU'], 'b', q['b'], 'at', q['at'], 'os', q['os'], 'at', q['osat'])
print('rows of the sizes 18..38:', sum(R[m]['n'] for m in range(18, 39)), [R[m]['n'] for m in range(18, 25)], '; rows of 15 and 17:', R[('os', 15)][2] + R[('os', 17)][2])
res(all(closes(R[m]['X'], m) for m in EV), 'X_I(m)^2 * m < 4^m for the seven sizes 26..38')
# the numbers of (I) (a), (b), (c) as the revised text has them (typed from the text; held against the text by program in a later run)
XI = [12895052, 49766588, 194620736, 752257948, 2915874494, 11408821218, 44519516880]
res([R[m]['X'] for m in EV] == XI, 'the seven X_I(m) of (I) (a)')
res([S.b[r] for r in (18, 20, 22, 24)] == [59092, 224768, 861204, 3297596], 'b_I(18), b_I(20), b_I(22), b_I(24)')
tri = {19: (65832, 49036, 16668), 21: (249772, 184582, 62838), 23: (953916, 713014, 240278), 25: (3976288, 3039348, 1241204), 27: (15376242, 11554192, 4664560),
       29: (59074070, 44093906, 17713138), 31: (227724776, 170790342, 67629926), 33: (880273090, 657416084, 259283380), 35: (3409738494, 2553460880, 996494992),
       37: (13237760940, 9862140090, 3844076506)}
res(all((R[r]['b'], R[r]['os'], R[r]['NU']) == tri[r] for r in tri), 'the ten triples (b_I, os_I, NU) for r = 19, ..., 37')
res(S.os[15] == 3538 and S.os[17] == 13072, 'os(15) = 3538 and os(17) = 13072')
# evenness, os <= b
res(all(S.b[r] % 2 == 0 for r in range(1, 39)) and all(S.NP[r] % 2 == 0 for r in range(2, 39, 2)) and all(S.NUo[r] % 2 == 0 for r in range(1, 38, 2)) and all(S.os[r] % 2 == 0 for r in range(3, 38, 2)),
    'every number b, NP, NU, os of (I) up to 38 is even')
res(all(S.os[r] <= S.b[r] for r in range(3, 42, 2)), 'os(r) <= b(r) at every odd size')
# what (I) takes of T24's Given
b, NP, NUo, os_ = read_t24_given()
gt = S.given_taken
tb = sorted(r for n, r in gt if n == 'b' and r < 18)
tnp = sorted(r for n, r in gt if n == 'NP' and r <= 24)
tnu = sorted(r for n, r in gt if n == 'NU' and r <= 23)
tos = sorted(r for n, r in gt if n == 'os' and r <= 13)
print('taken of the Given: b', tb, '; NP', tnp, '; NU', tnu, '; os', tos)
res(tb == list(range(1, 18)) and tnp == list(range(2, 25, 2)) and tnu == list(range(3, 24, 2)) and tos == list(range(3, 14, 2)),
    'what (I) takes of T24 Given: b(1..17), NP(2..24), NU(3..23), os(3..13)')
# no os given at all
S2, R2 = run_I(18, 38, os_given_upto=1)
print('no os given: os below the start', [(r, S2.os[r]) for r in range(3, 18, 2)])
same = all(R2[m]['X'] == R[m]['X'] for m in range(18, 39, 2)) and all((R2[r]['b'], R2[r]['os'], R2[r]['NU']) == (R[r]['b'], R[r]['os'], R[r]['NU']) for r in range(19, 38, 2)) \
    and S2.os[15] == S.os[15] and S2.os[17] == S.os[17]
res(same, 'with os(3..13) formed by (O6) and Remark O7 as well every number of (a), (b) of (I) is the same')
res([S2.os[r] for r in range(3, 14, 2)] == [0, 2, 18, 74, 268, 954], 'os(3..13) by the rule are 0, 2, 18, 74, 268, 954')

# (I) against (II): every number
S0, R0 = rtab.run('smaller', {}, 42, Uvals={m: Ucache(m) for m in range(25, 42, 2)}, keep=True)
diff = []
for r in range(1, 39):
    if S.b[r] != S0.b[r]:
        diff.append(('b', r, S.b[r], S0.b[r]))
for r in range(2, 39, 2):
    if S.NP[r] != S0.NP[r]:
        diff.append(('NP', r, S.NP[r], S0.NP[r]))
for r in range(1, 38, 2):
    if S.NUo[r] != S0.NUo[r]:
        diff.append(('NU', r, S.NUo[r], S0.NUo[r]))
for r in range(3, 38, 2):
    if S.os[r] != S0.os[r]:
        diff.append(('os', r, S.os[r], S0.os[r]))
print('numbers b(1..38), NP(2..38), NU(1..37), os(3..37) that differ between (I) and (II):')
for d in diff:
    print('   ', d)
exp = {('b', r) for r in range(18, 25)} | {('b', 38)} | {('os', 23), ('os', 25), ('os', 27), ('os', 29)}
res({(d[0], d[1]) for d in diff} == exp, 'the numbers that differ are b(18..24), X(38), os(23), os(25), os(27), os(29) and no other')
# where the largest rows and largest os rows are, (I) against (II)
for m in range(25, 39):
    if m % 2:
        if R[m]['at'] != R0[m]['at'] or R[m]['osat'] != R0[m]['osat']:
            print('   place differs at', m, 'b at', R[m]['at'], R0[m]['at'], 'os at', R[m]['osat'], R0[m]['osat'])
    else:
        if [a['split'] for a in R[m]['at']] != [a['split'] for a in R0[m]['at']]:
            print('   place differs at', m, [a['split'] for a in R[m]['at']], [a['split'] for a in R0[m]['at']])
# rows that differ between (I) and (II), sizes 25..38
nd = 0
for m in range(25, 39):
    for q, q0 in zip(R[m]['rows'], R0[m]['rows']):
        if q['num'] != q0['num'] or q.get('osn') != q0.get('osn'):
            nd += 1
print('rows of 25..38 whose number or os number differs between (I) and (II):', nd, 'of', sum(R[m]['n'] for m in range(25, 39)))
# 40 and 42 in (I)
for m in (40, 42):
    lx = largestX(m)
    ab = [(q['split'], q['by'], Z(m) + q['num'], Z(m) + q['num'] - lx) for q in R[m]['rows'] if not closes(Z(m) + q['num'], m)]
    print(' (I) at', m, ': rows', R[m]['n'], 'NP', R[m]['NP'], 'largest', [a['split'] for a in R[m]['at']], 'share up', fmt5(share_up(R[m]['X'], m)), 'rows above:', len(ab))
    for a in sorted(ab, key=lambda t: -t[3]):
        print('    ', a, 'pct %.4f' % (100.0 * a[3] / lx), 'share up', fmt5(share_up(a[2], m)), '; in (II):', [Z(m) + q['num'] for q in R0[m]['rows'] if q['split'] == a[0]])
print('RESULT lines FAILS:', bad)
