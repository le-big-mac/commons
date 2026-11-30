# Referee: classes of twelve with 3-split (8,2,2) built for the two extra signings of II by the three cases of N1's proof of
# Lemma N for BOTH ten-element multisets C_8 u P and C_8 u P' (see the report): do they have |O*| = 146?
import rf_lib as L
def show(name, n, mods, rows):
    X = sorted(L.crt(list(r), mods) for r in rows)
    p = L.pieces(X, n)
    bad = int(L.all_bad(X, n).sum())
    cls = {q: sorted((sum(1 for x in X if x % q == t) for t in range(q)), reverse=True)[:7] for q in mods[1:]}
    print(name, "Z_%d" % n, X, "3-split", p['split'], "II\\F0", p['II'], "III\\F0", p['III'], "O*", p['O'], "N'", p['Np'], "bad", bad,
          "classes modulo", cls, "O* and N' disjoint:", not ((p['a_II'] | p['a_III']) & ~p['a_f0'] & p['a_N']).any())
    return X
out = {}
# r9 for C_8: (4,2,2) inside the class 2 modulo 3; P: 4, 4; P': 0, 0
# S1: 7: {t1,t2,p1,p2,p1',p2'} one class, s1..s6 single; 5: s1..s6 one class, t1, t2 single, {p1,p1'}, {p2,p2'}
S1 = [(2, 0, 1), (2, 0, 2), (2, 0, 3), (2, 0, 4), (5, 0, 5), (5, 0, 6), (8, 1, 0), (8, 2, 0), (4, 3, 0), (4, 4, 0), (0, 3, 0), (0, 4, 0)]
out['S1'] = (315, show("S1: (6,2,2,1,1) at 5, (6,1^6) at 7", 315, [9, 5, 7], S1))
# S2: 7: {t1,t2,t3,p1,p1'} one class, s1..s5 single, {p2,p2'}; 5: s1..s5,p2,p2' one class, t1,t2,t3 single, {p1,p1'}
S2 = [(2, 0, 1), (2, 0, 2), (2, 0, 3), (2, 0, 4), (5, 0, 5), (5, 1, 0), (8, 2, 0), (8, 3, 0), (4, 4, 0), (4, 0, 6), (0, 4, 0), (0, 0, 6)]
out['S2'] = (315, show("S2: (7,2,1,1,1) at 5, (5,2,1^5) at 7", 315, [9, 5, 7], S2))
# S3: 7: t1..t4 one class, s1..s4 single, {p1,p1'}, {p2,p2'}; 5: s1..s4,p1,p2,p1',p2' one class, t1..t4 single
S3 = [(2, 0, 1), (2, 0, 2), (2, 0, 3), (2, 0, 4), (5, 1, 0), (5, 2, 0), (8, 3, 0), (8, 4, 0), (4, 0, 5), (4, 0, 6), (0, 0, 5), (0, 0, 6)]
out['S3'] = (315, show("S3: (8,1,1,1,1) at 5, (4,2,2,1^4) at 7", 315, [9, 5, 7], S3))
# S4: two classes modulo 5, each (1,1,1,1,1) modulo 25 for C_8 u P and for C_8 u P'
S4 = [(2, 0), (2, 5), (2, 10), (2, 15), (5, 20), (5, 1), (8, 6), (8, 11), (4, 16), (4, 21), (0, 16), (0, 21)]
out['S4'] = (225, show("S4: two groups at level 2 of 5", 225, [9, 25], S4))
S5 = [(2, 0), (2, 5), (2, 10), (2, 15), (5, 1), (5, 6), (8, 11), (8, 16), (4, 20), (4, 21), (0, 20), (0, 21)]
out['S5'] = (225, show("S5: two groups at level 2 of 5, C_8 four and four", 225, [9, 25], S5))
import json
json.dump(out, open('struct146.json', 'w'))
