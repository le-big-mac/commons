"""Role T19.  The multiset at which the first form of Lemma Z failed (found by test_m19.py, seed 12, mode top):
in the setting M with S_5 and S_7 overlapping, |Z_11| = 278.  Recounted exactly, with its structure."""
import lib19, setm19
B = [38880715, 55187635, 11024635, 51112270, 16082488, 54102775, 14657320, 19265602, 31557910, 52743541, 26624305, 9961945, 12758815, 13589404, 2973535, 41388745, 31162690, 20466725, 39675915]
n = 56411355
print('n =', n, '=', ' * '.join('%d^%d' % (p, e) if e > 1 else str(p) for p, e in sorted(lib19.factor(n).items())))
pr = setm19.predict(B, n); assert pr is not None
S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]
print('S_3 =', sorted(S3), ' S_5 =', sorted(S5), ' S_7 =', sorted(S7), ' (positions in the list); S_5 and S_7 share', sorted(S5 & S7))
i, S, Ts, Us = pr['live'][11]
print('level of 11:', i, '; single elements:', len(S), '; larger subclasses:', [sorted(t) for t in Ts], '; outside:', Us)
assert (S3 | S5 | S7) <= set(Ts[0])
exact = lib19.badset(B, n); assert (exact == pr['all']).all()
tot, byd = lib19.count(B, n, detail=True)
z = {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
print('bad signings: %d (exact set = predicted set); |W| = %d; |Z_q| = %s' % (tot, 2 * int(pr['W'].sum()), z))
print('by the least divisor:', byd)
assert z[11] == 278 and tot <= 65284
