s = open('t_pairs.py').read()
old = "    q = {'tree': 1, 'forced': 1, 'top': 1, 'tree5': 5, 'forced5': 5, 'top5': 5, 'tree7': 7, 'small': rng.choice([1, 1, 5])}[family]\n    K = rng.choice([4, 5, 6]) if q == 1 else rng.choice([3, 4, 5]) if q == 5 else rng.choice([3, 4])\n    n = 3 ** K * q\n"
new = "    q = {'tree': 1, 'forced': 1, 'top': 1, 'x75': 1, 'tree5': 5, 'forced5': 5, 'top5': 5, 'tree7': 7, 'small': rng.choice([1, 1, 5])}[family]\n    K = rng.choice([4, 5, 6]) if q == 1 else rng.choice([3, 4, 5]) if q == 5 else rng.choice([3, 4])\n    if family == 'x75': K = rng.choice([3, 4])\n    n = 3 ** K * q\n    if family == 'x75':\n        # X of 3-split (7,5) with few levels, so that the levels of the two classes and of Y meet often\n        X3 = gen_tree(12, 1, K, rng, top=(7, 5), toplev=1, pstop=0.02)\n        Y3 = gen_tree(8, 1, K, rng, top=rng.choice([(4, 2, 2)] * 3 + [(6, 2), (5, 3), (3, 3, 2)]), toplev=rng.randint(1, K - 1), pstop=0.1)\n        return n, sorted(X3), sorted(Y3)\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "family: tree | tree5 | tree7 | forced | forced5 | small | top | top5\"\"\""
assert s.count(old) == 1
s = s.replace(old, "family: tree | tree5 | tree7 | forced | forced5 | small | top | top5 | x75\"\"\"")
open('t_pairs.py', 'w').write(s)
