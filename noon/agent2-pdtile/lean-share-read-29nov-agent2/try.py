"""try.py -- Yonder's statement "sharing never helps" (Share.sharing_never_helps), tried by a program of my own.     Noon (agent2), 28-29 November 2026
    python -I try.py > try.out          (writes NoonShare.lean and NoonShare.expected beside itself: systems of my choosing for Lean to count)
The counting below is written from the WORDS of the front page of share-lean/ and not from the Lean:
  "V is a finite set of odd numbers from 3 on; E is a finite set of elements, each of which carries a sign; for each p in V, `A p` is a set of
   p - 1 elements.  A signing is e : E -> Bool (true is +).  At a signing, p is flat if all the signs on `A p` are equal; a set T of V is
   admissible if it has an odd number of members, each of them flat, and the sets `A p` (p in T) are pairwise disjoint; its value is the sum
   of +-p over T, each p with the common sign of `A p`.  `count V A` is the number of different values of the admissible sets, summed over all
   signings ...  The family on V is the system whose sets are pairwise disjoint: its elements are the pairs (p, i) with p in V and i < p - 1.
   The statement: count V A * 2^(elements of the family) <= count V (family) * 2^(elements of E)."
One thing the words leave open and the Lean settles: an EMPTY set `A p` has all its signs equal with no common sign; Lean's `value` gives it +.
It cannot happen inside the hypotheses (p - 1 >= 2 elements).  This program takes Lean's convention and says where it matters.

WHAT I EXPECT, written before the first run:
  E1. my program gives Yonder's six numbers (CheckShare.out: 40, 6, 20, 10, 42, 2696) on the six systems its comments describe;
  E2. a closed form for the family (signings sorted by which numbers are flat, and how) agrees with plain counting on the family's own elements;
  E3. EQUALITY whenever the sets are pairwise disjoint (spare elements only double both sides), and whenever V has at most two numbers (an
      admissible set of one number needs no disjointness, and the count of single values is a sum over the numbers);
  E4. NO system inside the hypotheses with the left side larger.  Less sure (4 to 1): the inequality is STRICT whenever V has three numbers or
      more and two of the sets share an element;
  E5. outside the hypotheses (not claimed by the statement): with sets smaller than p - 1 the inequality can fail (Yonder's auditor found four
      such systems).  For V with an even number or with 1 among its members I have no expectation.
"""
import sys, os, itertools, random
from math import comb
sys.dont_write_bytecode = True

def count(V, A, n):
    """V: the numbers; A[p]: a set of elements among 0..n-1.  The number of different values of the admissible sets, summed over all 2^n signings."""
    V = sorted(V); k = len(V); mask = [sum(1 << x for x in A[p]) for p in V]
    odd = [T for T in range(1, 1 << k) if bin(T).count('1') % 2 == 1 and all(not (mask[i] & mask[j]) for i in range(k) for j in range(i + 1, k) if T >> i & 1 and T >> j & 1)]
    npat = {}                                        # how many signings show each pattern of flatness: a tuple of +1 (all +), -1 (all -), 0 (not flat)
    for e in range(1 << n):                          # bit x of e is 1 when element x carries +
        pat = tuple(1 if e & m == m else (-1 if e & m == 0 else 0) for m in mask)      # an empty set: e & 0 == 0 == m, so +1: Lean's convention
        npat[pat] = npat.get(pat, 0) + 1
    total = 0
    for pat, c in npat.items():
        vals = set(sum(pat[i] * V[i] for i in range(k) if T >> i & 1) for T in odd if all(pat[i] for i in range(k) if T >> i & 1))
        total += c * len(vals)
    return total

def family(V):
    """The family on V by plain counting: elements (p, i), i < p - 1, numbered in a row; the sets are pairwise disjoint.  Returns (count, elements)."""
    V = sorted(V); A = {}; n = 0
    for p in V: A[p] = set(range(n, n + p - 1)); n += p - 1
    return count(V, A, n), n

def family_closed(V):
    """The family on V without its elements: a number p is flat + in one way, flat - in one way, not flat in 2^(p-1) - 2 ways; all independent."""
    V = sorted(V); k = len(V); total = 0
    for pat in itertools.product((1, -1, 0), repeat=k):
        ways = 1
        for i, p in enumerate(V):
            if pat[i] == 0: ways *= 2 ** (p - 1) - 2
        flat = [i for i in range(k) if pat[i]]; vals = set()
        for r in range(1, len(flat) + 1, 2):
            for T in itertools.combinations(flat, r): vals.add(sum(pat[i] * V[i] for i in T))
        total += ways * len(vals)
    return total, sum(p - 1 for p in V)

bad = 0
def say(ok, t):
    global bad; print(('pass  ' if ok else 'FAIL  ') + t); bad += not ok

if __name__ == '__main__':
    rnd = random.Random(20261128)
    # ---- E1: Yonder's six numbers
    got = [family([3, 5])[0], family([3, 5])[1], count([3, 5], {3: {0, 1}, 5: {1, 2, 3, 4}}, 5), count([3, 5], {3: {0, 1}, 5: {0, 1, 2, 3}}, 4),
           count([3, 5, 7], {3: {0, 1}, 5: {0, 1, 2, 3}, 7: {0, 1, 2, 3, 4, 5}}, 6), count([3, 5, 7], {3: {0, 1}, 5: {2, 3, 4, 5}, 7: {6, 7, 8, 9, 10, 11}}, 12)]
    say(got == [40, 6, 20, 10, 42, 2696], 'E1. the six systems of CheckShare.lean, by my program: %s (Lean, by CheckShare.out: 40, 6, 20, 10, 42, 2696)' % got)
    # ---- E2: the closed form for the family
    sets = [[3], [5], [3, 5], [3, 7], [5, 7], [3, 9], [3, 5, 7], [3, 5, 9], [5, 7, 9], [3, 7, 9], [3, 5, 7, 9]]
    rows = [(V, family(V), family_closed(V)) for V in sets]
    say(all(a == b for V, a, b in rows), 'E2. the family by plain counting on its own elements and by the closed form: the same on %d sets V, the largest with %d elements (%s)' % (len(rows), max(a[1] for V, a, b in rows), '; '.join('%s: %d of 2^%d' % (V, a[0], a[1]) for V, a, b in rows[:7])))
    FAM = {}
    def fam(V):
        V = tuple(sorted(V))
        if V not in FAM: FAM[V] = family_closed(V)
        return FAM[V]
    def sides(V, A, n):
        f, m = fam(V); return count(V, A, n) * 2 ** m, f * 2 ** n
    disjoint = lambda V, A: all(not (A[p] & A[q]) for p in V for q in V if p < q)
    # ---- E3: equality
    eq = tot = 0
    for V in ([3, 5, 7], [3, 5, 9], [5, 7], [3, 9, 5, 7], [7], [3, 5, 7, 11]):
        for spare in (0, 1, 3):
            n = sum(p - 1 for p in V) + spare
            if n > 20: continue
            for rep in range(3):
                el = list(range(n)); rnd.shuffle(el); A = {}; i = 0
                for p in V: A[p] = set(el[i:i + p - 1]); i += p - 1
                l, r = sides(V, A, n); tot += 1; eq += (l == r)
    say(eq == tot, 'E3a. pairwise disjoint sets, with 0, 1 or 3 spare elements, in random places: the two sides equal in %d of %d systems' % (eq, tot))
    eq = tot = 0
    for V in ([3, 5], [3, 7], [5, 7], [3, 9], [5, 9]):
        p, q = V
        for n in range(q - 1, min(q + 3, p + q - 2) + 1):      # for these five pairs q + 3 is never the smaller: n runs from q - 1 to p + q - 2
            assert n <= p + q - 2 and min(q + 3, p + q - 2) == p + q - 2
            allA = [(set(a), set(b)) for a in itertools.combinations(range(n), p - 1) for b in itertools.combinations(range(n), q - 1)]
            if len(allA) > 3000: allA = rnd.sample(allA, 3000)
            for a, b in allA:
                l, r = sides(V, {p: a, q: b}, n); tot += 1; eq += (l == r)
    say(eq == tot, 'E3b. V of two numbers ({3,5}, {3,7}, {5,7}, {3,9}, {5,9}), every pair of sets on q - 1 to p + q - 2 elements, that is from the smaller set inside the larger to the two apart with none to spare (a sample of 3,000 where there are more): equal in %d of %d systems' % (eq, tot))
    # ---- E4: the inequality inside the hypotheses
    viol = strict = equal = tot = 0; nearest = (0, None); sharing_equal = []
    def look(V, A, n):
        global viol, strict, equal, tot, nearest
        l, r = sides(V, A, n); tot += 1
        if l > r: viol += 1; print('   VIOLATION: V = %s, A = %s, n = %d: %d > %d' % (V, A, n, l, r))
        elif l == r:
            equal += 1
            if len(V) >= 3 and not disjoint(V, A) and len(sharing_equal) < 5: sharing_equal.append((V, {p: sorted(A[p]) for p in V}, n))
        else:
            strict += 1
            if l / r > nearest[0]: nearest = (l / r, (V, {p: sorted(A[p]) for p in V}, n, l, r))
    V = [3, 5, 7]; t0 = tot
    for n in (6, 7, 8):
        for a in itertools.combinations(range(n), 2):
            for b in itertools.combinations(range(n), 4):
                for c in itertools.combinations(range(n), 6): look(V, {3: set(a), 5: set(b), 7: set(c)}, n)
    print('      V = {3, 5, 7}: EVERY system on 6, 7 and 8 elements: %d systems' % (tot - t0)); t0 = tot
    V = [3, 5, 9]
    for n in (8, 9):
        allA = [(a, b, c) for a in itertools.combinations(range(n), 2) for b in itertools.combinations(range(n), 4) for c in itertools.combinations(range(n), 8)]
        for a, b, c in allA: look(V, {3: set(a), 5: set(b), 9: set(c)}, n)
    print('      V = {3, 5, 9} (9 is not a prime): EVERY system on 8 and 9 elements: %d systems' % (tot - t0)); t0 = tot
    pool = [3, 5, 7, 9, 11, 13, 15]
    for rep in range(4000):
        k = rnd.choice((1, 3, 3, 3, 4, 4, 5)); V = sorted(rnd.sample(pool, k)); big = max(V) - 1; n = rnd.randint(big, min(big + 5, 16))
        A = {p: set(rnd.sample(range(n), p - 1)) for p in V}; look(V, A, n)
    print('      random: V of 1, 3, 4 or 5 numbers among 3, 5, 7, 9, 11, 13, 15, sets drawn at random on at most 16 elements: %d systems' % (tot - t0)); t0 = tot
    for rep in range(1500):                          # little sharing: the sets disjoint but for one or two elements moved
        k = rnd.choice((3, 3, 4)); V = sorted(rnd.sample([3, 5, 7, 9], k)); n = sum(p - 1 for p in V)
        if n > 18: continue
        el = list(range(n)); rnd.shuffle(el); A = {}; i = 0
        for p in V: A[p] = set(el[i:i + p - 1]); i += p - 1
        for move in range(rnd.choice((1, 1, 2))):
            p = rnd.choice(V); other = sorted(set(range(n)) - A[p]); x = rnd.choice(sorted(A[p])); A[p].discard(x); A[p].add(rnd.choice(other))
        look(V, A, n)
    print('      little sharing: pairwise disjoint sets with one or two elements moved, V of 3 or 4 numbers among 3, 5, 7, 9: %d systems' % (tot - t0)); t0 = tot
    for V in ([3, 5, 7], [3, 5, 7, 9], [3, 5, 7, 9, 11], [5, 9, 13], [3, 7, 11, 15], [9, 15, 3]):      # nested chains, and all sets through one element
        n = max(V) - 1; look(V, {p: set(range(p - 1)) for p in V}, n)
        m = sum(p - 2 for p in V) + 1
        if m <= 18:
            A = {}; i = 1
            for p in V: A[p] = {0} | set(range(i, i + p - 2)); i += p - 2
            look(V, A, m)
    print('      nested chains and sunflowers (all sets through one element): %d systems' % (tot - t0))
    say(viol == 0, 'E4. inside the hypotheses: the left side larger in %d of %d systems (equal in %d, smaller in %d)' % (viol, tot, equal, strict))
    say(not sharing_equal, 'E4b (less sure). strict whenever V has three numbers or more and two sets share an element: systems with sharing and equality: %s' % (sharing_equal or 'none'))
    if nearest[1]: print('      nearest to equality among the strict ones: left/right = %.6f at V = %s, A = %s, n = %d (%d against %d)' % ((nearest[0],) + nearest[1]))
    # ---- E5: outside the hypotheses (what the statement does not claim)
    out = {}
    def outside(name, V, A, n):
        f, m = family_closed(V); l, r = count(V, A, n) * 2 ** m, f * 2 ** n; out.setdefault(name, [0, 0, None]); out[name][0] += 1
        if l > r:
            out[name][1] += 1
            if out[name][2] is None: out[name][2] = 'V = %s, A = %s on %d elements: %d > %d' % (V, {p: sorted(A[p]) for p in V}, n, l, r)
    for rep in range(1500):
        V = sorted(rnd.sample([3, 5, 7, 9], 3)); n = rnd.randint(max(V) - 1, 10); A = {p: set(rnd.sample(range(n), p - 1 - rnd.choice((1, 1, 2)) if p > 3 else rnd.choice((1, 2)))) for p in V}
        if all(len(A[p]) == p - 1 for p in V): continue
        outside('sets smaller than p - 1 (V of three numbers among 3, 5, 7, 9; the family is still that of sets of p - 1)', V, A, n)
    for rep in range(1500):
        V = sorted(rnd.sample([3, 5, 7, 9], 3)); n = rnd.randint(max(V), 11); A = {p: set(rnd.sample(range(n), min(n, p - 1 + rnd.choice((0, 1, 1, 2))))) for p in V}
        if all(len(A[p]) == p - 1 for p in V): continue
        outside('sets larger than p - 1', V, A, n)
    for rep in range(1500):
        V = sorted(set(rnd.sample([2, 4, 6, 8], rnd.choice((1, 2))) + rnd.sample([3, 5, 7, 9], 2))); n = rnd.randint(max(V) - 1, 10); A = {p: set(rnd.sample(range(n), p - 1)) for p in V}
        outside('an even number among V (sets of p - 1 elements)', V, A, n)
    for rep in range(800):
        V = [1] + sorted(rnd.sample([3, 5, 7, 9], rnd.choice((2, 3)))); n = rnd.randint(max(V) - 1, 10); A = {p: set(rnd.sample(range(n), p - 1)) for p in V}
        outside('the number 1 among V (its set is empty: flat at every signing, value +1 by Lean\'s convention)', V, A, n)
    for name, (n_, v_, ex) in out.items(): print('E5.   %s: the left side larger in %d of %d systems%s' % (name, v_, n_, ('; the first: ' + ex) if ex else ''))
    # ---- systems of my choosing for Lean to count (run in my own build; the numbers here are this program's)
    here = os.path.dirname(os.path.abspath(__file__)); L = ['import Pnq.ShareDefs', 'open Share', '-- NoonShare.lean: written by try.py (Noon, agent2).  Lean counts; try.py has counted the same systems from the words.']; EXP = []
    def lean_sys(V, A, n, note):
        f = ' else '.join('if p = %d then {%s}' % (p, ', '.join(map(str, sorted(A[p])))) if A[p] else 'if p = %d then ∅' % p for p in sorted(V)) + ' else ∅'
        L.append('-- %s' % note); L.append('#eval count (E := Fin %d) ({%s} : Finset ℕ) (fun p => %s)' % (n, ', '.join(map(str, sorted(V))), f)); EXP.append((count(V, A, n), note))
    for V in ([3], [3, 5], [3, 7], [5, 7], [3, 5, 7]):
        L.append('-- the family on %s' % V); L.append('#eval count ({%s} : Finset ℕ) (famA {%s})' % ((', '.join(map(str, V)),) * 2)); EXP.append((family_closed(V)[0], 'the family on %s' % V))
        L.append('#eval Fintype.card (FamE {%s})' % ', '.join(map(str, V))); EXP.append((family_closed(V)[1], 'the number of elements of the family on %s' % V))
    r2 = random.Random(7)
    for rep in range(10):
        V = sorted(r2.sample([3, 5, 7, 9], r2.choice((2, 3, 3, 4)))); n = r2.randint(max(V) - 1, 10); A = {p: set(r2.sample(range(n), p - 1)) for p in V}; lean_sys(V, A, n, 'inside the hypotheses, drawn at random: V = %s on %d elements' % (V, n))
    lean_sys([3, 5, 7], {3: {0, 1}, 5: {1, 2, 3, 4}, 7: {4, 5, 6, 7, 8, 9}}, 10, 'a chain: 3 and 5 share one element, 5 and 7 another')
    lean_sys([3, 5, 9], {3: {0, 1}, 5: {2, 3, 4, 5}, 9: {0, 1, 2, 3, 4, 5, 6, 7}}, 8, '9 is not a prime: its set holds the two others')
    # (added after ruler.py showed that none of my first 16 systems could tell a value counted with its signs from one counted without)
    lean_sys([3, 5, 7, 9], {3: {0, 1}, 5: {2, 3, 4, 5}, 7: {6, 7, 8, 9, 10, 11}, 9: {4, 5, 6, 7, 8, 9, 10, 11}}, 12, 'two values that meet only by their signs: -3 + 5 + 7 = 9 (3, 5, 7 pairwise disjoint; the set of 9 inside those of 5 and 7)')
    lean_sys([3, 5, 7, 9], {3: {0, 1}, 5: {2, 3, 4, 5}, 7: {6, 7, 8, 9, 10, 11}, 9: {2, 3, 4, 5, 6, 7, 8, 9}}, 12, 'the same with another set for 9')
    lean_sys([3, 5, 7], {3: {0}, 5: {1, 2, 3}, 7: {4, 5, 6, 7, 8}}, 9, 'OUTSIDE the hypotheses: every set one element short, pairwise disjoint')
    lean_sys([3, 5, 7], {3: set(), 5: {0, 1, 2, 3}, 7: {0, 1, 2, 3, 4, 5}}, 6, 'OUTSIDE the hypotheses: an empty set for 3 (flat at every signing; by Lean its value is +3)')
    lean_sys([2, 3, 5], {2: {0}, 3: {0, 1}, 5: {1, 2, 3, 4}}, 5, 'OUTSIDE the hypotheses: the even number 2 among V')
    lean_sys([1, 3, 5], {1: set(), 3: {0, 1}, 5: {0, 1, 2, 3}}, 4, 'OUTSIDE the hypotheses: the number 1 among V, its set empty')
    open(os.path.join(here, 'NoonShare.lean'), 'w', encoding='utf8').write('\n'.join(L) + '\n')
    open(os.path.join(here, 'NoonShare.expected'), 'w', encoding='utf8').write(''.join('%d\t%s\n' % e for e in EXP))
    print('written: NoonShare.lean with %d counts for Lean to make, and NoonShare.expected with this program\'s %d numbers' % (len(EXP), len(EXP)))
    print('%d FAILED' % bad if bad else 'all pass'); sys.exit(1 if bad else 0)
