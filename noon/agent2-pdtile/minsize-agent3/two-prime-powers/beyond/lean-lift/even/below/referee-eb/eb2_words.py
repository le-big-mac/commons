# referee eb, second look: the words at the final texts (line breaks taken out for every search)
import re, hashlib
E = '/home/agent3/lean/lift-check/even/'
P = {'R': 'below/r/result.final.md', 'T200': 'below/t200/result.final.md', 'N': 'below/n1/result.final.md', 'L1': 'below/l1/result.final.md',
     'T24': 'round24e/t24/result.final.md', 'T26': 'below/t26/result.final.md', 'R3': 'root/three/result.md',
     'L2a': 'below/l2a/result.final.md', 'L2b': 'below/l2b/result.final.md'}
RAW = {k: open(E + p, encoding='utf-8').read() for k, p in P.items()}
T = {k: v.replace('\n', ' ') for k, v in RAW.items()}
J = open(E + 'below/e/result.as-at-second-look.md', encoding='utf-8').read()
JT = J.replace('\n', ' ')
for k in ('L2a', 'L2b'):
    print('sha256', k, 'final', hashlib.sha256(open(E + P[k], 'rb').read()).hexdigest(), '| in the joining text:', hashlib.sha256(open(E + P[k], 'rb').read()).hexdigest() in JT)
def cnt(w, keys=None):
    return ' '.join('%s:%d' % (k, T[k].count(w)) for k in (keys or P))
lst = '0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394'
print('the list of seventeen (as one string):', cnt(lst))
# a second way: any run of the seventeen numbers in order, whatever stands between two of them (up to 12 characters that are not digits)
pat = re.compile(r'(?<!\d)' + r'\D{1,12}'.join(lst.split(', ')) + r'(?!\d)')
print('the list of seventeen (numbers in order, any separators):', ' '.join('%s:%d' % (k, len(pat.findall(T[k]))) for k in P))
for w in ('inputs200.out', '575c09eb77d7e19142992c2a4033edea5f5e59f250943fa45d2c421d808e2428', 'β(m) < 1/√m', '0.249169', '1.249170', 'β(m) ≤ (5/4)·c_m', 'c_m ≤ β', 'largest share of bad signings'):
    print(repr(w[:40]), cnt(w))
vals = {10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394}
for k in ('T200', 'R'):
    print(k, 'whole numbers b(10..17):', ' '.join('b(%d)=%d:%d' % (r, v, len(re.findall(r'(?<![\d.,])%d(?![\d])' % v, T[k]))) for r, v in vals.items()))
    for r, v in vals.items():
        for m in re.finditer(r'(?<![\d.,])%d(?![\d])' % v, T[k]):
            print('     ', k, v, '…' + T[k][max(0, m.start() - 45):m.end() + 30] + '…')
for w in ('the exact 8, 28, 96, 344, 1260, 4654, 17394', 'a bad signing of two elements has opposite signs (proved in part 3)', 'A signing of four elements of Z_n, n odd, that is bad at some d | n has sum 0'):
    print('R:', repr(w[:60]), T['R'].count(w))
for w in ('8·4046', '8·15218', '3538 ≤ 4654 and 13072 ≤ 17394'):
    print('T200:', repr(w), T['T200'].count(w))
# clauses of Theorem L, final against as returned, and side by side
for t, k in (('l2a', 'L2a'), ('l2b', 'L2b')):
    A = open(E + 'below/%s/result.as-returned.md' % t, encoding='utf-8').read().split('\n')
    B = RAW[k].split('\n')
    for key in ('(a) ', '(b) ', '(c) So'):
        la = [l for l in A if re.match(r'^(- )?\*\*' + re.escape(key), l)]
        lb = [l for l in B if re.match(r'^(- )?\*\*' + re.escape(key), l)]
        assert len(la) == 1 and len(lb) == 1 and la == lb, (t, key)
        print(k, 'final =', 'as returned:', lb[0])
# the quoted theorem blocks of the joining text against the final files (all blanks taken out)
def strip(s):
    return re.sub(r'\s+', '', s)
def block(raw, start, endkey):
    L = raw.split('\n')
    i = next(n for n, l in enumerate(L) if l.startswith(start))
    j = next(n for n, l in enumerate(L) if n > i and re.match(r'^(- )?\*\*\(c\) So', l))
    return strip(' '.join(L[i:j + 1]))
JL = J.split('\n')
qa = strip(' '.join(l[2:] for l in JL if l.startswith('> **Theorem L (the wide form).**')))
ia = next(n for n, l in enumerate(JL) if l.startswith('> **Theorem L (wide form).**'))
qb = strip(' '.join(l[1:].strip() for l in JL[ia:ia + 3]))
sa_, sb_ = block(RAW['L2a'], '**Theorem L (the wide form).**', None), block(RAW['L2b'], '**Theorem L (wide form).**', None)
def firstdiff(x, y):
    n = next((i for i in range(min(len(x), len(y))) if x[i] != y[i]), min(len(x), len(y)))
    return n, x[max(0, n - 60):n + 60], y[max(0, n - 60):n + 60]
print('text a: quoted block equals the final file\'s block (blanks out):', qa == sa_, len(qa), len(sa_))
if qa != sa_: print('   first difference:', firstdiff(qa, sa_))
print('text b: quoted block equals the final file\'s block (blanks out):', qb == sb_, len(qb), len(sb_))
if qb != sb_: print('   first difference:', firstdiff(qb, sb_))
# standings and joining sentences quoted by the joining text
quotes = {
 'L2a': ['Three referees have read the text as returned, a part each, and found no gap, and at short second looks the text as revised, where it stands with all three; no clause (a), (b), (c) of the theorem and no constant, decimal or count of the proof has changed since the text was returned; one bound of a class in J5 of part 3.5, p ≥ 301, now reads p ≥ 302 and enters no constant; the last replacements, made after the second looks and marked where they stand, have been read by nobody.',
         '*Remark (a joining, not part of the theorem).* T200 (I°) (a) has β(m) < 1/√m for the even m from 26 to 200. With (c): given all of the above, β(m) < 1/√m for every even m ≥ 26.',
         "(N's N′(B) is R's: part 3.2.)", 'final texts of this round, refereed by fresh instances'],
 'L2b': ['Three referees, fresh instances, have read the text as returned, a part each, and found no gap, and at short second looks the text as revised, where it stands with all three; the revision after their reports changed no clause (a), (b), (c) of the theorem and no number of the proof (three rooms that were rounded up are rounded down now), and the last replacements, made after the second looks and marked where they stand, change none either and have been read by nobody.',
         "With T200's (I°) (a) for the even sizes from 26 to 200: given (G1) to (G4), each with all that it is itself given, β(m) < 1/√m for every even m ≥ 26.",
         'a signing whose signs do not add up to 0 is not bad at 1', 'β(m) the largest share of bad signings.', 'let **b\\*(r)** be the largest number of bad signings of a multiset of r elements'],
 'T200': ['X\\*(m), b\\*(r), os\\*(r) are the numbers of statement (I\\*)', '"Share" is X·√m/2^m']}
for k, qs in quotes.items():
    for q in qs:
        print(k, 'has', repr(q[:70]), ':', T[k].count(q))
for t in ('aa', 'ab', 'ac', 'ba', 'bb', 'bc'):
    s = open(E + 'below/report-referee-l2%s-2.md' % t, encoding='utf-8').read().replace('\n', ' ')
    print('second report l2' + t, {w: s.count(w) for w in ('N′(B) is R', "N's N′", 'identity', 'gap', 'stands')})
print('RESULT: eb2_words done')
