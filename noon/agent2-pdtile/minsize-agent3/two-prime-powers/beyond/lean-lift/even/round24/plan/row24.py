"""Second map for twenty-four elements: the main row (20,2,2), case by case, with the numbers of the texts that exist.
For every heavy list of B (N24, Lemma N24 (b)) and every way in which the two pairs P, P' can lie in the classes modulo
5^i: the lists of A = B - P', A' = B - P and C = B - P - P'; the bound for |S| from U22's Statement 4 by the list of
A or A' (given the hypothesis (H) of its Statement 5); the largest |Z(C)| for which the sum
    335920 + 4*|Z(C)| + |S| + |N'(B)|   stays at most 501954 (= 3206110 - C(24,12)),
and whether the numbers of Z20 give that.  Also: the part of S at the multiples of 5^i by the placement (a formula
by hand, NOT a statement of a text), and what a lemma with it would leave to ask of |Z(C)|.
Every number here is arithmetic on numbers of the texts named in plan24-second.md; nothing is a proof.
usage: row24.py"""
from math import comb
from itertools import combinations_with_replacement
T = 335920; TARGET = 3206110 - comb(24, 12)
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
       (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
       (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
NH22 = 5174; NH24 = 17440
Z7 = 32872                      # Z20, Theorem 7: every C
Z7b = 32346                     # Z20, Theorem 7: every C whose 3-split is not (16,2,2)
ZH = 31850                      # Z20, Theorem 6: under (H), C meets at most four classes
assert sorted(N24) == sorted(tuple(sorted(l, reverse=True)) for l in combinations_with_replacement(range(2, 18, 2), 5) if sum(l) == 24)
def u22(lst):
    l = tuple(sorted((x for x in lst), reverse=True))
    if len(l) == 5 and all(x > 0 and x % 2 == 0 for x in l): return U22[l], l
    return NH22, None
def pure(sizes):
    tot = 0
    for s in range(-max(sizes), max(sizes) + 1):
        if s == 0: continue
        p = 1
        for c in sizes:
            if (c + s) % 2 or abs(s) > c: p = 0; break
            p *= comb(c, (c + s) // 2)
        tot += p
    return tot
def s5_inside(L, c):
    """both pairs inside the class c (not all of it): the signings of S at the multiples of 5^i, by hand"""
    s = L[c]; tot = 0
    for u in range(-s, s + 1):
        if u == 0: continue
        p = 1
        for k, sk in enumerate(L):
            if k == c: continue
            if (sk + u) % 2 or abs(u) > sk: p = 0; break
            p *= comb(sk, (sk + u) // 2)
        if not p: continue
        for tau in (2, -2):
            x = s - 4 + u + tau
            if x % 2 == 0 and 0 <= x // 2 <= s - 4: tot += comb(s - 4, x // 2) * p
    return tot
print('the number to reach outside sum 0: %d; T = %d; so 4*|Z(C)| + |S| + |N\'(B)| may have %d' % (TARGET, T, TARGET - T))
print('B not heavy: %d + 4*%d + %d + %d = %d (%d to spare)' % (T, Z7, 8206, NH24, T + 4 * Z7 + 8206 + NH24, TARGET - (T + 4 * Z7 + 8206 + NH24)))
print('single bounds with |S| <= 8206 need |N\'(B)| <= %d; with |S| <= 7714: %d' % (TARGET - T - 4 * Z7 - 8206, TARGET - T - 4 * Z7 - 7714))
print()
print('| list of B at 5 | N\'(B) at most | where the pairs lie | list of A, of A\' | list of C | |S| at most (U22) | |Z(C)| may be at most | closes by Theorem 7 (32872)? | by 32346 (not (16,2,2))? | part of S at 5 by hand | then |Z(C)| may be |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
summary = {}
for L in sorted(N24, key=lambda l: -N24[l]):
    n = N24[L]; rows = {}
    sizes = sorted(set(L), reverse=True)
    def idx(s, skip=()):                # index of a class of size s not in skip
        for k, x in enumerate(L):
            if x == s and k not in skip: return k
    # P' and P each inside one class (the placements with a split pair are treated below)
    for sa in sizes:
        a = idx(sa)
        # (1) both pairs in the class a
        if sa >= 4:
            Lc = list(L); Lc[a] -= 4; La = list(L); La[a] -= 2
            name = 'P u P\' is a class of four' if sa == 4 else 'both pairs inside one class of %d' % sa
            s5 = pure(La) if sa == 4 else s5_inside(L, a)
            rows[name] = (La, La, Lc, s5)
        # (2) the pairs in two different classes a, b
        for sb in sizes:
            if sb > sa: continue
            b = idx(sb, skip=(a,))
            if b is None: continue
            La = list(L); La[b] -= 2; La2 = list(L); La2[a] -= 2; Lc = list(L); Lc[a] -= 2; Lc[b] -= 2
            rows['P inside a class of %d, P\' inside another class of %d' % (sa, sb)] = (La, La2, Lc, 0)
    # (3) a pair with its two elements in two different classes: A' (or A) is not heavy
    rows['a pair with its elements in two classes'] = (None, None, None, None)
    for name, (La, La2, Lc, s5) in rows.items():
        if La is None:
            S = NH22; la = la2 = 'not heavy'; lc = '-'
        else:
            S1, l1 = u22(La); S2, l2 = u22(La2); S = min(S1, S2)
            la = str(tuple(sorted(La, reverse=True))).replace(' ', '') if l1 else 'not heavy (%s)' % str(tuple(sorted(La, reverse=True))).replace(' ', '')
            la2 = str(tuple(sorted(La2, reverse=True))).replace(' ', '') if l2 else 'not heavy (%s)' % str(tuple(sorted(La2, reverse=True))).replace(' ', '')
            lc = str(tuple(sorted(Lc, reverse=True))).replace(' ', '')
        zmay = (TARGET - T - n - S) // 4
        misses = Lc is not None and min(Lc) == 0
        zh = ''
        if L == (6, 6, 4, 4, 4) and misses: zh = ' (Z20, Theorem 6: 31850; 31848 if no level of 7 is live for C)'
        if s5 is None: s5txt = '-'; z2 = '-'
        else:
            rest = 514                 # N22, Lemma A22: at most 514 signings of A outside sum 0 at divisors prime to 15
            s5txt = '%d (+ at most %d prime to 15, + higher levels of 5 for a class of ten or more)' % (s5, rest); z2 = str((TARGET - T - n - (s5 + rest)) // 4)
        print('| %s | %d | %s | %s, %s | %s | %d | %d%s | %s | %s | %s | %s |' % (str(L).replace(' ', ''), n, name, la, la2, lc, S, zmay, zh, 'yes' if zmay >= Z7 else 'NO, %d short' % (Z7 - zmay), 'yes' if zmay >= Z7b else 'NO, %d short' % (Z7b - zmay), s5txt, z2))
        summary.setdefault(L, []).append((name, S, zmay))
print()
print('by list: the least number that |Z(C)| may have over the placements, with |S| from U22 alone:')
for L in sorted(N24, key=lambda l: -N24[l]):
    worst = min(summary[L], key=lambda r: r[2])
    print('   %s: %d (%s); closes by Theorem 7: %s; closes if |Z(C)| <= 32346 for every C: %s' % (str(L).replace(' ', ''), worst[2], worst[0], 'yes' if worst[2] >= Z7 else 'no', 'yes' if worst[2] >= Z7b else 'no'))
print()
print('case (alpha) of (6,6,4,4,4): %d + 4*31848 + 7714 + 30928 = %d; with 31850: %d (%+d)' % (T, T + 4 * 31848 + 7714 + 30928, T + 4 * 31850 + 7714 + 30928, T + 4 * 31850 + 7714 + 30928 - TARGET))
print('the trade at 7, case (alpha), X_W = 31850: with |A(B)| <= 2016 (N24, Lemma A24, B not one of its four full groups at 7): %d (%+d)' % (T + 4 * 31850 + 7714 + 28872 + 2016, T + 4 * 31850 + 7714 + 28872 + 2016 - TARGET))
for nm, a7 in (('(6,4,4,4,2,2,2)', 1920), ('(6,6,4,2,2,2,2)', 1800), ('(8,4,4,2,2,2,2)', 1792)):
    print('   B one full group %s at 7: N\' <= 28872 + %d + 8: %d (%+d)' % (nm, a7, T + 4 * 31850 + 7714 + 28872 + a7 + 8, T + 4 * 31850 + 7714 + 28872 + a7 + 8 - TARGET))
print('   B one full group (4,4,4,4,4,2,2) at 7, the pairs in two classes modulo 7^l, no signing of S at 3^(j_0)*7^l (to be proved): |S| <= 7200 + 2: %d (%+d); with |S| <= 7200 + 350: %d (%+d)' % (T + 4 * 31850 + 7202 + 30928, T + 4 * 31850 + 7202 + 30928 - TARGET, T + 4 * 31850 + 7550 + 30928, T + 4 * 31850 + 7550 + 30928 - TARGET))
print('cases with C meeting all five classes, (6,6,4,4,4): 4*32872 + |S| + 30928 closes only if |S| <= %d' % (TARGET - T - 30928 - 4 * Z7))
print('   (beta) with |S| <= 3852 + 514 = 4366: |Z(C)| may be %d; (delta) with U22\'s 5174: %d' % ((TARGET - T - 30928 - 4366) // 4, (TARGET - T - 30928 - 5174) // 4))
# the other rows, not heavy, with H24's 17440 for N24 (c)'s 24868
import table24 as t
R = t.Rules(24, 30928, t.os24)
print()
print('the other rows of three even classes, B not heavy (N\' <= 17440): what S\' + III may have, against the Rules and existing pair lemmas:')
for sp in ((18, 4, 2), (16, 6, 2), (16, 4, 4), (14, 8, 2), (14, 6, 4), (12, 10, 2), (12, 8, 4), (12, 6, 6), (10, 10, 4), (10, 8, 6), (8, 8, 8)):
    E, S, III = R.row(sp); lem = t.III_lemma(sp, t.PAIR); III2 = min(III, lem[0]) if lem else III
    left = TARGET - E - NH24
    print('   %s: may have %d; Rules and lemmas give %d + %d = %d: %s' % (sp, left, S, III2, S + III2, 'closed for B not heavy (%d to spare)' % (left - S - III2) if S + III2 <= left else 'open by %d' % (S + III2 - left)))
