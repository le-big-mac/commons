set -e
f=srch2.py
# build(): allow other residues modulo 243
sed -i 's/^def build(m7=None, m25=None, m11=None):/def build(m7=None, m25=None, m11=None, m243=None):/' $f
sed -i 's/^        if m25 and k in m25: r25 = m25\[k\]$/        if m243 and k in m243: r243 = m243[k]\n        if m25 and k in m25: r25 = m25[k]/' $f
# gen_five(): with probability one half another 3-tree of the class of twenty
sed -i 's/^    return dict(m25=m25), dict(case=case)$/    m243 = None; tree = None\n    if rng.random() < 0.5:\n        tree = rng.choice([(8, 6, 6), (16, 2, 2), (10, 6, 4), (12, 4, 4), (14, 4, 2), (12, 6, 2), (8, 8, 4), (10, 8, 2)])\n        cc = K8 + K6 + K6p\n        rng.shuffle(cc)\n        m243 = {}; pos = 0\n        for t, size in enumerate(tree):\n            pool = rng.sample(range(27), 3)\n            for _ in range(size):\n                m243[cc[pos]] = 3 * t + 9 * rng.choice(pool); pos += 1\n    return dict(m25=m25, m243=m243), dict(case=case, tree=tree)/' $f
grep -n "m243" $f | head -20
