"""Reader's copy EVEN, 29 November 2026.  A recount, from the definition, of the multisets that section 30 names.

Definition used (section 16 of the note): a signing eps of a multiset B on Z_n is bad on Z_n if the signed mask
Q(X) = sum_b eps_b X^b is divisible by the cyclotomic polynomial Phi_d for some divisor d of n (d = 1 included),
that is, if Q vanishes at some n-th root of unity.

Exact part: Phi_d is made here by Moebius-free recursion Phi_d = (X^d - 1) / prod_{e | d, e < d} Phi_e with integer
long division; X^r mod Phi_d as integer vectors (Python integers, no floating point, no numpy in the test);
a signing is bad at d iff sum_b eps_b (X^(b mod d) mod Phi_d) is the zero vector.  Signings are run through in
Gray-code order, so that each step changes one sign (vector update), all with Python integers.

Float cross-check (not exact, a second road only): Q evaluated at every n-th root of unity exp(2 pi i k / n),
k = 0..n-1, in complex double precision; reports the count with |Q| < 1e-7 somewhere and the smallest |Q| above.
No code of agent3's eng.py or even_lift.py is used or imported.
"""
import sys, cmath, math


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def polydivexact(num, den):
    """num / den for integer polynomials (lists, lowest degree first), den monic; asserts remainder 0."""
    num = num[:]
    dn = len(den) - 1
    out = [0] * (len(num) - dn)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + dn]
        out[i] = c
        if c:
            for j, q in enumerate(den):
                num[i + j] -= c * q
    assert all(x == 0 for x in num), 'division not exact'
    return out


_phi = {}


def Phi(d):
    if d not in _phi:
        p = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                p = polydivexact(p, Phi(e))
        assert p[-1] == 1
        _phi[d] = p
    return _phi[d]


def euler_phi(d):
    return sum(1 for k in range(1, d + 1) if math.gcd(k, d) == 1)


def residues_mod_Phi(d, wanted):
    """dictionary r -> integer vector of X^r mod Phi_d, for r in wanted (r < d)."""
    ph = Phi(d)
    k = len(ph) - 1
    assert k == euler_phi(d)
    cur = [1] + [0] * (k - 1)
    out = {}
    top_r = max(wanted)
    for r in range(top_r + 1):
        if r in wanted:
            out[r] = tuple(cur)
        t = cur[-1]
        cur = [0] + cur[:-1]
        if t:
            for i in range(k):
                cur[i] -= t * ph[i]
    return out


def bad_exact(B, n):
    """set of indices of bad signings (index bit i set <=> eps_i = -1), and the per-divisor counts."""
    m = len(B)
    bad = bytearray(1 << m)
    per_div = {}
    for d in divisors(n):
        res = [b % d for b in B]
        vec = residues_mod_Phi(d, set(res))
        V = [vec[r] for r in res]
        k = len(V[0])
        # start: all signs +1
        cur = [sum(V[i][j] for i in range(m)) for j in range(k)]
        nz = sum(1 for x in cur if x)
        signs = [1] * m
        cnt = 0
        g_prev = 0
        if nz == 0:
            bad[0] = 1; cnt += 1
        for t in range(1, 1 << m):
            g = t ^ (t >> 1)
            i = (g ^ g_prev).bit_length() - 1
            g_prev = g
            s = signs[i]
            signs[i] = -s
            Vi = V[i]
            for j in range(k):
                x = Vi[j]
                if x:
                    old = cur[j]
                    new = old - 2 * s * x
                    cur[j] = new
                    if old == 0:
                        nz += 1
                    elif new == 0:
                        nz -= 1
            if nz == 0:
                bad[g] = 1; cnt += 1
        per_div[d] = cnt
    return bad, per_div


def bad_float(B, n, tol=1e-7):
    m = len(B)
    roots = [cmath.exp(2j * cmath.pi * k / n) for k in range(n)]
    cnt = 0
    smallest_above = float('inf')
    largest_below = 0.0
    # values of each element at each root: w[k][i]
    for k in range(n):
        pass
    W = [[roots[(k * b) % n] for b in B] for k in range(n)]
    isbad = bytearray(1 << m)
    for k in range(n):
        w = W[k]
        cur = sum(w)
        signs = [1] * m
        g_prev = 0
        a = abs(cur)
        if a < tol:
            isbad[0] = 1; largest_below = max(largest_below, a)
        else:
            smallest_above = min(smallest_above, a)
        for t in range(1, 1 << m):
            g = t ^ (t >> 1)
            i = (g ^ g_prev).bit_length() - 1
            g_prev = g
            s = signs[i]
            signs[i] = -s
            cur -= 2 * s * w[i]
            a = abs(cur)
            if a < tol:
                isbad[g] = 1
                if a > largest_below: largest_below = a
            elif a < smallest_above:
                smallest_above = a
    return isbad, smallest_above, largest_below


def report(name, B, n, want, do_float=True):
    m = len(B)
    assert all(0 <= b < n for b in B)
    bad, per = bad_exact(B, n)
    c = sum(bad)
    odd_part = n
    while odd_part % 2 == 0:
        odd_part //= 2
    c_odd_divs = None
    line = '%s: %s on Z_%d (%d elements): EXACT bad signings %d of %d' % (name, sorted(B), n, m, c, 1 << m)
    if want is not None:
        line += '; section 30 / section 17 has %d: %s' % (want, 'EQUAL' if c == want else 'DIFFERENT')
    print(line, flush=True)
    print('    divisors of %d run through: %d (1 and %d included); by divisor, signings bad at d (d: count), zero counts left out: %s'
          % (n, len(per), n, ', '.join('%d: %d' % (d, k) for d, k in per.items() if k)), flush=True)
    if do_float:
        fb, above, below = bad_float(B, n)
        cf = sum(fb)
        print('    float cross-check at all %d roots: %d signings with |Q| < 1e-7 somewhere (%s the exact set); largest |Q| counted as zero %.3e, smallest |Q| counted as nonzero %.6f'
              % (n, cf, 'the same set as' if fb == bad else 'NOT the same set as', below, above), flush=True)
    return bad, c


if __name__ == '__main__':
    print('== the three multisets on odd moduli ("the multisets that show the lower ends") ==')
    odd = {
        'nine': ([0, 0, 0, 1, 2, 3, 39, 75, 90], 105, 96),
        'ten': ([2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45, 292),
        'eleven': ([0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155, 344),
    }
    even = {
        'nine': ([0, 0, 0, 90, 106, 107, 108, 144, 180], 210, 192),
        'ten': ([2, 18, 20, 22, 39, 54, 60, 66, 76, 78], 90, 584),
        'eleven': ([0, 390, 774, 930, 1156, 1157, 1158, 1470, 1680, 1890, 2100], 2310, 688),
    }
    codd = {}
    for name in ('nine', 'ten', 'eleven'):
        B, n, want = odd[name]
        _, codd[name] = report(name, B, n, want)
    print()
    print('== the three multisets of section 30 on even moduli ==')
    for name in ('nine', 'ten', 'eleven'):
        B, n, want = even[name]
        L = n // 2
        Bo, Lo, _ = odd[name]
        assert L == Lo
        _, c = report(name, B, n, want)
        red = sorted(b % L for b in B)
        print('    reduction modulo the odd part %d: %s: %s the multiset on Z_%d above' % (L, red, 'EQUAL to' if red == sorted(Bo) else 'DIFFERENT from', L))
        # literally: each element is b or b + L for an element b of the odd multiset (matched as multisets)
        rest = sorted(Bo); kept = []; moved = []; ok = True
        for x in sorted(B):
            if x in rest:
                rest.remove(x); kept.append(x)
            elif x - L in rest:
                rest.remove(x - L); moved.append((x - L, x))
            else:
                ok = False
        print('    element by element: kept %s; moved by %d (half of %d): %s; every element accounted for: %s'
              % (kept, L, n, ', '.join('%d -> %d' % p for p in moved), ok and not rest))
        m = len(B)
        from fractions import Fraction as Fr
        print('    %d = twice %d: %s; share of good signings %s; 1 - 2*(%s) = %s'
              % (c, codd[name], c == 2 * codd[name], Fr((1 << m) - c, 1 << m), Fr(codd[name], 1 << m), 1 - 2 * Fr(codd[name], 1 << m)))
    print()
    print('== the six multisets that section 17 names for its least shares (even_lift.py recounts five; {0,0,0,1} on Z_2 is the one it leaves out) ==')
    from fractions import Fraction as Fr
    six = [('three', [0, 1, 2], 12, Fr(1, 2)), ('four', [0, 0, 0, 1], 2, Fr(1, 4)), ('five', [0, 1, 2, 3, 9], 30, Fr(1, 2)),
           ('six', [0, 0, 1, 2, 2, 4], 6, Fr(5, 16)), ('seven', [0, 3, 9, 12, 32, 141, 202], 210, Fr(9, 16)), ('eight', [0, 0, 0, 0, 1, 2, 2, 4], 6, Fr(25, 64))]
    for name, B, n, least in six:
        m = len(B)
        want = int((1 - least) * (1 << m))
        _, c = report(name, B, n, want, do_float=True)
        print('    share of good signings %s; section 17 table has %s' % (Fr((1 << m) - c, 1 << m), least))
