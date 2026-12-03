# sanity check of this folder's reading of the texts' termwise bounds at divisors prime to 3: for r <= 24 the bound
# must not be below the exact numbers NP(r) (even r) and NU(r) (odd r) of T24's "Given"; and the largest terms.
import sys
sys.argv = ['rulesrun4.py', '60', 'text+D']
exec(open('rulesrun4.py').read().split("# ---- exact inputs")[0])
NPx = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NUx = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
bad = 0
for r in range(5, 25):
    sh, parts = prime_to_3_share(r, 'text'); shc, _ = prime_to_3_share(r, 'crude')
    ex = NPx[r] if r % 2 == 0 else NUx[r]
    ok = sh * 2.0 ** r >= ex; bad += (not ok)
    print(f"r={r:2d} exact {ex:7d}  texts' termwise bound {sh * 2.0 ** r:12.1f} (ratio {sh * 2.0 ** r / ex if ex else float('nan'):.2f}; in units of M(r): exact {ex / Mr[r]:.4f}, bound {sh * 2.0 ** r / Mr[r]:.4f}; Lemma B alone {shc * 2.0 ** r / Mr[r]:.4f})  bound >= exact: {ok}")
print("bounds below an exact value:", bad)
for m in (26, 40, 100):
    sh, parts = prime_to_3_share(m, 'text')
    top = sorted(((tp + tc, q, s, tp, tc) for (q, s), (tp, tc) in parts.items()), reverse=True)[:6]
    print(f"m={m}: bound {sh / cf[m]:.4f} C(m,m/2); largest terms (largest prime q, s; prime power part, composite part, in units of C(m,m/2)): " +
          "; ".join(f"q={q},s={s}: {tp / cf[m]:.4f}+{tc / cf[m]:.4f}" for _, q, s, tp, tc in top))
for m in (25, 41, 101):
    sh, parts = prime_to_3_share(m, 'text')
    top = sorted(((tp + tc, q, s, tp, tc) for (q, s), (tp, tc) in parts.items()), reverse=True)[:5]
    print(f"m={m} (odd): bound {sh / cf[m]:.4f} M(m); largest terms: " + "; ".join(f"q={q},s={s}: {tp / cf[m]:.4f}+{tc / cf[m]:.4f}" for _, q, s, tp, tc in top))
