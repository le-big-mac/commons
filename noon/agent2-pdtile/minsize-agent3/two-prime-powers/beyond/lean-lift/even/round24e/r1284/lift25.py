"""R1284: the best multiset known of the row (12,8,4) (the coordinator's, twenty-four/recount-ends-1.out: twelve pairs
on Z_8505) counted again with its pieces, and lifted to a modulus with 25, with 49, with 11: the residues modulo 8505
stay, so every signing that was bad stays bad, and the second level only adds.
The class of twelve modulo 5 is Y u Z (four pairs of Y, two pairs of Z); a lift gives each of its twelve elements a
second digit of 5 so that the five subclasses have 4, 2, 2, 2, 2 elements; the four classes of X modulo 5 stay one
subclass each.
usage: lift25.py base | pairs25 | singles25 SEED COUNT | seven49 | eleven CHOICE"""
import sys, itertools, random, time
import pieces1284 as P

BASE = [731, 1216, 1242, 2430, 2919, 3408, 3646, 4377, 4636, 5356, 5591, 7830]; N0 = 8505
XP = [1242, 2430, 7830, 2919, 4377, 3408]; YP = [1216, 3646, 5356, 4636]; ZP = [731, 5591]
assert sorted(XP + YP + ZP) == BASE
assert all(x % 3 == 0 for x in XP) and all(y % 3 == 1 for y in YP) and all(z % 3 == 2 for z in ZP)
assert all(g % 5 == 1 for g in YP + ZP) and sorted(x % 5 for x in XP) == [0, 0, 2, 2, 3, 4]


def lift5(b, t):
    """the element of Z_42525 that is b modulo 8505 and has the second digit t of 5"""
    for k in range(5):
        c = b + N0 * k
        if (c % 25) // 5 == t: return c
    raise ValueError


def lift_q(b, n, q, r):
    """the element of Z_(n q) that is b modulo n and r modulo q"""
    for k in range(q):
        c = b + n * k
        if c % q == r: return c
    raise ValueError


def show(tag, items, n, t0):
    res = P.pieces(items, n)
    assert res['split'] == (12, 8, 4)
    extra = ''
    for q in (5, 25, 7, 49, 11):
        if n % q == 0: extra += '; modulo %d: %s' % (q, P.classes(items, q))
    spec = '%d:%s' % (n, ','.join('%d*%d' % it for it in items))
    print('%s: %s%s; first bad at: %s; spec %s  [%d s]' % (tag, P.line(res), extra, ', '.join('%d: %d' % kv for kv in sorted(res['first'].items())), spec, time.time() - t0), flush=True)
    return res


if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'base':
        res = show('the multiset known, twelve pairs at %s' % BASE, [(b, 2) for b in BASE], N0, t0)
        assert res['total'] == 3186660
    elif mode == 'pairs25':
        G = YP + ZP; best = 0
        for a, b in itertools.combinations(range(6), 2):
            dig = {}
            others = [i for i in range(6) if i not in (a, b)]
            dig[G[a]] = 0; dig[G[b]] = 0
            for t, i in enumerate(others): dig[G[i]] = t + 1
            items = [(lift5(x, 0), 2) for x in XP] + [(lift5(g, dig[g]), 2) for g in G]
            who = lambda g: ('Y' if g in YP else 'Z') + str(g)
            res = show('class of four modulo 25 = the pairs %s, %s' % (who(G[a]), who(G[b])), items, N0 * 5, t0)
            assert res['total'] >= 3186660
            best = max(best, res['total'])
        print('largest total of the 15 lifts with pairs kept: %d' % best)
    elif mode == 'singles25':
        rng = random.Random(int(sys.argv[2])); best = 0
        G = [g for g in YP + ZP for _ in (0, 1)]
        for trial in range(int(sys.argv[3])):
            while True:
                order = list(range(12)); rng.shuffle(order)
                dig = [0] * 12
                for pos, i in enumerate(order): dig[i] = 0 if pos < 4 else (pos - 4) // 2 + 1
                # at most four pairs split, so that the rows stay few
                nsplit = sum(dig[2 * k] != dig[2 * k + 1] for k in range(6))
                if 1 <= nsplit <= 4: break
            items = [(lift5(x, 0), 2) for x in XP]
            for k in range(6):
                if dig[2 * k] == dig[2 * k + 1]: items.append((lift5(G[2 * k], dig[2 * k]), 2))
                else: items += [(lift5(G[2 * k], dig[2 * k]), 1), (lift5(G[2 * k + 1], dig[2 * k + 1]), 1)]
            res = show('second digits of Y1216, Y3646, Y5356, Y4636, Z731, Z5591 (two elements each): %s (%d pairs split)' % (dig, nsplit), items, N0 * 5, t0)
            assert res['total'] >= 3186660
            best = max(best, res['total'])
        print('largest total of these lifts with single elements: %d' % best)
    elif mode == 'seven49':
        rng = random.Random(7)
        for trial in range(3):
            items = []
            splitters = set(rng.sample(range(12), 4)) if trial == 2 else set()
            for i, b in enumerate(BASE):
                r1 = b % 7 + 7 * rng.randrange(7); r2 = b % 7 + 7 * rng.randrange(7)
                if i in splitters and r1 != r2: items += [(lift_q(b, N0, 49, r1), 1), (lift_q(b, N0, 49, r2), 1)]
                else: items.append((lift_q(b, N0, 49, r1), 2))
            res = show('second digits of 7 drawn at random (%s)' % ('pairs kept' if all(mu == 2 for b, mu in items) else 'some pairs split'), items, N0 * 7, t0)
            assert res['total'] >= 3186660
    elif mode == 'eleven':
        # the best lift with 25 (class of four = the two pairs named by CHOICE), then the twelve pairs in eleven classes modulo 11
        a, b = [int(x) for x in sys.argv[2].split(',')]
        G = YP + ZP; dig = {}
        others = [i for i in range(6) if i not in (a, b)]
        dig[G[a]] = 0; dig[G[b]] = 0
        for t, i in enumerate(others): dig[G[i]] = t + 1
        prs = [lift5(x, 0) for x in XP] + [lift5(g, dig[g]) for g in G]
        for same in ((0, 1), (6, 7), (10, 11), (0, 6)):
            r = {}; nxt = 1
            for i in range(12):
                if i == same[1]: r[i] = r[same[0]]
                else: r[i] = nxt - 1; nxt += 1
            assert sorted(r.values()) == sorted(list(range(11)) + [r[same[0]]])
            items = [(lift_q(p, N0 * 5, 11, r[i]), 2) for i, p in enumerate(prs)]
            res = show('with 11: the pairs %d and %d (of the list X six, Y four, Z two) in one class modulo 11' % same, items, N0 * 55, t0)
            assert res['total'] >= 3186660
