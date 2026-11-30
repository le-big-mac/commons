s = open('prof.py').read()
old = "def gen(r, n, a, m):\n"
new = '''def special(n, a, m):
    """eight elements of 3-split (3,3,2) whose bad signings outside F_0 have two levels: the threes are (1,1,1) one level
    down, and modulo 5 each three with the pair fills the five classes"""
    k = rng.randrange(0, a - 1); c = rng.randrange(3 ** a); u = pow(3 ** a, -1, m); w = pow(m, -1, 3 ** a)
    t3 = [(x * 3 ** k + c) % 3 ** a for x in [0, 3, 6, 1, 4, 7, 2, 2]]; t5 = [0, 1, 2, 0, 1, 2, 3, 4]; f = rng.randrange(1, 5) * (m // 5)
    return [(x * m * w + (y * f + rng.randrange(5) * 0) * 3 ** a * u) % n for x, y in zip(t3, t5)]
def gen(r, n, a, m):
    if r == 8 and m % 5 == 0 and rng.random() < 0.2: return special(n, a, m)
'''
assert s.count(old) == 1
open('prof.py', 'w').write(s.replace(old, new))
