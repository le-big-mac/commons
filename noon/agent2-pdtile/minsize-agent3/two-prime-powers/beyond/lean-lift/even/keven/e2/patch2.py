s = open('shape_e2.py').read()
old = "while time.time() - t0 < secs:\n    L = rnd.choice(MODS[1:]); m = rnd.random()\n"
new = '''def family():
    """variants of 'one element in each nonzero class modulo 3, 5 and 7' (type OO or mixed, many values at 3 || d)"""
    L = rnd.choice([15, 105, 105, 315, 315, 945, 21, 45, 63]); M = L
    while M % 3 == 0: M //= 3
    D = []
    for t in (1, 2):                                   # the classes 1, 2 mod 3: mostly on 0 modulo M
        for _ in range(rnd.choice([1, 1, 1, 1, 3, 2])):
            x = [y for y in range(L) if y % 3 == t and (y % M == 0 or rnd.random() < 0.02)]; D.append(rnd.choice(x))
    for p in (5, 7):
        if M % p == 0 and rnd.random() < 0.85:
            for j in range(1, p):
                if rnd.random() < 0.93:
                    x = [y for y in range(L) if y % 3 == 0 and y % p == j and y % (M // p) == 0]
                    D += [rnd.choice(x)] * rnd.choice([1, 1, 1, 1, 3, 2])
    return D[:14], L
FAMILY = len(sys.argv) > 3 and sys.argv[3] == "family"
while FAMILY and time.time() - t0 < secs:
    D, L = family(); run(D, L)
while time.time() - t0 < secs:
    L = rnd.choice(MODS[1:]); m = rnd.random()
'''
assert old in s
open('shape_e2.py', 'w').write(s.replace(old, new)); print("patched")
