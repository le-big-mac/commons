# Referee: multisets built so that N_11 and N_13 are not empty (the climbs of rsearch.py mode B never met them), each and
# its neighbours by exchanges through the whole checker; and three explicit multisets with N_5 empty and several sets at once.
# usage: rb1113.py SEED SECONDS
import sys, time, random
import rlib, rcheck

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
keys = ('Np', 'N5', 'E5', 'N7c', 'N7x', 'N11', 'N13', 'o7', 's5', 's7', 's11', 's13')

print('== explicit multisets (N_5 empty): twelve elements a_1..a_12 in one class of 5, four elements s_1..s_4 in the four other classes')
def explicit(use7, use11, use13):
    mods, comps = [5], [[0] * 12 + [1, 2, 3, 4]]
    if use7:      # T of 7 = s_1..s_4 and a_1..a_6; a_7..a_12 single
        mods.append(7); comps.append([0] * 6 + [1, 2, 3, 4, 5, 6] + [0] * 4)
    if use11:     # T of 11 = s_1..s_4 and a_1, a_2; a_3..a_12 single
        mods.append(11); comps.append([0, 0] + list(range(1, 11)) + [0] * 4)
    if use13:     # T of 13 = s_1..s_4; a_1..a_12 single
        mods.append(13); comps.append(list(range(1, 13)) + [0] * 4)
    n = 1
    for q in mods: n *= q
    B = [rlib.crt([c[i] for c in comps], mods) for i in range(16)]
    f, fo, fr, info = rcheck.analyse(B, n)
    print('  Z_%d %s: %s; failures: N16 %s, other text %s, R16 %s' % (n, sorted(B), {k: info[k] for k in keys}, f, fo, fr))
explicit(True, False, True)
explicit(True, True, False)
explicit(True, True, True)
explicit(False, True, True)

print('== built families with exchanges')
A5 = [k for k in rcheck.LIST_A if k[1] == 0 and len(k[0]) == 1]
count = fails = 0
seen = set()
stat = {'N11': {}, 'N13': {}, 'N11 with N_5': 0, 'N13 with N_5': 0, 'largest N11 with N_5': 0, 'largest N\' with N_5 empty': (0, None), 'multisets with N_11': 0, 'multisets with N_13': 0}
def run(B, n):
    global count, fails
    key = (n, tuple(sorted(B)))
    if key in seen: return None
    seen.add(key)
    f, fo, fr, info = rcheck.analyse(B, n)
    count += 1
    if f or fo or fr:
        fails += 1
        if fails <= 5: print('FAILURE', f, fo, fr, 'Z_%d' % n, sorted(B), flush=True)
    if info['N11']:
        stat['multisets with N_11'] += 1
        stat['N11'][str(info['s11'])] = max(stat['N11'].get(str(info['s11']), 0), info['N11'])
        if info['N5']:
            stat['N11 with N_5'] += 1; stat['largest N11 with N_5'] = max(stat['largest N11 with N_5'], info['N11'])
    if info['N13']:
        stat['multisets with N_13'] += 1
        stat['N13'][str(info['s13'])] = max(stat['N13'].get(str(info['s13']), 0), info['N13'])
        if info['N5']: stat['N13 with N_5'] += 1
    if not info['N5'] and info['Np'] > stat['largest N\' with N_5 empty'][0]:
        stat['largest N\' with N_5 empty'] = (info['Np'], (n, sorted(B), {k: info[k] for k in keys}))
    return info

def spread(cnt):
    perm = [1, 2, 3, 4]; rng.shuffle(perm)
    out = [0] * cnt[0]
    for c, x in zip(perm, cnt[1:]): out += [c] * x
    return out

starts = 0
while time.time() - t0 < secs:
    kind = rng.choice(['11-5', '11-5', '11-7', '11-7', '11-57', '11-57', '13', '13', '11-deep'])
    starts += 1
    if kind == '13':
        # ((4,1^12); 0) at 13; at 5 the twelve in one class and the four spread; 7 flat or built
        r13 = list(range(1, 13)) + [0] * 4
        r5 = [0] * 12 + [1, 2, 3, 4]
        mods = [5, 13]; comps = [r5, r13]
        if rng.random() < 0.6:
            mods.append(7)
            comps.append(rng.choice([[0] * 6 + [1, 2, 3, 4, 5, 6] + [0] * 4, [rng.randrange(2) for _ in range(16)], [0] * 16,
                                     [0] * 12 + [1, 2, 3, 4], list(range(1, 7)) + [0] * 10]))
    elif kind == '11-deep':
        # ((4,1^10); 2) or ((1^11); 5) at level 2 of 11; 5 at level 1
        mods = [5, 121]
        if rng.random() < 0.5:
            r11 = [11 * i for i in range(1, 11)] + [0] * 4 + [1, 1]
            r5 = [0] * 10 + [1, 2, 3, 4] + rng.choice([[0, 0], [1, 1], [2, 2], [0, 1]])
        else:
            r11 = [11 * i for i in range(0, 11)] + [1] * 5
            r5 = [0] * 11 + rng.choice([[0, 1, 2, 3, 4], [1, 1, 2, 3, 4]])
            if rng.random() < 0.5: r5 = [0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0] + [0, 1, 2, 3, 4]
        comps = [r5, r11]
    else:
        full = rng.choice([(6,) + (1,) * 10, (4, 3) + (1,) * 9])
        ns = full.count(1)
        r11 = list(range(1, ns + 1)) + [0] * full[0] + ([ns + 1] * full[1] if full[1] > 1 else [])
        if full[1] == 1:
            r11 = list(range(1, 11)) + [0] * 6
        mods = [11]; comps = [r11]
        e = kind.split('-')[1]
        if '5' in e:
            r5 = [0] * ns
            for r in [x for x in full if x > 1]:
                if r == 6: r5 += spread(rng.choice([[0, 3, 1, 1, 1], [2, 1, 1, 1, 1], [0, 1, 1, 1, 3]]))
                elif r == 4: r5 += spread([0, 1, 1, 1, 1])
                else: r5 += spread(rng.choice([[1, 2, 0, 0, 0], [3, 0, 0, 0, 0]]))
        else:
            pr = None
            fullg, R = rng.choice(A5)
            cls = list(range(5)); rng.shuffle(cls)
            r5 = [c for c, s in zip(cls, fullg[0]) for _ in range(s)]
            rng.shuffle(r5)
        mods.append(5); comps.append(r5)
        if '7' in e:
            if full[0] == 6:
                r7 = [0] * ns + [1, 2, 3, 4, 5, 6]
            else:
                r7 = [0] * ns + [rng.randrange(1, 7) for _ in range(16 - ns)]
            mods.append(7); comps.append(r7)
        elif rng.random() < 0.3:
            mods.append(7); comps.append([rng.randrange(2) for _ in range(16)])
    n = 1
    for q in mods: n *= q
    comps = [list(c) for c in comps]
    for step in range(40):
        if time.time() - t0 > secs: break
        new = [list(c) for c in comps]
        if step:
            k = rng.randrange(len(mods))
            i, j = rng.sample(range(16), 2)
            if new[k][i] == new[k][j]: continue
            if rng.random() < 0.8: new[k][i], new[k][j] = new[k][j], new[k][i]
            else: new[k][i] = new[k][j]
        B = [rlib.crt([c[i] for c in new], mods) for i in range(16)]
        info = run(B, n)
        if info is not None and (info['N11'] or info['N13']) and rng.random() < 0.7:
            comps = new
print('seed %d: %d starts, %d different multisets, %.0f seconds; with a failure: %d' % (seed, starts, count, time.time() - t0, fails))
for k, v in stat.items():
    print('  %s: %s' % (k, v))
print('false positives of the modular filter:', rlib.FALSEPOS[0])
