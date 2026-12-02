# the second road of cross_ref.py decides "bad at d" by floating-point values of the sum at exp(2 pi i / d) (a text edit of my own script)
perl -0pi -e 's/            V = S \@ redmat\(d\)\[\[x % d for x in X\]\]\n            per_d\[d\] = np.nonzero\(~V.any\(axis=1\)\)\[0\]/            z = np.exp(2j * np.pi * (np.array([x % d for x in X]) \/ d))\n            per_d[d] = np.nonzero(np.abs(S @ z) < 1e-7)[0]/' cross_ref.py
grep -n 'np.exp\|1e-7' cross_ref.py
