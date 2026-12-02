# Referee n24b: Lemma N24 (d), (e) on built and random multisets, and my own claims on the four heavy lists with a
# class of twelve or more; every count from the definition (cntb.py); every expectation ASSERTED.
import random, sys
import numpy as np
import cntb, buildb

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 21)
which = sys.argv[2] if len(sys.argv) > 2 else 'all'
R5 = (6,6,4,4,4)

def two_level(first_sizes, splits, p, rng):
    # residues modulo p^2: classes modulo p with the sizes given, each split modulo p^2 by splits[k] (or whole)
    first = []
    rs = rng.sample(range(p), len(first_sizes))
    for r, s in zip(rs, first_sizes):
        first += [r] * s
    out = list(first)
    for k, r in enumerate(rs):
        idx = [j for j in range(len(first)) if first[j] == r]
        sp = splits[k]
        if sp is None:
            c = rng.randrange(p)
            for j in idx:
                out[j] = r + p * c
        else:
            assert sum(sp) == len(idx)
            digs = rng.sample(range(p), len(sp))
            q = 0
            for dg, s in zip(digs, sp):
                for j in idx[q:q + s]:
                    out[j] = r + p * dg
                q += s
    rng.shuffle(out)
    return out

if which in ('all', 'D'):
    for k in range(2):
        B, n = buildb.combine([buildb.classes(R5, 5, rng), buildb.classes(buildb.R7, 7, rng)], [5, 7])
        r = cntb.analyse(B, n); print('Z_35, (6,6,4,4,4) at 5 and (4,4,4,4,4,2,2) at 7: N′', r['Nprime'], 'a', r['a']); assert r['Nprime'] == 30920 and r['a'] == 2048
        B, n = buildb.combine([buildb.classes(R5, 5, rng), buildb.classes(buildb.R11, 11, rng)], [5, 11])
        r = cntb.analyse(B, n); print('Z_55, (6,6,4,4,4) at 5 and (4,2^10) at 11: N′', r['Nprime'], 'a', r['a']); assert r['Nprime'] == 28880 and r['a'] == 8
        B, n = buildb.combine([buildb.classes(buildb.R7, 7, rng), buildb.classes(buildb.R11, 11, rng)], [7, 11])
        r = cntb.analyse(B, n); print('Z_77, (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11: N′', r['Nprime'], 'a', r['a']); assert r['Nprime'] == 2056 == r['a']
    forms = [('(3,1^10) and (1^11) at the second level of 11', (13, 11), [(3,) + (1,) * 10, (1,) * 11], 30926),
             ('(2^11) at the second level of 11 and a class of two', (22, 2), [(2,) * 11, None], 30924),
             ('(1^11), (1^11) and a class of two', (11, 11, 2), [(1,) * 11, (1,) * 11, None], 30924),
             ('(2,1^10), (1^11) and one other', (12, 11, 1), [(2,) + (1,) * 10, (1,) * 11, None], 30920),
             ('(2,2,1^9) and (1^11)', (13, 11), [(2, 2) + (1,) * 9, (1,) * 11], 30920),
             ('(3,3,2^9) at the second level of 11', (24,), [(3, 3) + (2,) * 9], 30920)]
    for name, fs, sp, want in forms:
        for k in range(2):
            r121 = two_level(fs, sp, 11, rng)
            B, n = buildb.combine([buildb.classes(R5, 5, rng), buildb.classes(buildb.R7, 7, rng), r121], [5, 7, 121])
            r = cntb.analyse(B, n)
            print('Z_4235, the record\'s lists at 5 and 7,', name, ': N′', r['Nprime'], 'a', r['a'])
            assert r['Nprime'] == want, (name, r['Nprime'])
    # the kind 13: ((12,1^12); 0) at 13, the twelve single elements in one class modulo 11
    for spread in ('(14,1^10)', '(12,3,1^9)'):
        r13 = [0] * 12 + list(range(1, 13))                 # elements 0..11: the class T; 12..23: single elements
        if spread == '(14,1^10)':
            r11 = [0, 0] + list(range(1, 11)) + [0] * 12
        else:
            r11 = [1, 1, 1] + list(range(2, 11)) + [0] * 12
        for k in range(2):
            perm5 = buildb.classes(R5, 5, rng); perm7 = buildb.classes(buildb.R7, 7, rng)
            B, n = buildb.combine([perm5, perm7, r11, r13], [5, 7, 11, 13])
            r = cntb.analyse(B, n)
            print('Z_5005, the record\'s lists at 5 and 7, ((12,1^12); 0) at 13, modulo 11', spread, ': N′', r['Nprime'], 'a', r['a'])
            assert r['Nprime'] == 30926 and r['a'] == 2054, r['Nprime']
    print('(d): 30920, 28880, 2056, 30926 (two forms), 30924 (two forms) are met: asserted')
if which in ('all', 'M'):
    # (e) on random multisets: heavy list at 5 (level 1), few or structured classes at the other prime
    def rand_classes(p, rng):
        mode = rng.random()
        if p == 11:
            if mode < 0.3:
                return buildb.classes(buildb.R11, 11, rng)
            if mode < 0.5:
                return buildb.classes((3, 3) + (2,) * 9, 11, rng)
            if mode < 0.7:
                k = rng.choice([14, 12, 9])
                sz = {14: (14,) + (1,) * 10, 12: (12, 3) + (1,) * 9, 9: (9, 6) + (1,) * 9}[k]
                return buildb.classes(sz, 11, rng)
            return [rng.randrange(rng.choice([2, 3, 11])) for _ in range(24)]
        if mode < 0.5:
            return buildb.classes(rng.choice([buildb.R7, (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2), (7,7,2,2,2,2,2), (18,1,1,1,1,1,1)]), 7, rng)
        return [rng.randrange(rng.choice([2, 3, 7])) for _ in range(24)]
    n11 = n7 = n0 = 0; m11 = m7 = m0 = 0; ma7 = ma11 = 0
    for trial in range(600):
        lst = rng.choice(buildb.HEAVY) if rng.random() < 0.7 else None
        if lst:
            r5 = buildb.classes(lst, 5, rng)
        else:
            r5 = [rng.randrange(rng.choice([1, 2, 5])) for _ in range(24)]
        kind = trial % 3
        if kind == 0:      # prime to 11
            B, n = buildb.combine([r5, rand_classes(7, rng)], [5, 7])
            r = cntb.analyse(B, n); assert r['Nprime'] <= 30920 and r['a'] <= 2048, (B, n, r['Nprime']); n11 += 1; m11 = max(m11, r['Nprime']); ma11 = max(ma11, r['a'])
        elif kind == 1:    # prime to 7
            B, n = buildb.combine([r5, rand_classes(11, rng)], [5, 11])
            r = cntb.analyse(B, n); assert r['Nprime'] <= 28880 and r['a'] <= 8, (B, n, r['Nprime'], r['a']); n7 += 1; m7 = max(m7, r['Nprime']); ma7 = max(ma7, r['a'])
        else:              # prime to 5
            B, n = buildb.combine([rand_classes(7, rng), rand_classes(11, rng)], [7, 11])
            r = cntb.analyse(B, n); assert r['Nprime'] <= 2056 and r['Nprime'] == r['a'], (B, n, r['Nprime']); n0 += 1; m0 = max(m0, r['Nprime'])
    print('(e) on random multisets: Z_35:', n11, 'multisets, asserted N′ <= 30920 and a <= 2048, largest met', m11, ma11, '; Z_55:', n7, 'multisets, asserted N′ <= 28880 and a <= 8, largest met', m7, ma7,
          '; Z_77:', n0, 'multisets, asserted N′ = a <= 2056, largest met', m0, ': no assertion failed')
if which in ('all', 'C'):
    # my own claims for the four heavy lists with a class of twelve or more (see the report):
    # (i) if B is one full group at 7 with a class of two and classes of at most six, every T''-signing lies in A(B);
    # (ii) N′ <= 28552, 27096 for the two lists with a class of twelve; <= 27768, 27200 for (14,4,2,2,2), (16,2,2,2,2);
    # (iii) the signings bad at a divisor with 25 number at most 1536 and 2048 for the last two.
    MINE = {(12,4,4,2,2): 28552, (12,6,2,2,2): 27096, (14,4,2,2,2): 27768, (16,2,2,2,2): 27200}
    TS = {(12,4,4,2,2): 1152, (12,6,2,2,2): 1280, (14,4,2,2,2): 1536, (16,2,2,2,2): 2048}
    L7 = [buildb.R7, (6,4,4,4,2,2,2), (6,6,4,2,2,2,2)]
    cnt = 0; with_t2 = 0; best = {}
    for trial in range(1200):
        lst = rng.choice(list(MINE))
        first = []
        for k, s in enumerate(lst):
            first += [k] * s
        r25 = buildb.second_digits(first, {0: buildb.SPLIT[lst[0]]}, rng)
        l7 = rng.choice(L7)
        mode = rng.random()
        if mode < 0.5:
            # D with Q spread as evenly as the list of 7 allows: fill the classes of 7 in turn
            cap = list(l7); rng.shuffle(cap)
            slots = []
            lvl = 0
            while len(slots) < 24:
                for c in range(7):
                    if cap[c] > lvl:
                        slots.append(c)
                lvl += 1
            order = [j for j in range(24) if first[j] in (0, 4)] + [j for j in range(24) if first[j] not in (0, 4)]
            if rng.random() < 0.5:
                # pairs: take the slots two by two
                slots = sorted(slots[:2 * (len(slots) // 2)], key=lambda c: 0)   # keep the order
            r7 = [0] * 24
            for j, c in zip(order, slots):
                r7[j] = c
        else:
            r7 = buildb.classes(l7, 7, rng)
        r11 = buildb.classes(buildb.R11, 11, rng) if rng.random() < 0.6 else [rng.randrange(rng.choice([1, 2, 3])) for _ in range(24)]
        B, n = buildb.combine([r25, r7, r11], [25, 7, 11])
        r = buildb.parts(B, n, 1)
        cnt += 1
        if r['t2'] > 0:
            with_t2 += 1
        assert r['t2_not_a'] == 0, (lst, l7, B, r)
        assert r['Nprime'] <= MINE[lst], (lst, B, r)
        assert r['hi_all'] <= TS[lst], (lst, B, r)
        best[lst] = max(best.get(lst, 0), r['Nprime'])
    print('my claims on the four lists:', cnt, 'multisets on Z_1925 with (4,4,4,4,4,2,2), (6,4,4,4,2,2,2) or (6,6,4,2,2,2,2) at 7;', with_t2,
          'of them with a signing bad at 5e″ and not at 5; asserted: every such signing lies in A(B); N′ at most 28552, 27096, 27768, 27200; higher powers of 5 at most 1152, 1280, 1536, 2048: no assertion failed; largest N′ met by list:',
          {buildb.fmt(k): v for k, v in best.items()})
