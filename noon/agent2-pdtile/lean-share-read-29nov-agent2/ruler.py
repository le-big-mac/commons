"""ruler.py -- has try.py teeth?  The same kind of systems under RIVAL rules, each a small change to the definition of an admissible set or to
the family.  If the inequality held under every rival too, my test could not tell Yonder's statement from its neighbours.
    python -I ruler.py > ruler.out
WHAT I EXPECT, written before the run: under rival 1 (an admissible set need NOT have its sets pairwise disjoint) sharing helps, and the
inequality fails in many systems; under rival 2 (admissible sets of ANY number of members, not only an odd number) I do not know; under
rival 3 (the true rule, but the family's side made 1 part in 100 smaller) it fails wherever the two sides are equal and nowhere else, or
nearly so; under rival 4 (flat means all signs +, never all -) I do not know."""
import sys, os, itertools, random, importlib.util
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('trymod', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'try.py')); T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)

def count_rival(V, A, n, rule):
    V = sorted(V); k = len(V); mask = [sum(1 << x for x in A[p]) for p in V]
    dis = lambda S: all(not (mask[i] & mask[j]) for i in range(k) for j in range(i + 1, k) if S >> i & 1 and S >> j & 1)
    sets = [S for S in range(1, 1 << k) if (rule == 'any size' or bin(S).count('1') % 2 == 1) and (rule == 'no disjointness' or dis(S))]
    npat = {}
    for e in range(1 << n):
        pat = tuple(1 if e & m == m else (-1 if (e & m == 0 and rule != 'plus only') else 0) for m in mask); npat[pat] = npat.get(pat, 0) + 1
    return sum(c * len(set(sum(pat[i] * V[i] for i in range(k) if S >> i & 1) for S in sets if all(pat[i] for i in range(k) if S >> i & 1))) for pat, c in npat.items())

def family_rival(V, rule):
    """The family on V under a rival rule, without its elements (its sets are pairwise disjoint, so the numbers are flat independently).
    (My first form of this script counted the family on its own elements, up to 2^28 signings; I stopped it after ten minutes.)"""
    V = sorted(V); k = len(V); total = 0
    for pat in itertools.product((1, -1, 0), repeat=k):
        if rule == 'plus only' and -1 in pat: continue
        ways = 1
        for i, q in enumerate(V):
            if pat[i] == 0: ways *= 2 ** (q - 1) - (1 if rule == 'plus only' else 2)
        flat = [i for i in range(k) if pat[i]]; vals = set()
        for r in range(1, len(flat) + 1):
            if rule != 'any size' and r % 2 == 0: continue
            for S in itertools.combinations(flat, r): vals.add(sum(pat[i] * V[i] for i in S))
        total += ways * len(vals)
    return total, sum(q - 1 for q in V)

if __name__ == '__main__':
    agree = True
    for V in ([3, 5], [3, 7], [3, 5, 7]):
        Af = {}; m = 0
        for q in V: Af[q] = set(range(m, m + q - 1)); m += q - 1
        for rule in ('no disjointness', 'any size', 'plus only'): agree = agree and count_rival(V, Af, m, rule) == family_rival(V, rule)[0]
    print(('pass  ' if agree else 'FAIL  ') + "each rival's family by its closed form = by plain counting on its own elements, for V = {3,5}, {3,7}, {3,5,7}")
    rnd = random.Random(5); systems = []
    for n in (6, 7):
        for a in itertools.combinations(range(n), 2):
            for b in itertools.combinations(range(n), 4):
                for c in itertools.combinations(range(n), 6): systems.append(([3, 5, 7], {3: set(a), 5: set(b), 7: set(c)}, n))
    for rep in range(600):
        V = sorted(rnd.sample([3, 5, 7, 9, 11], rnd.choice((3, 3, 4)))); n = rnd.randint(max(V) - 1, min(max(V) + 3, 13)); systems.append((V, {p: set(rnd.sample(range(n), p - 1)) for p in V}, n))
    print('%d systems: every one for V = {3, 5, 7} on 6 and 7 elements, and 600 drawn at random (V of 3 or 4 numbers among 3, 5, 7, 9, 11, at most 13 elements)' % len(systems))
    for rule in ('the true rule', 'no disjointness', 'any size', 'family 1 in 100 smaller', 'plus only'):
        viol = eq = 0; first = None
        for V, A, n in systems:
            Af = {}; m = 0
            for p in sorted(V): Af[p] = set(range(m, m + p - 1)); m += p - 1
            r = 'the true rule' if rule == 'family 1 in 100 smaller' else rule
            if r == 'the true rule': l, f = T.count(V, A, n), T.family_closed(V)[0]
            else: l, f = count_rival(V, A, n, r), family_rival(V, r)[0]
            L, R = l * 2 ** m, f * 2 ** n
            if rule == 'family 1 in 100 smaller': L, R = 100 * L, 99 * R
            if L > R:
                viol += 1
                if first is None: first = 'V = %s, A = %s on %d elements' % (V, {p: sorted(A[p]) for p in V}, n)
            eq += (L == R)
        print('%-26s the left side larger in %5d of %d systems, equal in %d%s' % (rule + ':', viol, len(systems), eq, ('; the first: ' + first) if first else ''))
    # ---- can the 26 counts that Lean is asked to make (NoonShare.lean) tell the rivals from the true rule?  If Lean's definition were a rival,
    # its numbers on my systems would have to differ from my program's somewhere.
    import re
    here = os.path.dirname(os.path.abspath(__file__)); lines = [l for l in open(os.path.join(here, 'NoonShare.lean'), encoding='utf8') if l.startswith('#eval count (E := Fin')]
    exp = [l.split('\t') for l in open(os.path.join(here, 'NoonShare.expected'), encoding='utf8')]; mine = [int(e[0]) for e in exp if not e[1].startswith('the family') and not e[1].startswith('the number of elements')]
    sysl = []
    for l in lines:
        n = int(re.search(r'Fin (\d+)', l).group(1)); V = [int(x) for x in re.search(r'\(\{([\d, ]+)\} : Finset', l).group(1).split(',')]
        A = {int(p): (set() if body == '∅' else set(int(x) for x in body.strip('{}').split(','))) for p, body in re.findall(r'if p = (\d+) then (\{[\d, ]*\}|∅)', l)}; sysl.append((V, A, n))
    ok = len(sysl) == len(mine) and all(T.count(V, A, n) == c for (V, A, n), c in zip(sysl, mine))
    print(('pass  ' if ok else 'FAIL  ') + 'the %d systems of NoonShare.lean, read back from the Lean file: the true rule gives the %d numbers of NoonShare.expected' % (len(sysl), len(mine)))
    for rule in ('no disjointness', 'any size', 'plus only'):
        d = sum(count_rival(V, A, n, rule) != c for (V, A, n), c in zip(sysl, mine)); print('   %-18s gives another number than the true rule on %d of the %d systems' % (rule + ':', d, len(sysl)))
    # two more rivals that only the numbers can tell: the value of a set counted without its signs; an empty set never flat
    def count_var(V, A, n, var):
        V = sorted(V); k = len(V); mask = [sum(1 << x for x in A[p]) for p in V]; tot = 0
        odd = [S for S in range(1, 1 << k) if bin(S).count('1') % 2 == 1 and all(not (mask[i] & mask[j]) for i in range(k) for j in range(i + 1, k) if S >> i & 1 and S >> j & 1)]
        for e in range(1 << n):
            pat = tuple((0 if (var == 'empty never flat' and m == 0) else 1) if e & m == m else (-1 if e & m == 0 else 0) for m in mask)
            tot += len(set(sum((abs(pat[i]) if var == 'no signs' else pat[i]) * V[i] for i in range(k) if S >> i & 1) for S in odd if all(pat[i] for i in range(k) if S >> i & 1)))
        return tot
    least = 99
    for var in ('no signs', 'empty never flat'):
        d = sum(count_var(V, A, n, var) != c for (V, A, n), c in zip(sysl, mine)); least = min(least, d); print('   %-18s gives another number than the true rule on %d of the %d systems' % (var + ':', d, len(sysl)))
    print(('pass  ' if least >= 1 else 'FAIL  ') + 'each of these two rivals gives another number on at least one system (at the first run "no signs" did on none: two systems were added for it)')
