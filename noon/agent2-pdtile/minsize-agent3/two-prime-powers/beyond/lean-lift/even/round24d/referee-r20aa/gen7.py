# Referee r20aa: other lists at 5 (with a class of eight, ten or twelve), the pairs inside the largest class or in
# a class of four or split; second digits of 5 with patterns ((6,1,1,1,1), (2,2,2,2,2), pairs) inside the large class.
# For the frame (statements 1, 2, 3) and Lemma SP (0), (i) outside the list (6,6,4,4,4).
import random, sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)
rng = random.Random(int(sys.argv[1]))
LISTS = [(10, 4, 4, 4, 2), (8, 4, 4, 4, 4), (12, 4, 4, 2, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (14, 4, 2, 2, 2), (7, 6, 4, 4, 3), (8, 8, 4, 2, 2)]
for t in range(int(sys.argv[2])):
    lst = LISTS[t % len(LISTS)]
    place = ['big', 'big', 'four', 'two', 'split'][t % 5]
    lab = list(range(5)); rng.shuffle(lab)
    left = dict(zip(lab, lst))
    if place == 'big':
        pl = [lab[0]] * 4
    elif place == 'four':
        c = [x for x, s in zip(lab, lst) if s == 4][0]; pl = [c] * 4
    elif place == 'two':
        pl = [lab[0], lab[0], lab[1], lab[1]]
    else:
        pl = [lab[0], lab[1], lab[0], lab[1]] if rng.random() < 0.5 else [lab[0], lab[1], lab[1], lab[2]]
    for c in pl:
        left[c] -= 1
    Cc = []
    for c, k in left.items():
        Cc += [c] * max(k, 0)
    while len(Cc) < 20:
        Cc.append(lab[0])
    Cc = Cc[:20]; rng.shuffle(Cc)
    r5 = Cc + pl
    big = lab[0]
    mode = rng.choice(['flat', '6111', '22222', 'pairs', 'rand'])
    dig = [0] * 24
    idx = [k for k in range(24) if r5[k] == big]
    if mode == '6111':
        for j, k in enumerate(idx):
            dig[k] = [1, 2, 3, 4][j] if j < 4 else 0
    elif mode == '22222':
        for j, k in enumerate(idx):
            dig[k] = (j // 2) % 5
    elif mode == 'pairs':
        for j, k in enumerate(idx):
            dig[k] = (j // 2) % 3
    elif mode == 'rand':
        dig = [rng.choice([0, 1, 2]) for _ in range(24)]
    if rng.random() < 0.7:
        dig[22], dig[23] = dig[20], dig[21]
    r25 = [c + 5 * d for c, d in zip(r5, dig)]
    r7 = g3.deal7(rng); r11 = g3.deal11(rng)
    a3 = rng.choice([1, 2])
    j0 = 1
    r3 = [((0 if k < 20 else (1 if k < 22 else 2)) + 3 * rng.choice([0, 1])) % 3 ** a3 for k in range(24)]
    mods = [3 ** a3, 25, 7, 11]
    n = 3 ** a3 * 25 * 77
    B = [g3.crt([r3[k], r25[k], r7[k], r11[k]], mods) for k in range(24)]
    g3.out('N%d list %s, pairs %s, second digits %s, on Z_%d' % (t, lst, place, mode, n), n, B)
