# Referee ta, T200, second look, run 1: Remark S (every run), the numbers added at the revision, the statement lines, hashes, quotations.
import sys, re, gzip, hashlib, pickle, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab3 import *

t0 = time.time()
EV = list(range(26, 201, 2))
star, circ = read_sa()
b, NP, NUo, os_ = read_t24_given()
T = '/home/agent3/lean/lift-check/even/below/t200/'


def top(R):
    sh = {m: share_up(R[m]['X'], m) for m in EV}
    big = max(EV, key=lambda m: sh[m])
    fail = [m for m in EV if not closes(R[m]['X'], m)]
    return 'not closing %s; largest share %s at %d' % (fail, fmt5(sh[big]), big)


print('=== Remark S (1): (I*) with the lemma numbers of T24, other starts')
for s in (18, 16, 14, 12, 10, 8, 6, 4):
    S, R = run_I(s, 200, npfun=lambda m: star[m])
    print('  start', s, ':', top(R))
print('=== Remark S (2): (I°) with the lemma numbers of T24, other starts')
for s in (18, 16, 14, 12, 10, 8, 6, 4):
    S, R = run_I(s, 200, npfun=lambda m: circ[m])
    print('  start', s, ':', top(R), '; share at 40, 42:', fmt5(share_up(R[40]['X'], 40)), fmt5(share_up(R[42]['X'], 42)))
print("=== Remark S (3): Remark L's form (NP* from 10, U from 5), no os given")
for s in (12, 10):
    S, R = run_I(s, 200, npfun=lambda m: star[m], nu_U_from=5, np_J_from=10, os_given_upto=1)
    gt = S.given_taken
    print('  start', s, ':', top(R), '; taken of T24: b', sorted(r for n, r in gt if n == 'b' and r < s), '; os given: none; NP of T24 taken', sorted(r for n, r in gt if n == 'NP' and r < 10),
          '; NU of T24 taken', sorted(r for n, r in gt if n == 'NU' and r < 5))
print('=== Remark S (4): (I°) with U(5..23) and NP°(10..24) but two sizes (start 18)')
for keep in ((20, 24), (20, 22), (20,), (22, 24), ()):
    S, R = run_I(18, 200, npfun=lambda m: circ[m], nu_U_from=5, np_J_from=10, over={('NP', r): NP[r] for r in keep})
    print('  keeping the NP of T24 at', keep, ':', top(R), '; NP(10..24) =', [S.NP[r] for r in range(10, 25, 2)])

# ---- the numbers added at the revision
print('=== quotients and the rows (196,2,2) of 200')
for name, tab in (('star', star), ('circ', circ)):
    S, R = run_I(18, 200, npfun=lambda m, tab=tab: tab[m], keep=True)
    S.limit = None
    zm = Z(200)
    q = even_row(S, (196, 2, 2), {})
    tot = q['num']
    fed = (q['N'] + q['E'] + q['II']) / zm / (1 - 4 * Z(196) / zm)
    print(' ', name, 'row (196,2,2): NP %.6f E %.6f S %.6f III %.6f total %.6f; III == 4*O(196): %s; 4*Z(196)/Z(200) = %.6f; E/number %.4f; III/number %.4f; (NP+E+S)/Z/(1 - that) = %.6f; O(200)/Z(200) = %.6f' % (
        q['N'] / zm, q['E'] / zm, q['II'] / zm, q['III'] / zm, tot / zm, q['III'] == 4 * (S.b[196] - Z(196)), 4 * Z(196) / zm, q['E'] / tot, q['III'] / tot, fed, (S.b[200] - zm) / zm))
    for m in (150, 200):
        rows = sorted(R[m]['rows'], key=lambda x: -x['num'])[:2]
        print('     m', m, 'two top rows:', [(x['split'], fmt5(share_up(Z(m) + x['num'], m))) for x in rows], '(top - second)/Z = %.6f' % ((rows[0]['num'] - rows[1]['num']) / Z(m)),
              '; closes while O/Z <= %.6f; O/Z = %.6f; room %.6f' % (largestX(m) / Z(m) - 1, (S.b[m] - Z(m)) / Z(m), largestX(m) / Z(m) - 1 - (S.b[m] - Z(m)) / Z(m)))
    print('     os(19) =', R[19]['os'], '= NU(19) + 8*b(14) =', NUo[19] + 8 * b[14], '; os(21) =', R[21]['os'], '= NU(21) + 8*b(16) =', NUo[21] + 8 * b[16], '; at', R[19]['osat'], R[21]['osat'])
    print('     shares at 26..38:', [fmt5(share_up(R[m]['X'], m)) for m in range(26, 39, 2)])
    # labels in the author's row file
    lab = {}
    with gzip.open(T + 'rows-%s.tsv.gz' % name, 'rt', encoding='utf-8') as f:
        f.readline()
        for l in f:
            c = l.split('\t')
            if c[2].startswith('O5'):
                lab[c[2]] = lab.get(c[2], 0) + 1
    print('     labels beginning with O5 in the author row file:', lab)
    del S, R
# the tail column of sa's table
lines = open(SA, encoding='utf-8').read().split('\n')
head = lines[0].split('\t')
it = head.index('tail')
tail = {int(l.split('\t')[0]): l.split('\t')[it] for l in lines[1:] if l.strip()}
print('sa table, column "tail" (column %d): at 10..36:' % (it + 1), sorted(set(tail[m] for m in range(10, 37, 2))), '; at 38, 40, 200:', tail[38], tail[40], tail[200], '; nonzero from', min(m for m in tail if float(tail[m]) != 0))

# ---- point 3: the statement lines as returned and as revised; hashes
old = open(T + 'result.as-returned.md', encoding='utf-8').read()
new = open(T + 'result.as-at-second-look.md', encoding='utf-8').read()


def piece(t, a, bnd):
    i = t.index(a)
    return t[i:t.index(bnd, i)]


pairs = [('(I*) from "Let n be odd" to the sentence on os(3..13)', 'Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X\\*(m)', '**Theorem T200 (I°)'),
         ('(I°) from "Let n be odd" to "Which numbers differ"', 'Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°(m)', '## 3. The proof')]
for label, a, bnd in pairs:
    po, pn = piece(old, a, bnd), piece(new, a, bnd)
    print('point 3:', label, ': equal character for character:', po == pn, '; lengths', len(po), len(pn))
    if po != pn:
        so = re.split(r'(?<=[.;:])\s+', po); sn = re.split(r'(?<=[.;:])\s+', pn)
        print('    pieces only as returned:', [x[:200] for x in so if x not in sn][:6])
        print('    pieces only as revised:', [x[:300] for x in sn if x not in so][:6])
# every number of 5 digits or more: the multiset as returned inside the revised text
no = re.findall(r'\d{5,}', old)
nn = set(re.findall(r'\d{5,}', new))
miss = [x for x in no if x not in nn]
print('numbers of five digits or more in the text as returned:', len(no), '; of them not standing in the revised text:', len(miss), miss[:8])
h = {}
for l in open(T + 'hashes.txt', encoding='utf-8'):
    c = l.split()
    if len(c) == 2:
        h[c[1]] = c[0]
okh = True
for fn, hv in sorted(h.items()):
    hh = hashlib.sha256(open(T + fn, 'rb').read()).hexdigest()
    okh = okh and hh == hv
    print('   hash', fn, hh == hv, '; in the revised text:', hv in new)
print('all files of hashes.txt have their hashes:', okh, '(%d files)' % len(h))

# ---- quotations of sa, J, R in the Given lines and in (ii′)
sa = ' '.join(open('/home/agent3/lean/lift-check/even/below/sa/result.final.md', encoding='utf-8').read().split()).replace('**', '')
jt = ' '.join(open(rtab.JTXT, encoding='utf-8').read().split()).replace('**', '')
rt = ' '.join(open(rtab.RTXT, encoding='utf-8').read().split()).replace('**', '')
Q = [(sa, "|N′(B)| being even (J's text, (J3)): |N′(B)| ≤ NP\\*(m) := 2·⌊2^(m−1)·U(m)⌋."),
     (sa, 'by program, exact fractions'),
     (sa, 'Theorem A; the program `sanum2.py` with `salib.py` (integers and fractions only; `sanum2.py` asserts the strict inequalities of (a))'),
     (sa, "By its report referee sac's own program, written from the words of Theorem A and Proposition A7, gave the numbers of the text as returned at every even m from 10 to 200."),
     (sa, 'Its (F2). From (J3): that N′(B) is closed under negating all signs.'),
     (sa, 'I do NOT use its Theorem J or Theorem V of the combination text: no constant of K_same enters this text.'),
     (sa, "it is quoted by P1's Corollary 3 (ii) in the combination text"),
     (sa, '[m ≥ 38]·0.0000287'),
     (sa, "Without `kpairs/p2`'s Lemma J (ii) and Lemma J′ (and then without Lemma A4): |N′(B)| ≤ 2^m·U°(m), where U°(m) has Direct(p, j, m) + Σ_att T_C(d\\*, m) in the place of the maximum, and NP°(m) := 2·⌊2^(m−1)·U°(m)⌋."),
     (sa, 'the row NP°(m) rests on none of this'),
     (sa, 'N′(B): the signings of B whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3.'),
     (sa, 'those numbers stay; mine are bounds'),
     (jt, 'N′(B) is closed under negating all signs and no signing is its own negative, so |N′(B)| is even'),
     (jt, "For the even number in (J3): that N′(B) is closed under negating all signs (T24's (H); proved again in a line in part 3)."),
     (rt, '(H) Bad(A), N(A), N′(A) are closed under negating all signs, and negation has no fixed point.'),
     (rt, '(H): the sum changes its sign; −ε ≠ ε.'),
     (rt, 'since |N(A)| and |N′(A)| are even ((H)), an odd NU(r) or NP(r) may also be lowered by one')]
newone = ' '.join(new.split()).replace('**', '')
for src, q in Q:
    print('   quotation: in its source %d time(s); in the revised text %d: %s' % (src.count(q), newone.count(q), q[:70]))
print('sa: "≤ NP°":', sa.count('≤ NP°'), '; "NP°":', sa.count('NP°'), '; "Theorem V":', sa.count('Theorem V'), '; "combination text":', sa.count('combination text'))
print('time %.1f s' % (time.time() - t0))
