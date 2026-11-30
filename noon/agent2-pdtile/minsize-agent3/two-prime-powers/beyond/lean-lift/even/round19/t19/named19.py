"""Role T19.  Named multisets: the brief's nineteen elements (the eight conditions of Theorem 2 read from it; its
count on Z_4849845 and on smaller moduli), and systems built by hand around Theorem 2.  Exact counts by lib19;
in the setting M the exact set of bad signings is compared with the predicted set (setm19.predict)."""
import numpy as np
import lib19, setm19
def conditions(B, n):
    pr = setm19.predict(B, n)
    if pr is None: return None, None
    S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]; L = pr['live']; c4 = pr['disjoint']
    c5 = 11 in L and [len(t) for t in L[11][2]] == [9] and not L[11][3] and (S3 | S5) <= set(L[11][2][0])
    c6 = 13 in L and [len(t) for t in L[13][2]] == [7] and not L[13][3] and (S3 | S5) <= set(L[13][2][0])
    c7 = 17 in L and [len(t) for t in L[17][2]] == [3] and not L[17][3]
    c8 = bool(c5 and c6 and not ((set(L[13][2][0]) - S3 - S5) & set(L[11][2][0])))
    return pr, {'(iv)': bool(c4), '(v)': bool(c5), '(vi)': bool(c6), '(vii)': bool(c7), '(viii)': c8, '19 live': 19 in L}
def report(name, B, n, want=None):
    tot, byd = lib19.count(B, n, detail=True)
    pr, cond = conditions(B, n)
    line = '%s on Z_%d: %d bad signings' % (name, n, tot)
    if pr is not None:
        exact = lib19.badset(B, n); assert (exact == pr['all']).all()
        z = {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
        line += '; setting M; exact set = predicted set; |W| = %d, |Z_q| = %s; conditions: %s' % (2 * int(pr['W'].sum()), z, cond)
        assert (tot == 65526) == all(cond[k] for k in ('(iv)', '(v)', '(vi)', '(vii)', '(viii)'))
    else: line += '; not in the setting M'
    print(line); print('    by the least divisor:', byd)
    if want is not None: assert tot == want, (name, tot, want)
    return tot
def system(singles, primes):
    """singles: prime -> list of elements (p - 1 of them); the other elements are 0 modulo p"""
    n = 1
    for p in primes: n *= p
    B = []
    for t in range(19):
        res = [(singles[p].index(t) + 1) if t in singles[p] else 0 for p in primes]
        B.append(lib19.crt(res, primes))
    return B, n
if __name__ == '__main__':
    B19 = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
    n = 4849845
    report("the brief's multiset", B19, n, 65526)
    pr = setm19.predict(B19, n)
    print('    S_3 = %s, S_5 = %s, S_7 = %s (positions in the list); T_11 = %s; T_13 = %s; T_17 = %s' % (sorted(pr['S'][3]), sorted(pr['S'][5]), sorted(pr['S'][7]), sorted(pr['live'][11][2][0]), sorted(pr['live'][13][2][0]), sorted(pr['live'][17][2][0])))
    for q in (19, 17, 13, 11, 7, 5):
        report("the brief's multiset reduced, without the prime %d," % q, [b % (n // q) for b in B19], n // q)
    report("the brief's multiset reduced, without 17 and 19,", [b % 15015 for b in B19], 15015)
    # systems by hand: elements 0..18; S_3 = {0,1}, S_5 = {2..5}, S_7 = {6..11}, the seven others 12..18
    S3, S5, S7 = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11]
    def comp(T): return [t for t in range(19) if t not in T]
    P7 = [3, 5, 7, 11, 13, 17, 19]
    base = {3: S3, 5: S5, 7: S7, 11: comp(S3 + S5 + [12, 13, 14]), 13: comp(S3 + S5 + [15]), 17: comp([16, 17, 18]), 19: list(range(1, 19))}
    B, n = system(base, P7); report('V1: the eight conditions (T_11 = S_3 + S_5 + {12,13,14}, T_13 = S_3 + S_5 + {15})', B, n, 65526)
    B, n = system(base, P7[:-1]); report('V2: V1 without the prime 19', B, n, 65526)
    v = dict(base); v[13] = comp(S3 + S5 + [12]); B, n = system(v, P7); report('V3: (viii) fails (T_13 = S_3 + S_5 + {12}, and 12 is in T_11)', B, n, 65524)
    v = dict(base); v[11] = comp(S3 + S5 + [6, 7, 8]); B, n = system(v, P7); report('V4: T_11 = S_3 + S_5 + three single elements of 7', B, n, 65526)
    v = dict(base); v[17] = comp([0, 2, 6]); B, n = system(v, P7); report('V5: T_17 = one single element of each of 3, 5, 7', B, n, 65526)
    v = dict(base); v[11] = comp(S3 + S7 + [12]); B, n = system(v, P7); report('V6: (v) fails: T_11 = S_3 + S_7 + {12}', B, n)
    v = dict(base); v[13] = comp(S3 + [12, 13, 14, 15, 16]); B, n = system(v, P7); report('V7: (vi) fails: T_13 = S_3 + five others', B, n)
    v = dict(base); v[7] = [0, 7, 8, 9, 10, 11]; B, n = system(v, P7); report('V8: (iv) fails: a single element of 3 is a single element of 7', B, n)
    v = dict(base); v[11] = comp(S3 + S5 + [12, 13, 14]); v[13] = comp(S3 + S5 + [15]); v[17] = comp([16, 17, 18]); v[19] = list(range(1, 19))
    B, n = system(v, P7); B[18] = lib19.crt([B[18] % (n // 17), B[0] % 17], [n // 17, 17]); report('V9: (vii) fails: classes (2,2,1^15) modulo 17 (element 18 moved to the class of element 0)', B, n, 65520)
    print('    classes modulo 17 of V9:', lib19.sizes(B, 17))
