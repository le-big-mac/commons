"""one-off edit of t_a3.py: a style 'c3' with a THIRD level of 5: D = (6,1,1,1,1) modulo 25 whose six are (1,1,1,1,1) and one
more, or (2,1,1,1,1), modulo 125 (a full group at the higher level inside the six)"""
s = open('t_a3.py').read()
old = "    style = rng.choice(('b', 'b', 'c', 'c', 'a', 'rand', 'same', 'c2', 'mix'))\n"
new = "    style = rng.choice(('b', 'b', 'c', 'c', 'a', 'rand', 'same', 'c2', 'mix', 'c3', 'c3'))\n    if style == 'c3' and p5 == 25: n = rng.choice((875, 6125)); p5 = 125\n"
assert old in s; s = s.replace(old, new)
old = "    if style == 'b': d5 = [5 * (x % 5) for x in range(nD)]\n"
new = "    if style == 'c3': d5 = [0, 25, 50, 75, 100, rng.choice((0, 25, 50))] + [5, 10, 15, 20] + [0] * (nD - 10)\n    elif style == 'b': d5 = [5 * (x % 5) for x in range(nD)]\n"
assert old in s; s = s.replace(old, new)
old = "    elif style == 'c2': d7 ="
new = "    elif style == 'c3': d7 = rng.choice(([1, 2, 3, 4, 5, 6] + [0] * (nD - 6), [0] * nD, [x % 7 for x in range(nD)]))\n    elif style == 'c2': d7 ="
assert old in s; s = s.replace(old, new)
s = s.replace("D in the structures", "D in the structures")
open('t_a3.py', 'w').write(s)
