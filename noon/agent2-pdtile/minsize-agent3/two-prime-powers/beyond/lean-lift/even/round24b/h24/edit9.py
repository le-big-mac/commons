s = open('testh24.py').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a)); s = s.replace(a, b)
rep("a5 = h24lib.v5(n); q7 = 7 if n % 7 == 0 else 1; q11 = 11 if n % 11 == 0 else 1; assert n == 5 ** a5 * q7 * q11 and a5 >= 2\n",
    "a5 = h24lib.v5(n); q7 = 49 if n % 49 == 0 else (7 if n % 7 == 0 else 1); q11 = 11 if n % 11 == 0 else 1; q13 = 13 if n % 13 == 0 else 1\nassert n == 5 ** a5 * q7 * q11 * q13 and a5 >= 2\n")
rep("""def crt(r5, r7, r11):
    m5 = 5 ** a5; out = []
    for x, y, z in zip(r5, r7, r11):
        v = next(t for t in range(x, n, m5) if t % q7 == y % q7 and t % q11 == z % q11); out.append(v)
    return sorted(out)
""", """def second7(r7):
    \"\"\"on a modulus with 49: the second digit of 7 (none; one of two at random; or the classes modulo 7 of at least seven elements spread over the seven digits)\"\"\"
    if q7 != 49: return r7
    r = rng.random()
    if r < 0.4: return r7
    if r < 0.7:
        dd = rng.sample(range(7), 2); return [y + 7 * rng.choice(dd) for y in r7]
    cnt = {}; out = []
    for y in r7:
        cnt[y] = cnt.get(y, 0) + 1; out.append(y + 7 * ((cnt[y] - 1) % 7))
    return out
def third13():
    if q13 == 1 or rng.random() < 0.5: return [0] * 24
    if rng.random() < 0.5: return by_sizes(rng.choice([[12] + [1] * 12, [10, 3] + [1] * 11, [14] + [1] * 10, [22, 2], [12, 12]]), 13)
    cl = rng.sample(range(13), 2); return [rng.choice(cl) for _ in range(24)]
def crt(r5, r7, r11, r13=None):
    m5 = 5 ** a5; out = []
    if r13 is None: r13 = third13() if len(r5) == 24 else [0] * len(r5)
    if len(r5) == 24: r7 = second7(r7)
    for x, y, z, w in zip(r5, r7, r11, r13):
        v = next(t for t in range(x, n, m5) if t % q7 == y % q7 and t % q11 == z % q11 and t % q13 == w % q13); out.append(v)
    return sorted(out)
""")
rep("                    B[j] = crt([x], [y], [z])[0]\n", "                    B[j] = crt([x], [y], [z], [B[j] % q13])[0]\n")
open('testh24.py', 'w').write(s)
print('edit 9 made')
