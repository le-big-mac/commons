# Near the extremum: a fixed class of sixteen on Z_2835 (T16's best sixteen times 3; the class of sixteen of the brief's
# record), and two pairs of equal elements with residues modulo 35 and modulo 81 drawn at random (classes 1 and 2 mod 3).
# rf.analyse20 ASSERTS Proposition 1, Lemma I20 (a), (b), Lemma W20; reported: the largest Bad outside F_0.
# usage: rf_best.py seed seconds
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = np.random.default_rng(seed)
n = 2835
best16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]      # on Z_945 (T16, Theorem B16)
rec = [36, 36, 60, 60, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]      # the record's class
CL = {'three times the best sixteen': [(3 * c) % n for c in best16], "the record's class of sixteen": rec}

def crt2(a, m, b, nn):
    return (a + m * (((b - a) * pow(m, -1, nn)) % nn)) % (m * nn)

t0 = time.time(); out = {}
for name, C in CL.items():
    assert all(c % 3 == 0 for c in C)
    cnt = 0; top = (0, None); fails = 0; over = 0; seen = set(); tops = {}
    while time.time() - t0 < secs * (1 if name != list(CL)[0] else 0.5):
        x = crt2(1 + 3 * int(rng.integers(27)), 81, int(rng.integers(35)), 35)
        y = crt2(2 + 3 * int(rng.integers(27)), 81, int(rng.integers(35)), 35)
        if (x, y) in seen: continue
        seen.add((x, y))
        B = C + [x, x, y, y]
        try:
            r = rf.analyse20(B, n, rng)
        except AssertionError as ex:
            fails += 1; print('ASSERTION FAILED', ex, B, flush=True); continue
        cnt += 1
        if r['BAD'] > 34434: over += 1; print('MORE THAN 34434:', r['BAD'], B, flush=True)
        if r['BAD'] > top[0]: top = (r['BAD'], dict(B=B, S=r['S'], W=r['W'], XW=r['XW'], sC=r['sC'], NP=r['NP']))
        tops[r['BAD']] = tops.get(r['BAD'], 0) + 1
    best5 = sorted(tops.items(), reverse=True)[:5]
    print('%s: %d placements of two pairs counted; assertion failures %d; above 34434: %d; largest Bad outside F_0: %s; the five largest values (value, placements): %s' % (name, cnt, fails, over, top, best5), flush=True)
print('seconds', round(time.time() - t0))
