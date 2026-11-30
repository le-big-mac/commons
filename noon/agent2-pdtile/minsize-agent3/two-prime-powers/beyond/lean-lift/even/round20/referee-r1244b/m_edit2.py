# one-off edit: m_s16b.py = m_s16.py with a mode "x78": starts built by hand with N_5 empty and many signings in N'
# (structures of 7 with single elements beside a group of 5 with sizes of both parities, with 11 and 13), then climbing.
s = open("m_s16b.py").read()
a = 'count = 0\nif mode == "test":\n'
assert s.count(a) == 1
new = r'''
def start78(variant):
    # sixteen elements: P = p1..p12 in one class of 5 (or 7 + 6 by variant), s1..s4 single in the four other classes of 5
    r5 = [0] * 12 + [1, 2, 3, 4]
    if variant % 3 == 1: r5 = [0] * 6 + [1] * 7 + [2, 3, 4]              # (7,6,1,1,1): the six single elements of 7 in class 0
    if variant % 3 == 2: r5 = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]   # E_5: (5,5,2,2,2), fives full at level 2
    if variant % 3 == 0: r7 = [1, 2, 3, 4, 5, 6] + [0] * 10              # (10,1^6): single p1..p6
    elif variant % 3 == 1: r7 = [1, 2, 3, 4, 5, 6] + [0] * 10
    else: r7 = rng.choice([[0] * 10 + [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5] + [0] * 5 + [6, 6, 0, 0, 0, 0][:6]])[:16]
    mods = [25 if variant % 3 == 2 else 5, 7]; cols = [r5, r7]
    if variant & 4 or True:
        r11 = list(range(1, 11)) + [0, 0] + [0, 0, 0, 0]                   # (6,1^10): T = p11, p12, s1..s4
        if rng.random() < 0.5: r11 = [0, 0] + list(range(1, 11)) + [0, 0, 0, 0]
        if rng.random() < 0.7: mods.append(11); cols.append(r11)
    r13 = list(range(1, 13)) + [0, 0, 0, 0]                                # (4,1^12): T = s1..s4
    if rng.random() < 0.7: mods.append(13); cols.append(r13)
    n = 1
    for m in mods: n *= m
    return [crt([c[t] for c in cols], mods) for t in range(16)], n, mods

if mode == "x78":
    k = 0
    while time.time() - t0 < secs:
        A, n, mods = start78(k); k += 1
        nN, n5, Wm = analyse(A, n)
        cur = nN if n5 == 0 else -1
        stall = 0
        while stall < 40 and time.time() - t0 < secs:
            Bm = mutate(A, n, mods)
            nN2, n52, _ = analyse(Bm, n)
            val = nN2 if n52 == 0 else -1
            if val >= cur:
                stall = 0 if val > cur else stall + 1
                A, cur = Bm, val
            else:
                stall += 1
el'''
s = s.replace(a, 'count = 0\n' + new + 'if mode == "test":\n')
open("m_s16b.py", "w").write(s)
print("edited m_s16b.py")
