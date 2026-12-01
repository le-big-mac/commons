# Referee's random test of the bounds of Theorem 1 (D), (E) and of Theorem 2's "only if" inside the setting M:
# multisets with the single structure at 3, 5, 7 (level 1) and RANDOM structures at 11, 13, 17, 19 (random class sizes,
# the sets S_3, S_5, S_7 put into the large classes more often than chance; for 11 and 13 sometimes a structure at
# level 2 with elements outside the full group; sometimes two full groups of 11 or a full group without a single
# element; sometimes S_3, S_5, S_7 not pairwise disjoint).  Each multiset is counted exactly.
# ASSERTED: count <= 947100; pairwise disjoint or not is read: not pairwise disjoint => count <= 943702;
# count == 947100 exactly when the reader of rf_search.py finds (i) to (x); otherwise <= 947098.
import sys, random, time
from rf_exact import Counter
from rf_tests import general, level1, M
from rf_search import conditions

C = Counter(M)


def rand_sizes(rnd, total, parts):
    """random sizes of exactly `parts` classes with the given total, a few large ones."""
    sizes = [1] * parts
    left = total - parts
    nbig = rnd.choice([1, 1, 1, 2, 2, 3])
    big = rnd.sample(range(parts), min(nbig, parts))
    while left > 0:
        if rnd.random() < 0.85:
            i = rnd.choice(big)
        else:
            i = rnd.randrange(parts)
        sizes[i] += 1
        left -= 1
    return sorted(sizes, reverse=True)


def fill(rnd, elements, sizes, prefer):
    """classes of the given sizes; the sets in `prefer` are put whole into the first classes that have room, often."""
    elements = list(elements)
    cls = [[] for _ in sizes]
    room = list(sizes)
    used = set()
    order = list(range(len(prefer)))
    rnd.shuffle(order)
    for k in order:
        S = [x for x in prefer[k] if x in elements and x not in used]
        if len(S) != len(prefer[k]) or rnd.random() < 0.25:
            continue
        cand = [i for i in range(len(sizes)) if room[i] >= len(S)]
        if not cand:
            continue
        i = cand[0] if rnd.random() < 0.8 else rnd.choice(cand)
        cls[i] += S
        room[i] -= len(S)
        used |= set(S)
    rest = [x for x in elements if x not in used]
    rnd.shuffle(rest)
    for i in range(len(sizes)):
        while room[i] > 0:
            cls[i].append(rest.pop())
            room[i] -= 1
    assert not rest
    return cls


def residues(rnd, q, cls):
    rs = list(range(q))
    rnd.shuffle(rs)
    out = [None] * M
    for r, c in zip(rs, cls):
        for i in c:
            out[i] = r
    return out


def run(seed, budget):
    rnd = random.Random(seed)
    t0 = time.time()
    n_done = 0
    kinds = {}
    hist = {}
    best_loose = 0
    best_other = (0, None)
    sub = {}
    while time.time() - t0 < budget:
        # the single structure at 3, 5, 7
        if rnd.random() < 0.25:
            pool = list(range(M)); rnd.shuffle(pool)
            S3 = pool[:2]
            S5 = rnd.sample(pool[1:8], 4)
            S7 = rnd.sample(pool[2:12], 6)
        else:
            S3 = [0, 1]; S5 = [2, 3, 4, 5]; S7 = [6, 7, 8, 9, 10, 11]
        res = {3: level1(rnd, 3, [i for i in range(M) if i not in S3]),
               5: level1(rnd, 5, [i for i in range(M) if i not in S5]),
               7: level1(rnd, 7, [i for i in range(M) if i not in S7])}
        disjoint = not (set(S3) & set(S5) or set(S3) & set(S7) or set(S5) & set(S7))
        prefer = [S3, S5, S7]
        tag = []
        for q in (11, 13, 17, 19):
            u = rnd.random()
            if u < 0.08:
                continue    # q not in the modulus
            if q == 11 and u < 0.2:
                # not standard: two full groups, or (3,2^10), or (2^11) + 1
                w = rnd.choice(['two', 'two-s3', 'nosingle', 'nosingle-s3'])
                els = list(range(M)); rnd.shuffle(els)
                if w.startswith('two'):
                    if w == 'two-s3':
                        els = S3 + [x for x in els if x not in S3]
                    g1 = els[:12]; g2 = els[12:]
                    first = {x: 0 for x in g1}; first.update({x: 1 for x in g2})
                    sec = {}
                    sec[g1[0]] = 0; sec[g1[1]] = 0
                    for k, x in enumerate(g1[2:]):
                        sec[x] = k + 1
                    for k, x in enumerate(g2):
                        sec[x] = k
                    res[121] = [first[i] + 11 * sec[i] for i in range(M)]
                else:
                    if w == 'nosingle-s3':
                        els = S3 + [x for x in els if x not in S3]
                    r = [None] * M
                    for k, x in enumerate(els):
                        r[x] = 0 if k < 3 else 1 + (k - 3) // 2
                    res[11] = r
                tag.append('11 ' + w)
                continue
            if q in (11, 13) and u < 0.4:
                # level 2: a full group inside one class modulo q, the other elements outside
                g = rnd.randrange(q, M - 1)
                els = list(range(M)); rnd.shuffle(els)
                if rnd.random() < 0.7:
                    front = [x for S in prefer for x in S]
                    front = list(dict.fromkeys(front))
                    els = front + [x for x in els if x not in front]
                G = els[:g]; U = els[g:]
                sizes = rand_sizes(rnd, g, q)
                cls = fill(rnd, G, sizes, prefer)
                nu = rnd.choice([1, 1, 2, 3])
                first = {x: 0 for x in G}
                for k, x in enumerate(U):
                    first[x] = 1 + (k % nu)
                sec = {}
                rs = list(range(q)); rnd.shuffle(rs)
                for r, c in zip(rs, cls):
                    for x in c:
                        sec[x] = r
                for x in U:
                    sec[x] = rnd.randrange(2)
                res[q * q] = [first[i] + q * sec[i] for i in range(M)]
                tag.append('%d level 2' % q)
                continue
            sizes = rand_sizes(rnd, M, q)
            cls = fill(rnd, range(M), sizes, prefer)
            res[q] = residues(rnd, q, cls)
        if rnd.random() < 0.15:
            res[23] = rnd.sample(range(23), 23)
        B, n = general(res)
        got = C.count(B, n)
        cond = conditions(B, n)
        assert cond != 'outside M', (B, n)
        assert got <= 947100, ('REFUTATION', B, n, got)
        if not disjoint:
            assert cond == 'not (iv)'
            assert got <= 943702, ('not pairwise disjoint, above 943702', got, B, n)
            best_loose = max(best_loose, got)
        if cond == 'all':
            assert got == 947100, (got, B, n)
        else:
            assert got <= 947098, ('947100 without (i) to (x)', cond, B, n)
            if disjoint and got > best_other[0]:
                best_other = (got, cond)
            if disjoint:
                # Proposition 3: the bound by modulus
                Pi = [q for q in (11, 13, 17, 19) if n % q == 0]
                p3 = (942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi)
                      - 4 * (11 in Pi and 13 in Pi) + 2 * ((11 not in Pi) and n % 23 == 0))
                assert got <= p3, ('Proposition 3 broken', got, p3, B, n)
                if len(Pi) < 4:
                    sub['modulus without one of 11, 13, 17, 19: number counted'] = sub.get('modulus without one of 11, 13, 17, 19: number counted', 0) + 1
                    if got == p3:
                        sub['of them equal to the bound of Proposition 3'] = sub.get('of them equal to the bound of Proposition 3', 0) + 1
                # the sub-cases of Theorem 1 (E): (1) 943336, (2) 947018, (3) 947056; then 947094 without (vii)
                if any(t.startswith('11 two') or t.startswith('11 nosingle') for t in tag):
                    assert got <= 943336, ('sub-case (1) above 943336', got, B, n)
                    sub['(1) level of 11 not standard'] = max(sub.get('(1) level of 11 not standard', 0), got)
                if cond == 'not (v)':
                    assert got <= 947018, ('sub-case (2) above 947018', got, B, n)
                    sub['(1)/(2) not (v)'] = max(sub.get('(1)/(2) not (v)', 0), got)
                elif cond == 'not (vi)':
                    assert got <= 947056, ('sub-case (3) above 947056', got, B, n)
                    sub['(3) (v) and not (vi)'] = max(sub.get('(3) (v) and not (vi)', 0), got)
                elif cond == 'not (vii)':
                    assert got <= 947094, ('without (vii) above 947094', got, B, n)
                    sub['(v), (vi), not (vii)'] = max(sub.get('(v), (vi), not (vii)', 0), got)
        hist[got] = hist.get(got, 0) + 1
        kinds[cond] = kinds.get(cond, 0) + 1
        for t in tag:
            kinds[t] = kinds.get(t, 0) + 1
        n_done += 1
    print('random structures in the setting M, seed %d: %d multisets counted, no failure; ASSERTED: at most 947100; at most 943702 when not pairwise disjoint; 947100 exactly when (i) to (x) are read' % (seed, n_done))
    print('   by what the reader finds, and by special structure:', sorted(kinds.items()))
    print('   pairwise disjoint, the sub-case bounds 943336, 947018, 947056, 947094 ASSERTED; largest counts met by sub-case:', sorted(sub.items()))
    print('   largest count not pairwise disjoint: %d; largest count pairwise disjoint without (i) to (x): %s; the largest counts: %s; seconds %.0f'
          % (best_loose, best_other, sorted(hist.items(), reverse=True)[:5], time.time() - t0))


if __name__ == '__main__':
    run(int(sys.argv[1]), float(sys.argv[2]))
