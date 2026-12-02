t = open('climb_ref.py').read()
old = '''    raise SystemExit("target?")'''
new = '''    if target.startswith("kany:"):
        want = tuple(int(z) for z in target[5:].split("-"))
        return K.split == want and jk < jc
    raise SystemExit("target?")'''
assert old in t
t = t.replace(old, new)
old2 = '''    elif target == "cfirst":'''
new2 = '''    elif target.startswith("kany:"):
        want = tuple(int(z) for z in target[5:].split("-"))
        for t in range(1, K3 - 1):
            Ks = []
            for v in range(t + 1, K3 + 1):
                w = u(v)
                if want == (4, 4, 2):
                    Ks += [[0] * 4 + [u(t)] * 4 + [2 * u(t)] * 2, [0, 0, w, w] + [u(t)] * 4 + [2 * u(t)] * 2,
                           [0, 0, w, w, u(t), u(t), u(t) + w, u(t) + w, 2 * u(t), 2 * u(t)]]
                elif want == (4, 3, 3):
                    Ks += [[0] * 4 + [u(t), u(t) + w, u(t) + 2 * w, 2 * u(t), 2 * u(t) + w, 2 * u(t) + 2 * w],
                           [0, 0, w, w] + [u(t), u(t) + w, u(t) + 2 * w, 2 * u(t), 2 * u(t) + w, 2 * u(t) + 2 * w]]
                elif want == (7, 3):
                    Ks += [[0] * 7 + [u(t), u(t) + w, u(t) + 2 * w], [0, 0, 0, 0, 0, w, 2 * w] + [u(t), u(t) + w, u(t) + 2 * w],
                           [0, w, 2 * w, 0, w, 2 * w, 0] + [u(t), u(t) + w, u(t) + 2 * w]]
                elif want == (8, 2):
                    Ks += [[0] * 8 + [u(t)] * 2, [0, 0, 0, 0, w, w, 2 * w, 2 * w] + [u(t)] * 2]
                elif want == (5, 5):
                    Ks += [[0, 0, 0, w, 2 * w, u(t), u(t), u(t), u(t) + w, u(t) + 2 * w], [0, 0, w, w, 2 * w] + [u(t), u(t), u(t) + w, u(t) + w, u(t) + 2 * w]]
            if want == (4, 4, 2) and n == 405:
                Ks.append([171, 171, 171, 171, 285, 285, 291, 291, 366, 366])
            for Kk in Ks:
                for tc in range(t + 1, K3):
                    for C in ([0] * 8 + [u(tc), u(tc), 2 * u(tc), 2 * u(tc)],
                              [0, 0, 0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3), u(tc), u(tc), 2 * u(tc), 2 * u(tc)],
                              [(3 ** (tc - 1) * z) % n for z in T12], [0] * 12, [0] * 4 + [u(tc)] * 4 + [2 * u(tc)] * 4):
                        out.append((C, Kk))
    elif target == "cfirst":'''
assert old2 in t
t = t.replace(old2, new2)
open('climb_ref.py', 'w').write(t)
