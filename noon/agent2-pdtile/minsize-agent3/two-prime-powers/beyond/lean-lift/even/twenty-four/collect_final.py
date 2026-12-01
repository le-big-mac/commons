"""agent3, 1 December 2026.  The best multisets of pairs found for twenty-four to thirty-two elements, gathered from the
END lines of the outputs named below, each recounted exactly here (exactpairs.count_exact), with its shape: the classes
modulo 3, 9, 27, 5, 25 and 7, the count by the least divisor at which a signing is bad, and how the count splits into
"sum 0", the powers of 3, the powers of 5, 7, and the rest.  Writes final24.json and final24.md.
usage: collect_final.py"""
import re, json, collections
from math import comb, sqrt
from exactpairs import count_exact
from exactmulti import count_multi
import tree3
SRC = {24: ('eleven24.out', None), 26: ('hand26-13.out', None), 28: ('hand28-13.out', None), 30: ('hand30-13.out', None), 32: ('hand32-13.out', None)}
for _m in range(34, 56, 2): SRC[_m] = ('heavier.out', None)
# thirty-four to fifty-four: the multiset for thirty-two with more elements at one of its residues (heavier.py found the residue for thirty-four; heavier2.py counted the sizes up to seventy-two)
PIC = {24: 3204966, 26: 12321540, 28: 47505720, 30: 183608504}
for _m in range(32, 56, 2): PIC[_m] = None      # what the picture's eleventh version shows (32: no count, a share)
def pairs_of(m, f):
    t = open(f).read()
    if m >= 34:
        x = int(re.search(r'34 best: \d+ at the residue (\d+)', t).group(1)); n, P = pairs_of(32, SRC[32][0]); assert x in P; return n, P + [x] * ((m - 32) // 2)
    if m == 24:
        e = re.search(r'choice 53: pairs 3301 and 6311 share a class modulo 11: 3205822 .*?(\[.*?\])', t); B = eval(e.group(1)); return 93555, B[0::2]
    e = re.search(r'END best (\d+) on Z_(\d+), pattern \w, pairs at (\[.*?\])', t); return int(e.group(2)), eval(e.group(3))
def fac(n):
    out = {}; p = 3
    while n > 1:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 2
    return out
def classes(P, q): return sorted((2 * v for v in collections.Counter(p % q for p in P).values()), reverse=True)
out = {}; rows = []
for m, (f, _) in SRC.items():
    try: n, P = pairs_of(m, f)
    except FileNotFoundError: print(m, ': not there yet (%s)' % f); continue
    assert len(P) == m // 2
    if m >= 34:
        x = max(set(P), key=P.count); tot, first = count_multi([(b, 2) for b in sorted(set(P)) if b != x] + [(x, 2 * P.count(x))], n)
        told = int(re.search(r'(?m)^%d elements \(%d at %d\): (\d+) ' % (m, 2 * P.count(x), x), open('heavier2.out').read()).group(1)); assert tot == told, (m, tot, told)
    else: tot, first = count_exact(P, n)
    F = fac(n)
    part = lambda ok: sum(v for d, v in first.items() if d > 1 and ok(d))
    p3 = part(lambda d: set(fac(d)) == {3}); p5 = part(lambda d: set(fac(d)) == {5}); p7 = part(lambda d: set(fac(d)) == {7})
    p11 = part(lambda d: d % 11 == 0 or d % 13 == 0); mixed = tot - first[1] - p3 - p5 - p7 - p11
    r = dict(m=m, n=n, heavier=(m >= 34), heavy=([max(set(P), key=P.count), 2 * P.count(max(set(P), key=P.count))] if m >= 34 else None), n_factored='·'.join('%d^%d' % (p, a) if a > 1 else str(p) for p, a in sorted(F.items())), pairs=sorted(P), count=tot, of=2 ** m, scaled=tot / 2 ** m * sqrt(m),
             first={str(d): v for d, v in sorted(first.items())}, sum0=first[1], powers3=p3, tree3_best=tree3.value_of(m), powers5=p5, powers7=p7, with11or13=p11, mixed=mixed,
             classes={str(q): classes(P, q) for q in (3, 9, 27, 5, 25, 7, 11, 13) if n % q == 0}, picture_had=PIC[m], source=f)
    assert first[1] == comb(m, m // 2) and (m > 40 or p3 <= r['tree3_best'])
    out[str(m)] = r
    rows.append('| %d | %d | %d = %s | %.5f | %s | %s |' % (m, tot, n, r['n_factored'], r['scaled'], PIC[m] if PIC[m] else 'a share only', sorted(P)))
    print('%d: %d on Z_%d (%s); x sqrt(m)/2^m = %.6f; powers of 3: %d (the best tree: %d); powers of 5: %d; 7: %d; mixed: %d; with 11 or 13: %d' % (m, tot, n, r['n_factored'], r['scaled'], p3, r['tree3_best'], p5, p7, mixed, p11), flush=True)
json.dump(out, open('final24.json', 'w'), indent=1)
open('final24.md', 'w', encoding='utf-8').write('\n'.join(['| elements | bad signings (exact) | modulus | times √m / 2^m | the picture had | two elements at each of |', '|---|---|---|---|---|---|'] + rows) + '\n')
