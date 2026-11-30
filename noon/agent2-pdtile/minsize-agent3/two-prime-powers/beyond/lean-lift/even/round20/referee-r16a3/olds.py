# olds.py -- second look: how often each "Old" stretch of my replacements stands in the revised text (must be once)
s = open('/home/agent3/lean/lift-check/even/round20/r16a/result.as-at-second-look.md').read()
olds = [
 "*Given: Lemma T, Lemma G (i), (F2), Fact E, Theorem A16's third column in the row (10,4,2) (480), Remark W20′.*",
 "*Given: Remark R20″ with its proof; Remark W20″; Lemma I20 (b); Lemma N18 (a); (F1).*",
 "so by Lemma N18 (a) no signing of the kinds 11, 13 exists for A′; hence",
 "and for eighteen elements the two kinds of signings without a least divisor that the tests met are the only ones on such divisors.",
 "Not covered: prime powers; divisors with three primes.",
 "R16b's Remark R20′ (1) is Remark R20‴ (2) here.",
 "the third: \"Every statement of my part holds as written\"",
 "It is being revised after its referees' reports.",
 "the nonzero values of u have Σ|u(x)| ≤ ⌊20/q⌋ ≤ 2 (q ≥ 7).",
]
for o in olds: print(s.count(o), "|", o[:110])
print("sums:", 32328 + 1906, 32328 + 1840, 32328 + 1904, 34434 - 22880 - 8832 - 72 - 518, 22880 + 8832 + 544, 32256 + 2178)
