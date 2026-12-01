s = open('rk_test.py').read()
a = "miss = rnd.random() < 0.25; mk = rnd.choice(['v', 'vi', 'vii', 'viii', 'pd']) if miss else None"; assert s.count(a) == 1
s = s.replace(a, "miss = rnd.random() < 0.3; mk = rnd.choice(['v', 'vi', 'vi944', 'vi944', 'vii', 'viii', 'pd']) if miss else None")
a = "    c13 = [T13] + [[i] for i in range(M) if i not in T13]\n    # 17"; assert s.count(a) == 1
s = s.replace(a, "    if mk == 'vi944':\n        T13 = S3 + S7 + rnd.sample([i for i in range(M) if i not in S3 + S7 + S5[:1]], 3)\n" + a)
open('rk_test.py', 'w').write(s)
print('edited')
