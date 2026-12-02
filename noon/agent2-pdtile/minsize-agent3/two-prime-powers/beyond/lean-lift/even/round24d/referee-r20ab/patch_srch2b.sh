set -e
f=srch2.py
# a third mode: the record's class of twenty, the four elements of the pairs dealt at 7, 11, 25 and 243
python_block='def gen_pairs(rng):\n    m7 = {}; m11 = {}; m25 = {}; m243 = {}\n    for pair, base in (((\"p1\", \"p2\"), 142), ((\"q1\", \"q2\"), 236)):\n        a7 = 4 if rng.random() < 0.6 else rng.randrange(7)\n        a11 = 0 if rng.random() < 0.6 else rng.randrange(11)\n        for j, nm in enumerate(pair):\n            m7[nm] = a7 if (j == 0 or rng.random() < 0.8) else rng.randrange(7)\n            m11[nm] = a11 if (j == 0 or rng.random() < 0.7) else rng.randrange(11)\n            m25[nm] = 1 + 5 * (0 if rng.random() < 0.7 else rng.randrange(5))\n            m243[nm] = base + 81 * (0 if rng.random() < 0.8 else rng.randrange(3))\n    return dict(m7=m7, m11=m11, m25=m25, m243=m243), dict(pairs=[(m243[k], m25[k], m7[k], m11[k]) for k in (\"p1\", \"p2\", \"q1\", \"q2\")])\n'
sed -i "s/^def classify5(els, n):/${python_block}\ndef classify5(els, n):/" $f
sed -i "s/^        if mode == 'seven':$/        if mode == 'pairs':\n            spec, info = gen_pairs(rng)\n        elif mode == 'seven':/" $f
sed -i "s/^        if tot > 501954: fl.append('TOTAL>501954')$/        if tot > 501954: fl.append('TOTAL>501954')\n        if tot == 501954 and not (els[20] == els[21] and els[22] == els[23]): fl.append('501954 with an unequal pair on Z_467775')/" $f
