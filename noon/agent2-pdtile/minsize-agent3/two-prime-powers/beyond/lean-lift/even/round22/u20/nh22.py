"""U20: test of Lemma NH22 (twenty-two elements that are not heavy: |N'| <= 6780) with its clauses.
Exact counts by cnt22.analyse / cnt22.bad_sets (N22's counter, copied); multisets built from residues (build22, copied).
ASSERTED for every multiset B of twenty-two elements (modulus prime to 3):
 (N22)  |N'(B)| <= 8206; if B is not heavy: |N_5(B) minus F_0| <= 4100;
 (NH)   if B is not heavy: |N'(B)| <= 6780;
 (i)    if B is not heavy and |N_5(B) minus F_0| > 3552: B = H + {u, u'}, H a class of B modulo 5^(i-1) with twenty elements that has five
        classes modulo 5^i with sizes (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2) or (8,4,4,2,2);
 (i')   whenever B = H + {u, u'} with H such a class with a list of H20 (the four and (8,6,2,2,2)): every signing of N'(B) is bad at
        5^i or at some divisor prime to 5 (as sets), and |N'(B)| <= (4100, 3840, 3600, 3584, 3360 by the list) + 514;
 (ii)   if |N_7(B) minus F_0| > 2796: B is one full group at a level of 5 with sizes (18,1,1,1,1) or (13,6,1,1,1), N_5(B) minus F_0 is
        empty and |N'(B)| <= 3898;
 (iii)  otherwise (not heavy, neither (i) nor (ii)): |N'(B)| <= 6780 (this is (NH) again).
 (10)   Statement 10 (added after the runs 21, 22, 23, which are kept as run, with the program as `nh22.as-run-21-22-23.py`):
        (iv) a level i of 5 with exactly one full group, of five even sizes of at most 8, at most eight other elements and a signing outside
             F_0 bad at 5^i: every signing of N'(B) is bad at 5^i or at a divisor prime to 5 (as sets), |N'| <= 4614;
        (v)  H + {u, u'} with H = (10,4,2,2,2) or (12,2,2,2,2): outside Pure_i, A(B) and the divisors with a higher power of 5 at most 0, 4
             signings; with a higher power of 5 (and not in Pure_i or A(B)) at most 192, 256; |N'| <= 4066, 3942;
        (vi) two full groups (13,1,1,1,1) and (1,1,1,1,1) at one level: at most 4 signings outside Pure_i and A(B); |N'| <= 3950;
        (vii) not heavy with |N_5 minus F_0| > 2772: one of the structures of (iv), (v), (vi);  and |N'| <= 6000 if B is not heavy.
 (after) ADDED AFTER THE REPORTS, asserted in every run from then on: Statement 13 (if |N_7 minus F_0| > 2540: |N_5 minus F_0| = 0 and
        |N'| <= 3864); the second referee's E2 (two odd full groups that are all of B, not (13,1^4) with (1^5): N' = Pure_i + A as sets,
        |N'| <= 3286), E3 (one even full group at the lowest level with a signing, largest + least size <= 12: no lower level live; every
        signing of N' at 5^i, at a divisor prime to 5 or at a divisor with a higher power of 5; the number of the last at most the bound),
        E4, E5; Statement 14 (Theorem E): |N'| <= 4614 if B is not heavy.  New family e22 (the structures of E2 to E5).
usage: nh22.py SEED SECONDS MODE     MODE = five | seven | five2 | e22 | blocks | named | climb (a search among the multisets that are not heavy)
(the climbs of run 23 started from the families seven and five; later climbs start from five2 as well)"""
import sys, time, random
import numpy as np
from collections import Counter
import cnt22, build22, gen20
from math import comb
seed, secs, MODE = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed); gen20.init(seed + 1000, 22)
H20 = {(4, 4, 4, 4, 4): 4100, (6, 4, 4, 4, 2): 3840, (6, 6, 4, 2, 2): 3600, (8, 4, 4, 2, 2): 3584, (8, 6, 2, 2, 2): 3360}
def sizes5(B, i, cls=None):
    return tuple(sorted(Counter(b % 5 ** i for b in B).values(), reverse=True))
def full_group5(B, n):
    """(i, sizes) if B is one full group at level i of 5: one class modulo 5^(i-1), five classes modulo 5^i; else None"""
    i = 1
    while n % 5 ** i == 0:
        c = sizes5(B, i)
        if len(c) == 5: return i, c
        if len(c) > 1: return None
        i += 1
    return None
def h_plus_two(B, n):
    """(i, sizes) if some class of B modulo 5^(i-1) has exactly twenty elements and five classes modulo 5^i; else None"""
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(b % 5 ** (i - 1) for b in B)
        for c, k in cl.items():
            if k == 20:
                H = [b for b in B if b % 5 ** (i - 1) == c]; s = sizes5(H, i)
                if len(s) == 5: return i, s
        i += 1
    return None
st = Counter(); best = {'not heavy': (0, None)}
def check(B, n, tag=''):
    res, bs = cnt22.analyse(B, n)
    NPc = res['Nprime']; N5 = res.get('N5', 0); N7 = res.get('N7', 0)
    fg = full_group5(B, n); heavy = fg is not None and all(x % 2 == 0 for x in fg[1])
    st['multisets'] += 1
    assert NPc <= 8206, ('N22', B, n, NPc)
    assert N7 <= 3432, ('the by-product of Statement 8 (ii): N7 <= 3432', B, n, N7)      # added for the runs blocks-28, seven-29 (the run seven-27 started in the second in which this line was written: it may or may not have it)
    if heavy: st['heavy'] += 1; return res
    st['not heavy'] += 1
    assert N5 <= 4100, ('N22 (5)', B, n, N5)
    assert NPc <= 6780, ('NH', B, n, NPc, res)
    if NPc > best['not heavy'][0]: best['not heavy'] = (NPc, (n, B, {k: v for k, v in res.items() if k != 'live'}))
    st['largest N5 + N7 among the multisets that are not heavy'] = max(st['largest N5 + N7 among the multisets that are not heavy'], N5 + N7)
    hp = h_plus_two(B, n)
    if N5 > 3552:
        st['(i): not heavy with N5 > 3552'] += 1
        assert hp is not None and hp[1] in H20 and hp[1] != (8, 6, 2, 2, 2), ('(i) structure', B, n, N5, hp)
    if hp is not None and hp[1] in H20:
        i = hp[0]; st["(i'): H + two with %s" % (hp[1],)] += 1
        F0 = bs[1]; NP = np.zeros_like(F0); PA = np.zeros_like(F0); pure = np.zeros_like(F0)
        for d in bs:
            if d == 1: continue
            NP |= bs[d]
            if d % 5 != 0 or d == 5 ** i: PA |= bs[d]
            if d == 5 ** i: pure |= bs[d]
        NP &= ~F0; PA &= ~F0; pure &= ~F0
        assert (NP == PA).all(), ("(i') sets", B, n, hp)
        assert 2 * int(pure.sum()) <= H20[hp[1]] and NPc <= H20[hp[1]] + 514, ("(i') numbers", B, n, hp, NPc)
        k_ = "largest N' met for H + two with %s" % (hp[1],); st[k_] = max(st[k_], NPc)
    if N7 > 2796:
        st['(ii): N7 > 2796'] += 1
        assert fg is not None and fg[1] in ((18, 1, 1, 1, 1), (13, 6, 1, 1, 1)), ('(ii) structure', B, n, N7, fg)
        assert N5 == 0 and NPc <= 3898, ('(ii) numbers', B, n, N5, NPc)
        st['(ii): largest N\' met'] = max(st['(ii): largest N\' met'], NPc)
    # ---- Statement 10 (added after the runs 21, 22, 23; those runs asserted Statement 8 only)
    k10 = None; i = 1; F0 = bs[1]
    while n % 5 ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        full = sorted([tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5], reverse=True)
        R = sum(sum(c.values()) for c in groups.values() if len(c) < 5)
        if len(full) == 1 and all(x % 2 == 0 and x <= 8 for x in full[0]) and R <= 8 and (bs[5 ** i] & ~F0).any(): k10 = ('iv', i, full[0], R)
        elif len(full) == 1 and R == 2 and full[0] in ((10, 4, 2, 2, 2), (12, 2, 2, 2, 2)): k10 = ('v', i, full[0], R)
        elif full == [(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]: k10 = ('vi', i, full[0], R)
        if k10: break
        i += 1
    if k10:
        kind, i, s10, R10 = k10
        NP = np.zeros_like(F0); PA = np.zeros_like(F0); HI = np.zeros_like(F0)
        for d in bs:
            if d == 1: continue
            NP |= bs[d]
            if d % 5 != 0 or d == 5 ** i: PA |= bs[d]
            if d % 5 ** (i + 1) == 0: HI |= bs[d]
        NP &= ~F0; PA &= ~F0; HI &= ~F0
        rest = 2 * int((NP & ~PA & ~HI).sum()); hi = 2 * int((NP & HI & ~PA).sum())
        key = '(%s) %s with %d other elements' % (kind, s10, R10) if kind != 'vi' else '(vi) (13,1,1,1,1) and (1,1,1,1,1)'
        st['Statement 10 ' + key] += 1; st['Statement 10 ' + key + ": largest N'"] = max(st['Statement 10 ' + key + ": largest N'"], NPc)
        if kind == 'iv':
            assert rest == 0 and hi == 0 and NPc <= 4614, ('10 (iv)', B, n, k10, rest, hi, NPc)
        elif kind == 'v':
            ten = s10 == (10, 4, 2, 2, 2)
            assert rest <= (0 if ten else 4) and hi <= (192 if ten else 256) and NPc <= (4066 if ten else 3942), ('10 (v)', B, n, k10, rest, hi, NPc)
            st['Statement 10 ' + key + ': largest number outside Pure, A and the higher levels'] = max(st['Statement 10 ' + key + ': largest number outside Pure, A and the higher levels'], rest)
            st['Statement 10 ' + key + ': largest number at the higher levels'] = max(st['Statement 10 ' + key + ': largest number at the higher levels'], hi)
        else:
            assert rest <= 4 and hi == 0 and NPc <= 3950, ('10 (vi)', B, n, k10, rest, hi, NPc)
            st['Statement 10 ' + key + ': largest number outside Pure and A'] = max(st['Statement 10 ' + key + ': largest number outside Pure and A'], rest)
    if N5 > 2772:
        st['Statement 10 (vii): not heavy with N5 > 2772'] += 1
        assert k10 is not None, ('10 (vii) structure', B, n, N5)
    assert NPc <= 6000, ('10: 6000', B, n, NPc, res)
    # ---- ADDED AFTER THE REPORTS: the second referee's E1 to E5 and Theorem E (Statements 13 and 14 of the text)
    assert NPc <= 4614, ('Statement 14 (Theorem E): 4614', B, n, NPc, res)
    if N7 > 2540:
        st['after: Statement 13: N7 > 2540'] += 1; assert N5 == 0 and NPc <= 3864, ('Statement 13', B, n, N7, N5, NPc)
    if N5 > 0: st['after: largest N7 when N5 > 0'] = max(st['after: largest N7 when N5 > 0'], N7)
    a5 = 0
    while n % 5 ** (a5 + 1) == 0: a5 += 1
    lev = {}
    for i in range(1, a5 + 1):
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        lev[i] = (sorted([tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5], reverse=True),
                  sorted([x for c in groups.values() if len(c) < 5 for x in c.values()], reverse=True), sorted(Counter(b % 5 ** i for b in B).values(), reverse=True))
    i0 = next((i for i in range(1, a5 + 1) if (bs[5 ** i] & ~F0).any()), None)
    def sets_at(i):
        NP_ = np.zeros_like(F0); PA_ = np.zeros_like(F0); HI_ = np.zeros_like(F0)
        for d in bs:
            if d == 1: continue
            NP_ |= bs[d]
            if d % 5 != 0 or d == 5 ** i: PA_ |= bs[d]
            if d % 5 ** (i + 1) == 0: HI_ |= bs[d]
        return NP_ & ~F0, PA_ & ~F0, HI_ & ~F0
    for i in range(1, a5 + 1):
        full, rest, allcl = lev[i]
        if len(full) == 2 and not rest and all(x % 2 for g in full for x in g) and full != [(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]:
            NP_, PA_, HI_ = sets_at(i); st['after: E2: two odd full groups that are all of B'] += 1
            assert (NP_ == PA_).all() and NPc <= 3286, ('E2', B, n, full, NPc)
            st["after: E2: largest N'"] = max(st["after: E2: largest N'"], NPc)
    if i0 is not None:
        full, rest, allcl = lev[i0]
        if len(full) == 1 and all(x % 2 == 0 for x in full[0]) and full[0][0] + full[0][-1] <= 12:
            st['after: E3: one even full group at the lowest level, largest + least size <= 12'] += 1
            for j in range(1, i0): assert not lev[j][0], ('E3 (a)', B, n, i0, j)
            NP_, PA_, HI_ = sets_at(i0)
            assert not (NP_ & ~PA_ & ~HI_).any(), ('E3 (b)', B, n, full, rest)
            p1 = 1; p0 = 1
            for x in allcl: p1 *= comb(x, x // 2) + {10: 2, 12: 8}.get(x, 0); p0 *= comb(x, x // 2)
            hi = 2 * int((NP_ & HI_ & ~PA_).sum())
            if max(allcl) <= 12: assert hi <= p1 - p0, ('E3: the signings at higher levels', B, n, full, rest, hi, p1 - p0)
            st['after: E3: largest number at the higher levels (outside Pure and A)'] = max(st['after: E3: largest number at the higher levels (outside Pure and A)'], hi)
            st["after: E3: largest N'"] = max(st["after: E3: largest N'"], NPc)
        if full == [(11, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and rest == [2]:
            NP_, PA_, HI_ = sets_at(i0); st['after: E4: (1^5), (11,1^4) and two'] += 1
            assert (NP_ == PA_).all() and NPc <= 1848 + 514, ('E4', B, n, NPc)
            st["after: E4: largest N'"] = max(st["after: E4: largest N'"], NPc)
        if full == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and sum(rest) == 12:
            if rest == [12]:
                NP_, PA_, HI_ = sets_at(i0); st['after: E5: (1^5), (1^5) and one class of twelve'] += 1
                assert (NP_ == PA_).all() and NPc <= 1848 + 514, ('E5 one class', B, n, NPc)
                st["after: E5 (one class): largest N'"] = max(st["after: E5 (one class): largest N'"], NPc)
            else:
                p5 = 2 * int((bs[5 ** i0] & ~F0).sum()); st['after: E5: (1^5), (1^5) and twelve in several classes'] += 1
                assert p5 <= 1008, ('E5 several classes', B, n, p5)
                st['after: E5 (several classes): largest number at 5^i'] = max(st['after: E5 (several classes): largest number at 5^i'], p5)
    st['largest N7 among the multisets that are not heavy'] = max(st['largest N7 among the multisets that are not heavy'], N7)
    st['largest N5 among the multisets that are not heavy'] = max(st['largest N5 among the multisets that are not heavy'], N5)
    return res
def res7_blocks(q=7):
    """residues modulo 7: one of the structures with many signings at divisors prime to 15, or blocks"""
    u = rng.random()
    if u < 0.5: return build22.from_sizes(rng.choice([(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2), (16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1), (4, 3, 3, 3, 3, 3, 3)]), 7, rng)
    if u < 0.8:
        l = [rng.randrange(7) for _ in range(11)]; return [l[t // 2] for t in range(22)]
    return [rng.randrange(7) for _ in range(22)]
def other(q):
    u = rng.random()
    if q == 11 and u < 0.4: return build22.from_sizes((2,) * 11, 11, rng)
    if q == 11 and u < 0.6: return build22.from_sizes((12,) + (1,) * 10, 11, rng)
    if q == 13 and u < 0.5: return build22.from_sizes((10,) + (1,) * 12, 13, rng)
    if u < 0.8:
        l = [rng.randrange(q) for _ in range(11)]; return [l[t // 2] for t in range(22)]
    return [rng.randrange(q) for _ in range(22)]
def five():
    """H + {u, u'}: twenty elements in one class modulo 5 with five classes modulo 25 (a list of H20, now and then another even list or
    one element moved), two more elements in another class modulo 5; 7, 11, 13 structured or random"""
    mods = rng.choice([[25, 7], [25, 7], [25, 7, 11], [25, 7, 11], [25, 7, 13], [25, 11], [25, 7, 11, 13], [125, 7]])
    lst = rng.choice(list(H20) + [(4, 4, 4, 4, 4)] * 3 + [(10, 4, 2, 2, 2), (12, 2, 2, 2, 2)])
    c = rng.randrange(5); perm = rng.sample(range(5), 5); r25 = []
    for t, s in enumerate(lst): r25 += [c + 5 * perm[t]] * s
    c2 = rng.choice([x for x in range(5) if x != c]); a = rng.randrange(5)
    r25 += [c2 + 5 * a, c2 + 5 * (a if rng.random() < 0.8 else rng.randrange(5))]
    if rng.random() < 0.15: r25[rng.randrange(22)] = rng.randrange(25)
    if mods[0] == 125:
        u = rng.random()
        r25 = [x + 25 * (0 if u < 0.5 else rng.randrange(5)) for x in r25]
    idx = list(range(22)); rng.shuffle(idx); r25 = [r25[j] for j in idx]
    lists = [r25]
    for q in mods[1:]: lists.append(res7_blocks() if q == 7 else other(q))
    return build22.build(lists, mods)
EVEN5 = [(a, b, c_, d, e) for a in (2, 4, 6, 8) for b in (2, 4, 6, 8) for c_ in (2, 4, 6, 8) for d in (2, 4, 6, 8) for e in (2, 4, 6, 8) if a >= b >= c_ >= d >= e and 14 <= a + b + c_ + d + e <= 20]
def e22():
    """ADDED AFTER THE REPORTS: the structures of the second referee's E2 to E5 at the second level of 5: 'e2' two odd full groups that are all
    of B; 'e3' one even full group with largest + least size at most 12 and the other elements in even classes elsewhere (among them a class
    of ten or twelve; with 125 that class a full group (2,2,2,2,2) or (4,2,2,2,2) one level up); 'e4' (1^5), (11,1^4) and a class of two;
    'e5' (1^5), (1^5) and twelve others in one class or in several even classes."""
    mods = rng.choice([[25, 7], [25, 7], [25, 7, 11], [125, 7], [125, 7], [25, 11]])
    kind = rng.choice(['e2', 'e2', 'e3', 'e3', 'e3', 'e4', 'e5', 'e5']); cls5 = rng.sample(range(5), 5)
    def grp(c, sizes):
        perm = rng.sample(range(5), 5); out = []
        for t, x in enumerate(sizes): out += [c + 5 * perm[t]] * x
        return out
    def oddsizes(m):
        p = [1] * 5
        for _ in range((m - 5) // 2): p[0 if rng.random() < 0.6 else rng.randrange(5)] += 2
        return p
    if kind == 'e2':
        a = rng.choice([5, 7, 9, 11, 13, 15, 17]); r = grp(cls5[0], oddsizes(a)) + grp(cls5[1], oddsizes(22 - a))
    elif kind == 'e3':
        H, others = rng.choice([((2, 2, 2, 2, 2), [12]), ((2, 2, 2, 2, 2), [10, 2]), ((4, 2, 2, 2, 2), [10]), ((10, 2, 2, 2, 2), [4]), ((10, 2, 2, 2, 2), [2, 2]), ((10, 4, 2, 2, 2), [2]),
                                ((4, 4, 2, 2, 2), [8]), ((4, 4, 2, 2, 2), [4, 4]), ((6, 4, 2, 2, 2), [6]), ((6, 6, 2, 2, 2), [2, 2]), ((8, 4, 2, 2, 2), [4]), ((4, 4, 4, 4, 2), [2, 2]),
                                ((2, 2, 2, 2, 2), [6, 6]), ((2, 2, 2, 2, 2), [8, 4]), ((6, 2, 2, 2, 2), [8]), ((4, 4, 4, 4, 4), [2])])
        r = grp(cls5[0], H)
        for j, x in enumerate(others): r += [cls5[1 + (j if rng.random() < 0.7 else 0)] + 5 * rng.randrange(5)] * x
    elif kind == 'e4':
        r = grp(cls5[0], (11, 1, 1, 1, 1)) + grp(cls5[1], (1, 1, 1, 1, 1)) + [cls5[2] + 5 * rng.randrange(5)] * 2
    else:
        r = grp(cls5[0], (1, 1, 1, 1, 1)) + grp(cls5[1], (1, 1, 1, 1, 1))
        if rng.random() < 0.5: r += [cls5[2] + 5 * rng.randrange(5)] * 12
        else:
            for x in rng.choice([[10, 2], [8, 4], [6, 6], [6, 4, 2], [4, 4, 4]]): r += [cls5[2 + rng.randrange(2)] + 5 * rng.randrange(5)] * x
    assert len(r) == 22
    if mods[0] == 125:
        top, cnt_ = Counter(r).most_common(1)[0]
        if cnt_ in (10, 12) and rng.random() < 0.8:
            dig = [j // 2 for j in range(10)] if cnt_ == 10 else [0, 0] + [j // 2 for j in range(10)]
            it = iter(dig); r = [x + 25 * next(it) if x == top else x for x in r]
        else:
            u = rng.random(); r = [x + 25 * (0 if u < 0.5 else rng.randrange(5)) for x in r]
    lists = [r]
    for q in mods[1:]: lists.append(res7_blocks() if q == 7 else other(q))
    if rng.random() < 0.08:
        j = rng.randrange(22); t = rng.randrange(len(mods)); lists[t][j] = rng.randrange(mods[t])
    return build22.build(lists, mods)
def five2(force=None):
    """the structures of Statement 10 at the second level of 5: 'g5': one full group of five even sizes of at most 8 with fourteen to twenty
    elements, the other elements in classes of two or four elsewhere; 'v10', 'v12': H = (10,4,2,2,2) or (12,2,2,2,2) and a class of two (with
    125: the big class a full group (2,2,2,2,2) or (4,2,2,2,2) one level up); 'odd': two full groups (13,1,1,1,1) and (1,1,1,1,1).
    Modulo 7: random, structured, or 'special' (the big class in pairs in six classes, or in six pairs and one, and every other element in the
    seventh class: the form in which the exceptional signings of (v) and (vi) exist)."""
    mods = rng.choice([[25, 7], [25, 7], [25, 7, 11], [125, 7], [125, 7], [25, 7, 13], [125, 11], [25, 11, 13]])
    q5 = mods[0]; kind = force or rng.choice(['g5', 'g5', 'v10', 'v12', 'odd', 'odd'])
    c = rng.randrange(5); perm = rng.sample(range(5), 5); others = [x for x in range(5) if x != c]; r = []
    if kind == 'g5':
        lst = rng.choice(EVEN5)
        for t, s in enumerate(lst): r += [c + 5 * perm[t]] * s
        while len(r) < 22:
            c2 = rng.choice(others); a = rng.randrange(5); k_ = min(rng.choice([2, 2, 4]), 22 - len(r)); r += [c2 + 5 * a] * k_
    elif kind in ('v10', 'v12'):
        lst = (10, 4, 2, 2, 2) if kind == 'v10' else (12, 2, 2, 2, 2)
        for t, s in enumerate(lst): r += [c + 5 * perm[t]] * s
        c2 = rng.choice(others); r += [c2 + 5 * rng.randrange(5)] * 2
    else:
        lst = (13, 1, 1, 1, 1)
        for t, s in enumerate(lst): r += [c + 5 * perm[t]] * s
        c2 = rng.choice(others); r += [c2 + 5 * t for t in range(5)]
    big = lst[0]
    if q5 == 125:
        if kind in ('v10', 'v12') and rng.random() < 0.7:
            dig = []
            for t, s in enumerate((2, 2, 2, 2, 2) if big == 10 else (4, 2, 2, 2, 2)): dig += [t] * s
            rng.shuffle(dig); r = [x + 25 * (dig[j] if j < big else 0) for j, x in enumerate(r)]
        else:
            u = rng.random(); r = [x + 25 * (0 if u < 0.5 else rng.randrange(5)) for x in r]
    lists = [r]
    for q in mods[1:]:
        if q == 7 and kind in ('v12', 'odd') and rng.random() < 0.5:
            p7 = rng.sample(range(7), 7); lists.append([p7[j // 2] if j < big else p7[6] for j in range(22)])
        elif q == 7: lists.append(res7_blocks())
        else: lists.append(other(q))
    if rng.random() < 0.1:
        j = rng.randrange(22); t = rng.randrange(len(mods)); lists[t][j] = rng.randrange(mods[t])
    return build22.build(lists, mods)
S7 = [(16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1), (11, 6, 1, 1, 1, 1, 1), (11, 4, 3, 1, 1, 1, 1), (14, 3, 1, 1, 1, 1, 1), (9, 8, 1, 1, 1, 1, 1), (12, 5, 1, 1, 1, 1, 1),
      (9, 5, 4, 1, 1, 1, 1), (10, 7, 1, 1, 1, 1, 1), (7, 7, 4, 1, 1, 1, 1), (9, 6, 3, 1, 1, 1, 1), (15, 1, 1, 1, 1, 1, 1, 1), (11, 4, 1, 1, 1, 1, 1, 2), (14, 1, 1, 1, 1, 1, 1, 2), (9, 1, 1, 1, 1, 1, 1, 7)]
def odd_parts5(m):
    p = [1] * 5
    for _ in range((m - 5) // 2): p[0 if rng.random() < 0.7 else rng.randrange(5)] += 2
    return p
def seven():
    """a full group with single elements at 7 (the structures at the top of Tool B's list, some with elements outside); modulo 5 (or 25) the
    single elements congruent to b0 and every other subclass T placed so that T + b0 has many signings bad at a power of 5:
    r + 1 even: in the class of b0, or in pairs; r + 1 odd: a full group of five odd sizes with b0 in the big class or alone"""
    mods = rng.choice([[5, 7], [5, 7], [5, 7], [5, 7, 11], [5, 7, 13], [25, 7], [5, 7, 11, 13]])
    q5 = mods[0]; sz = rng.choice(S7[:6] + S7); perm7 = rng.sample(range(7), 7)
    r7 = []; r5 = []; z = rng.randrange(5); k = 0
    for t, s in enumerate(sz):
        if t < 7:
            r7 += [perm7[t]] * s
        else:
            a = perm7[0]; r7 += [a + 0] * 0   # elements outside the full group need 49; here they go to random classes of 7 (the group is then larger)
            r7 += [rng.randrange(7) for _ in range(s)]
        if s == 1: r5.append(z); continue
        u = rng.random()
        if (s + 1) % 2 == 0:
            if u < 0.6: r5 += [z] * s
            elif u < 0.85:
                cl = [z] + [rng.randrange(5) for _ in range(s // 2)]; r5 += [cl[(j + 1) // 2] for j in range(s)]
            else: r5 += [rng.randrange(5) for _ in range(s)]
        else:
            if s + 1 >= 5 and u < 0.85:
                p = odd_parts5(s + 1); cls = [z] + [x for x in rng.sample(range(5), 5) if x != z]
                if rng.random() < 0.3: p = p[1:] + p[:1]
                full = []
                for c_, k_ in zip(cls, p): full += [c_] * k_
                full.remove(z); rng.shuffle(full); r5 += full
            else: r5 += [rng.randrange(5) for _ in range(s)]
    if rng.random() < 0.2:
        j = rng.randrange(22); r5[j] = rng.randrange(5)
    if q5 == 25:
        u = rng.random(); r5 = [x + 5 * (0 if u < 0.5 else rng.randrange(5)) for x in r5]
    lists = [r5, r7]
    for q in mods[2:]: lists.append(other(q))
    return build22.build(lists, mods)
NAMED = [('N22 C12 form', [[0 + 5 * t for t in range(5) for _ in range(4)] + [1 + 5 * 2] * 2, [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2, [t // 2 for t in range(22)]], [25, 7, 11]),
         ('N22 C13 form', [[1, 2, 3, 4] + [0] * 18, [0] * 4 + [1, 2, 3, 4, 5, 6] + [0] * 12, [0] * 12 + list(range(1, 11))], [5, 7, 11]),
         ('(16,1^6) at 7, (13,6,1,1,1) at 5', [[0] * 13 + [1, 2, 3] + [4] * 6, [0] * 16 + [1, 2, 3, 4, 5, 6]], [5, 7]),
         ('(13,4,1^5) at 7, (18,1,1,1,1) at 5', [[0] * 13 + [1, 2, 3, 4] + [0] * 5, [0] * 13 + [1] * 4 + [2, 3, 4, 5, 6]], [5, 7]),
         ('(11,6,1^5) at 7, (16,3,1,1,1) at 5', [[0] * 11 + [1, 1, 1, 2, 3, 4] + [0] * 5, [0] * 11 + [1] * 6 + [2, 3, 4, 5, 6]], [5, 7]),
         ('(11,6,1^5) at 7, (18,1,1,1,1) at 5', [[0] * 11 + [0, 0, 1, 2, 3, 4] + [0] * 5, [0] * 11 + [1] * 6 + [2, 3, 4, 5, 6]], [5, 7]),
         ('(14,3,1^5) at 7', [[0] * 10 + [1, 2, 3, 4] + [0] * 3 + [0] * 5, [0] * 14 + [1] * 3 + [2, 3, 4, 5, 6]], [5, 7]),
         ('Statement 10 (v): (12,2,2,2,2) and a class of two, the class of twelve in six pairs modulo 7', [[0] * 12 + [5, 5, 10, 10, 15, 15, 20, 20] + [1, 1], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5] + [6] * 10], [25, 7]),
         ('Statement 10 (vi): (13,1,1,1,1) and (1,1,1,1,1), the class of thirteen in six pairs and one modulo 7', [[0] * 13 + [5, 10, 15, 20] + [1, 6, 11, 16, 21], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6] + [6] * 9], [25, 7]),
         ('Statement 10 (v): (10,4,2,2,2) and a class of two, the class of ten (2,2,2,2,2) modulo 125', [[25 * (j // 2) for j in range(10)] + [5] * 4 + [10, 10, 15, 15, 20, 20] + [1, 1], [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2], [125, 7]),
         ('Statement 10 (v): (12,2,2,2,2) and a class of two, the class of twelve (4,2,2,2,2) modulo 125', [[25 * max(0, (j - 2) // 2) for j in range(12)] + [5, 5, 10, 10, 15, 15, 20, 20] + [1, 1], [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2], [125, 7]),
         ('Statement 10 (iv): (4,4,4,4,2) and two classes of two elsewhere', [[0] * 4 + [5] * 4 + [10] * 4 + [15] * 4 + [20] * 2 + [1, 1, 2, 2], [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2], [25, 7])]
NAMED.append(("ADDED AFTER THE REPORTS: the second referee's multiset with 4066 (Statement 10 (v)): the multiset on Z_875 above with one residue modulo 11 for each of its eleven pairs",
              [[25 * (j // 2) for j in range(10)] + [5] * 4 + [10, 10, 15, 15, 20, 20] + [1, 1], [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2, [t // 2 for t in range(22)]], [125, 7, 11]))
if MODE == 'named':
    B, n = build22.build(NAMED[-1][1], NAMED[-1][2]); assert n == 9625 and check(B, n)['Nprime'] == 4066
    for name, lists, mods in NAMED:
        B, n = build22.build(lists, mods); res = check(B, n)
        print(name, 'n =', n, 'B =', B, {k: v for k, v in res.items() if k != 'live'}, 'classes', {q: tuple(sorted(Counter(b % q for b in B).values(), reverse=True)) for q in mods}, flush=True)
elif MODE == 'climb':
    # a search for a large |N'| (or a large |N'| + min(N5, N7): both primes at once) among the multisets that are NOT heavy: start from a
    # multiset of the family seven or five, or from the residues modulo 7 of one and modulo 5 (25) of the other; a move changes the residue
    # of one element modulo one prime power (to a random residue or to that of another element); heavy multisets are not entered; a move is
    # kept if the value does not fall (now and then if it falls a little).  Every multiset visited passes through check().
    t0 = time.time()
    def val(B, n, obj):
        res = check(B, n); fg = full_group5(B, n)
        if fg is not None and all(x % 2 == 0 for x in fg[1]): return -1
        return res['Nprime'] + (min(res.get('N5', 0), res.get('N7', 0)) if obj == 'both' else 0)
    while time.time() - t0 < secs:
        u = rng.random(); obj = rng.choice(['np', 'both', 'both'])
        if u < 0.2: B, n = seven()
        elif u < 0.35: B, n = e22()
        elif u < 0.5: B, n = five()
        elif u < 0.7: B, n = five2()
        else:
            B1, n1 = seven(); B2, n2 = five() if rng.random() < 0.5 else five2()
            q7s = [q for p_, q in cnt22.ppfac(n1) if p_ != 5]; q5 = [q for p_, q in cnt22.ppfac(n2) if p_ == 5][0]
            rng.shuffle(B2); B, n = build22.build([[b % q5 for b in B2]] + [[b % q for b in B1] for q in q7s], [q5] + q7s)
        B = list(B); qs = [q for p_, q in cnt22.ppfac(n)]
        cur = val(B, n, obj)
        if cur < 0: continue
        st['climbs started'] += 1; stall = 0
        while stall < 120 and time.time() - t0 < secs:
            b = rng.randrange(22); q = rng.choice(qs); r = rng.randrange(q) if rng.random() < 0.4 else B[rng.randrange(22)] % q
            x = build22.crt([r if q_ == q else B[b] % q_ for q_ in qs], qs)
            if x == B[b]: continue
            B2 = B[:]; B2[b] = x; v = val(B2, n, obj)
            if v > cur or (v == cur and rng.random() < 0.5) or (0 <= v >= cur - 40 and rng.random() < 0.03):
                stall = 0 if v > cur else stall + 1; B = B2; cur = v
            else: stall += 1
        k_ = 'largest value at the end of a climb (%s)' % ('|N\'|' if obj == 'np' else '|N\'| + min(N5, N7)'); st[k_] = max(st[k_], cur)
else:
    t0 = time.time()
    while time.time() - t0 < secs:
        if MODE == 'five': B, n = five()
        elif MODE == 'seven': B, n = seven()
        elif MODE == 'five2': B, n = five2()
        elif MODE == 'e22': B, n = e22()
        else:
            n = rng.choice([35, 175, 385, 455, 1925, 55, 65, 77, 245, 875, 715, 1001, 5005]); B = gen20.build(n)
        check(B, n)
print('mode %s seed %d: all assertions passed' % (MODE, seed))
for kv in sorted(st.items()): print('  %s: %s' % kv)
print('  the largest |N\'| met among the multisets that are not heavy: %s at %s' % best['not heavy'])
