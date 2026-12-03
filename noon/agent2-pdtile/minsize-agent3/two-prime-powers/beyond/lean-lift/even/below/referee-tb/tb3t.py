# tb3t.py : the numbers printed in T200's text (part 0 table, the lists of (a) and (b) of both statements, the two lists of shares)
# held against my own tables
import re
import tbrules as R
import tb3
t = open(tb3.E + 'below/t200/result.as-returned.md', encoding='utf-8').read().replace('\\*', '*')
res = {}
for w in ('star', 'circ'):
    T, out = tb3.build(w); res[w] = (T, out)
cnt = {}; bad = []
def ok(kind, cond, what):
    cnt[kind] = cnt.get(kind, 0) + 1
    if not cond: bad.append((kind, what))
# X*(m) = ..., X°(m) = ...
for sym, w in (('X*', 'star'), ('X°', 'circ')):
    for m, v in re.findall(re.escape(sym) + r'\((\d+)\) = (\d+)', t):
        ok(sym + '(m) = number', res[w][1][int(m)]['X'] == int(v), (sym, m, v))
# part 0 table
for line in t.split('\n'):
    c = [x.strip() for x in line.split('|')]
    if len(c) >= 11 and c[1].isdigit() and c[2].isdigit():
        m = int(c[1])
        Ts, os_ = res['star']; Tc, oc = res['circ']
        sp = lambda o: '(' + ','.join(str(x) for x in o[m]['at'][0]) + ')'
        sh = lambda X: '%d.%05d' % divmod(tb3.share(X, m), 100000)
        ok('row of the table of part 0', (int(c[2]), int(c[3]), c[4], c[5], int(c[6]), int(c[7]), c[8], c[9]) ==
           (Ts.NP[m], os_[m]['X'], sh(os_[m]['X']), sp(os_), Tc.NP[m], oc[m]['X'], sh(oc[m]['X']), sp(oc)), m)
# triples of (b)
i1 = t.index('**Theorem T200 (I*)'); i2 = t.index('**Theorem T200 (I°)'); i3 = t.index('**Which numbers differ')
for w, seg in (('star', t[i1:i2]), ('circ', t[i2:i3])):
    for r, b, o, nu in re.findall(r'r = (\d+): (\d+), (\d+), (\d+)', seg):
        r = int(r); T = res[w][0]
        ok('triple (b, os, NU) of ' + w, (T.b[r], T.os[r], T.NUo[r]) == (int(b), int(o), int(nu)), (w, r))
# the lists of shares of part 6
j1 = t.index('**The shares at every even size, (I*)**'); j2 = t.index('**The shares at every even size, (I°):**'); j3 = t.index('**Room**')
for w, seg in (('star', t[j1:j2]), ('circ', t[j2:j3])):
    for m, s in re.findall(r'(\d+): (\d\.\d{5})', seg):
        m = int(m)
        ok('share of ' + w, '%d.%05d' % divmod(tb3.share(res[w][1][m]['X'], m), 100000) == s, (w, m, s))
# NP lists in (3*), (3°)
star, circ, _ = tb3.read_sa()
for lab, tab in (('NP*(26), …, NP*(40) = ', star), ('NP°(26), …, NP°(40) = ', circ)):
    k = t.index(lab) + len(lab); nums = [int(x) for x in re.findall(r'\d+', t[k:k + 110])][:8]
    ok('NP list of the Given', nums == [tab[m] for m in range(26, 41, 2)], lab)
print('numbers of the text held against my tables, by kind:', cnt)
print('differences:', bad)
