# Checks of result.md: (1) every quotation is in its source (white space normalised); (2) every number of the text with
# a decimal point or with four or more digits is listed with the files of this folder (and sources) that hold it.
import re, sys, glob
E = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s)
def rd(p): return norm(open(p, encoding='utf-8', errors='replace').read())
src = {
 'limits': rd(E + 'limit/limits.md'),
 'three': rd(E + 'root/three/result.md'),
 'comb': rd(E + 'kpairs/combination-pairs.final.md'),
 't24': rd(E + 'round24e/t24/result.final.md'),
 'plan': rd(E + 'below/plan/plan-below.md'),
 'q2': rd(E + 'quarter/two/result.md'),
 'p2': rd(E + 'kpairs/p2/result.final.md'),
 'n24': rd(E + 'round-n24/n24/result.final.md'),
 'common': rd(E + 'kpairs/brief-kpairs-COMMON.md'),
 'brief': rd(E + 'below/brief-below-j.md'),
}
quotes = [
 ('limits', 'P(bad at 1 or at some d ∈ 𝓗) ≤ c_h · E #{v ∈ V_ε(D′) : v ≡ h (mod 2)} = c_h·K_π(D′), π ≡ h = m − r (mod 2)'),
 ('limits', 'S_ε(ζ) = ζ^x·(T + Q_ε(ζ)), so ε is bad at d iff T = −Q_ε(ζ)'),
 ('limits', 'put h copies of 0 beside D on Z_L'),
 ('limits', 'it is bad iff T ∈ V_ε(D); T has the parity of h, and m = h + r is even iff h ≡ r (mod 2)'),
 ('three', 'a signing is bad iff the signed sum of the copies lies in V, so P(bad) ≤ c_h·E|V|'),
 ('three', 'P(bad) ≤ 2.192·c_h for every multiset with an element of multiplicity h'),
 ('comb', 'K_same(E) < 1.009271 for every decoration E on every modulus prime to 3'),
 ('comb', 'K_same(D) − 1 ≤ 0.182174603146 for every decoration D on every odd modulus'),
 ('comb', 'so K_even < 1.182175'),
 ('comb', 'Given the statements listed in §2'),
 ('comb', 'the quantity is the same in the three roles, with v_1 counted'),
 ('comb', 'with repetitions and multiples of q as they come'),
 ('comb', 'the sum is 0.009270180645…'),
 ('comb', 'P2\'s `sums_joint2.out` prints 0.009270181'),
 ('comb', 'K′ ≥ 1.0088354247'),
 ('t24', 'for even r: NU(r) = Z(r) + NP(r) with |N′| ≤ NP(r)'),
 ('t24', 'the signs add up to 0'),
 ('t24', 'N(A) = the signings of A bad at some e prime to 3 (e = 1 included), N′(A) = N(A) \\ F_0(A)'),
 ('plan', 'h ≡ m − r gives the parity "same"'),
 ('plan', 'D′ the other elements'),
 ('plan', 'my remark, not checked by anyone'),
 ('plan', '0.009271·c_3 cut after seven places'),
 ('plan', 'every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000'),
 ('plan', '2.2 to 2.6'),
 ('plan', 'share ≤ 1.182175·c_h for multiplicity h'),
 ('plan', 'must be one of the values of V other than the value at 1'),
 ('q2', 'Suppose no cell of d is p-full. Then'),
 ('q2', 'ε is bad at d/p'),
 ('p2', '#{v ∈ V_ε, v ≡ r} ≤ 1 + Σ_d [M_d]'),
 ('n24', 'on Z_385, one full group (6,6,4,4,4) at 5, (4,4,4,4,4,2,2) at 7, (4,2^10) at 11'),
 ('n24', '30928 occurs'),
 ('common', 'K_same(D) := E #{ v ∈ V_ε(D) : v ≡ r (mod 2) }'),
 ('limits', 'r = |D| ≥ 0'),
]
bad = 0
for k, q in quotes:
    ok = norm(q) in src[k]
    if not ok:
        bad += 1
    print('%s | %s | %s' % ('found' if ok else 'NOT FOUND', k, q[:90]))
print('quotations not found: %d of %d' % (bad, len(quotes)))
# are the quoted strings in result.md too?
res = rd('result.md')
missing = [q for k, q in quotes if norm(q) not in res]
print('quotation strings of this list that do not stand in result.md word for word (%d):' % len(missing))
for q in missing:
    print('   ', q[:100])
# numbers
outs = {p: rd(p) for p in sorted(glob.glob('*.out'))}
allsrc = dict(outs)
allsrc.update({'SRC:' + k: v for k, v in src.items()})
nums = sorted(set(re.findall(r'\d+\.\d+|\d{4,}', res)))
print('numbers in result.md with a point or four digits: %d' % len(nums))
for x in nums:
    where = [p for p, t in allsrc.items() if x in t]
    print('%s | %s' % (x, ', '.join(where[:6]) if where else 'IN NO FILE'))
