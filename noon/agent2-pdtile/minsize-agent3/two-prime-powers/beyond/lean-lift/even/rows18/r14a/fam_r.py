"""R14a, after the referees' reports: the third referee's family of placements, drawn at random (its reffam.py counts all classes of placements).
Nine pairs on Z_2835 = 81*5*7 with the 3-tree (14,2,2), (10,2,2), (6,2,2), (2,2,2) (residues modulo 81 of the nine pairs: 1, 2 for P, P';
3, 6, 9, 18, 0, 27, 54 for the seven pairs of C), the pairs dealt at random to the classes modulo 5 with sizes S5 and to the classes modulo 7
with sizes (4,4,2,2,2,2,2).  Exact counts (lib18.count).  ASSERTS: at most 8974 bad signings outside sum 0; at most 8966 if S5 is not (4,4,4,4,2)
(Remark R''); a placement with 8974 has P and P' filling one class of four modulo 5 and each of P, P' inside a class of four modulo 7 (Remark R'' (c)).
usage: fam_r.py SEED SECONDS S5      (S5 = 4,4,4,4,2 or 6,4,4,2,2 or ...)"""
import sys, time, random
from collections import Counter
import lib18
seed, secs, s5 = int(sys.argv[1]), float(sys.argv[2]), tuple(int(x) for x in sys.argv[3].split(',')); rng = random.Random(seed); n = 2835
R81 = [1, 2, 3, 6, 9, 18, 0, 27, 54]
def crt(r81, r5, r7):
    u81 = 35 * pow(35, -1, 81); u5 = 567 * pow(567, -1, 5); u7 = 405 * pow(405, -1, 7)
    return (u81 * r81 + u5 * r5 + u7 * r7) % n
lab5 = [c for c, sz in enumerate(s5) for _ in range(sz // 2)]; s7 = (4, 4, 2, 2, 2, 2, 2); lab7 = [c for c, sz in enumerate(s7) for _ in range(sz // 2)]
assert len(lab5) == 9 and len(lab7) == 9
t0 = time.time(); k = 0; hist = {}; seen = set()
while time.time() - t0 < secs:
    c5 = lab5[:]; rng.shuffle(c5); c7 = lab7[:]; rng.shuffle(c7)
    key = (tuple(c5), tuple(c7))
    if key in seen: continue
    seen.add(key)
    B = [x for i in range(9) for x in [crt(R81[i], c5[i], c7[i])] * 2]
    cnt = lib18.count(B, n) - 48620; k += 1
    a, b = s5[c5[0]], s5[c5[1]]
    if c5[0] == c5[1] and a == 4: kind5 = "P and P' fill a class of four"
    elif c5[0] == c5[1]: kind5 = "P and P' in one class of %d" % a
    elif a == 2 or b == 2: kind5 = "a pair is a class of two"
    else: kind5 = "P, P' inside two different classes"
    kind7 = "each pair inside a class of four mod 7" if s7[c7[0]] == 4 and s7[c7[1]] == 4 else "not so mod 7"
    hist.setdefault((kind5, kind7), Counter())[cnt] += 1
    assert cnt <= 8974, (B, cnt)
    if s5 != (4, 4, 4, 4, 2): assert cnt <= 8966, ('Remark R\'\'', B, cnt)
    if cnt == 8974: assert kind5 == "P and P' fill a class of four" and kind7 == "each pair inside a class of four mod 7", ('necessary conditions', B, cnt)
print('seed %d, classes modulo 5 %s: %d different placements counted, %.0f seconds; all assertions passed' % (seed, s5, k, time.time() - t0))
for key in sorted(hist): print('   %s; %s: counts outside sum 0 (count: placements) %s' % (key[0], key[1], sorted(hist[key].items(), reverse=True)))
