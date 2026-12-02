# Referee: Statement C on built and random multisets of twenty-four elements of the three rows
# (all 16777216 signings each; refrows.check asserts (C1) as sets, (C2), (C3) with its three terms,
# (C4), Lemma T (T<), N24's 30928 and the pair lemma's number).
import sys, time, random, io, contextlib
import refrows as rr
import refcount as rc

T16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
T14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]


def crt3(r3, r, q, n):
    """the element of Z_n that is r3 modulo n/q (the 3-part) and r modulo q"""
    t = n // q
    return next(x for x in range(r3 % t, n, t) if x % q == r % q)


def built():
    out = []
    # (a) (14,8,2), pattern S_Y: Y u Z = two of each residue modulo 5, X and Z in one class modulo 5
    out.append(([0] * 14 + [1, 1, 7, 7, 13, 13, 4, 4] + [5, 5], 15, '(14,8,2) on Z_15: X fourteen equal, Y u Z two of each residue mod 5 (pattern S_Y)'))
    # (b) (12,10,2), pattern S_Y: Y u Z one full group (4,2,2,2,2) at 5
    out.append(([0] * 12 + [10, 10, 1, 1, 7, 7, 13, 13, 4, 4] + [5, 5], 15, '(12,10,2) on Z_15: X twelve equal, Y u Z a full group (4,2,2,2,2) at 5 (pattern S_Y)'))
    # (c) pattern S_Z for (14,8,2) and (12,10,2): both unions with Z full groups at 5
    out.append(([6, 6, 6, 6, 12, 12, 12, 12, 3, 3, 3, 3, 9, 9] + [1, 1, 7, 7, 13, 13, 4, 4] + [5, 5], 15, '(14,8,2) on Z_15: X u Z (4,4,4,2,2) and Y u Z (2,2,2,2,2) at 5 (pattern S_Z)'))
    out.append(([6, 6, 6, 6, 12, 12, 12, 12, 3, 3, 9, 9] + [1, 1, 1, 1, 7, 7, 13, 13, 4, 4] + [5, 5], 15, '(12,10,2) on Z_15: X u Z (4,4,2,2,2) and Y u Z (4,2,2,2,2) at 5 (pattern S_Z)'))
    # (d) (16,6,2): X u Z a full group (4,4,4,4,2) at 5 with Z the class of two, Y in the class of Z
    out.append(([6] * 4 + [12] * 4 + [3] * 4 + [9] * 4 + [10] * 6 + [5, 5], 15, '(16,6,2) on Z_15: X u Z (4,4,4,4,2) at 5, Z its class of two, Y in the class of Z'))
    # (d2) Z inside a class of four
    out.append(([6] * 4 + [12] * 4 + [3] * 4 + [9, 9] + [0, 0] + [10] * 6 + [5, 5], 15, '(16,6,2) on Z_15: X u Z (4,4,4,4,2) at 5, Z inside a class of four, Y in the class of Z'))
    out.append(([6] * 4 + [12] * 4 + [3] * 4 + [9, 9] + [0, 0] + [1] * 6 + [8, 8], 15, '(16,6,2) on Z_15: the same X, Z and Y in the class of four of 3 mod 5'))
    # (e) the named classes with Y splitting first (X at level 3, Y at level 2) and later
    for y0, z0 in ((1, 2), (1, 5), (4, 2)):
        X = [(9 * c) % 8505 for c in T14]
        Y = [(y0 + t) % 8505 for t in (0, 0, 0, 0, 105, 105, 210, 210)]
        out.append((X + Y + [z0, z0], 8505, '(14,8,2) on Z_8505: X = 9*T14 (level 3), Y (4,2,2) at level 2 from %d, Z at %d' % (y0, z0)))
        X = [(9 * c) % 8505 for c in T16]
        Y = [(y0 + t) % 8505 for t in (0, 0, 105, 105, 210, 210)]
        out.append((X + Y + [z0, z0], 8505, '(16,6,2) on Z_8505: X = 9*T16 (level 3), Y (2,2,2) at level 2 from %d, Z at %d' % (y0, z0)))
    return out


def rand_ms(rng):
    n = rng.choice([45, 135, 315, 945, 225, 675, 1575, 2835, 105, 63, 189, 81])
    x, y = rng.choice([(16, 6), (14, 8), (12, 10)])
    perm = rng.sample(range(3), 3)
    q = n // 3
    B = []
    # a common palette of residues modulo the part prime to 3, so that unions have structure
    a3 = rc.factorize(n).get(3, 0)
    e = n // 3 ** a3
    pal_e = [rng.randrange(e) for _ in range(rng.choice([1, 2, 3, 5, 7]))] if e > 1 else [0]
    for size, r in zip((x, y, 2), perm):
        # digits of 3 above the first: a small palette
        pal3 = [3 * rng.randrange(3 ** (a3 - 1)) for _ in range(rng.choice([1, 1, 2, 3]))]
        left = size
        while left:
            t = 2 if left >= 2 and rng.random() < 0.85 else 1
            r3 = (r + rng.choice(pal3)) % 3 ** a3
            re = rng.choice(pal_e)
            v = next(v for v in range(r3, n, 3 ** a3) if v % e == re) if e > 1 else r3
            B += [v] * t
            left -= t
    return B, n


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'built':
        for B, n, label in built():
            rr.check(B, n, label)
        print('refrows2.py built: no assertion failed')
    else:
        seed, secs = int(sys.argv[2]), float(sys.argv[3])
        rng = random.Random(seed)
        t0 = time.time()
        nb = {}
        best = {}
        while time.time() - t0 < secs:
            B, n = rand_ms(rng)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rr.check(B, n, 'random')
            txt = buf.getvalue()
            j0, s, parts = rc.split3(B, n)
            nb[s] = nb.get(s, 0) + 1
            # keep the multiset with the largest |S'| of each row
            import re
            m = re.search(r"\|S'\| = (\d+) <= (\d+) \(C3\), by pattern: (\d+) <= \d+, (\d+) <= \d+, (\d+) <=", txt)
            sv = int(m.group(1))
            pat = tuple(int(m.group(i)) > 0 for i in (3, 4, 5))
            st = best.setdefault(s, dict(S=-1, txt=None, pats=[0, 0, 0]))
            for i in range(3):
                st['pats'][i] += pat[i]
            if sv > st['S']:
                st['S'] = sv
                st['txt'] = 'Z_%d %s\n%s' % (n, sorted(B), txt)
        print('refrows2.py random: seed %d: %s multisets by row in %d seconds; (C1) as sets, (C2), (C3) with its three terms, (C4), (T<), 30928 and the pair lemma asserted on each; no assertion failed'
              % (seed, sorted(nb.items()), time.time() - t0))
        for s, st in sorted(best.items()):
            print('row %s: multisets with pattern S_X, S_Y, S_Z not empty: %s; the largest |S\'| met %d at %s' % (s, st['pats'], st['S'], st['txt']))
