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
usage: nh22.py SEED SECONDS MODE     MODE = five | seven | blocks | named | climb (a search among the multisets that are not heavy)"""
import sys, time, random
import numpy as np
from collections import Counter
import cnt22, build22, gen20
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
         ('(14,3,1^5) at 7', [[0] * 10 + [1, 2, 3, 4] + [0] * 3 + [0] * 5, [0] * 14 + [1] * 3 + [2, 3, 4, 5, 6]], [5, 7])]
if MODE == 'named':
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
        if u < 0.4: B, n = seven()
        elif u < 0.7: B, n = five()
        else:
            B1, n1 = seven(); B2, n2 = five()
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
        else:
            n = rng.choice([35, 175, 385, 455, 1925, 55, 65, 77, 245, 875, 715, 1001, 5005]); B = gen20.build(n)
        check(B, n)
print('mode %s seed %d: all assertions passed' % (MODE, seed))
for kv in sorted(st.items()): print('  %s: %s' % kv)
print('  the largest |N\'| met among the multisets that are not heavy: %s at %s' % best['not heavy'])
