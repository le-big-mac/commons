# Third look: multisets of the row (16,2,2) on Z_2835 with other structures of 5, counted from the definition (rc.py: every signing, every divisor),
# held against the lines of Corollary R20-T's table.  The ten pairs of the brief's record keep their residues modulo 81 and modulo 7
# and are dealt again to the classes modulo 5 with the given sizes.   usage: t_row.py SEED SECONDS LIST [LIST ...]   (LIST like 6-4-4-4-2)
import sys, time, random
import rc
REC = [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598]; n = 2835
LINE = {(4, 4, 4, 4, 4): 34434, (6, 4, 4, 4, 2): 34376, (6, 6, 4, 2, 2): 34256, (8, 4, 4, 2, 2): 34248, (8, 6, 2, 2, 2): 34136, (10, 4, 2, 2, 2): 34232, (12, 2, 2, 2, 2): 34170}
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
lists = [tuple(int(x) for x in a.split('-')) for a in sys.argv[3:]]
def split3(B):
    for j in range(1, 5):
        c = sorted([sum(1 for b in B if b % 3**j == r) for r in set(b % 3**j for b in B)], reverse=True)
        if len(c) > 1: return tuple(c)
def count(B):
    return rc.total_bad(B, n) - 184756
B0 = sorted(REC + REC)
v = count(B0); print("the brief's record:", v, "outside sum 0; 3-split", split3(B0), flush=True); assert v == 34434 and split3(B0) == (16, 2, 2)
best = {s: (-1, None) for s in lists}; cnt = {s: 0 for s in lists}
while time.time() - t0 < secs:
    for s in lists:
        cls = [c for c, sz in enumerate(s) for _ in range(sz // 2)]
        cls += [rng.randrange(5)] * 0
        rng.shuffle(cls)
        assert len(cls) == 10
        B = []
        for p, c in zip(REC, cls):
            b = rc.crt([p % 81, p % 7, c], [81, 7, 5]); B += [b, b]
        assert split3(B) == (16, 2, 2)
        sz5 = tuple(sorted([sum(1 for b in B if b % 5 == r) for r in range(5)], reverse=True))
        v = count(B); cnt[s] += 1
        line = LINE.get(tuple(x for x in sz5), 34404) if 0 not in sz5 else 34404
        assert v <= line, ("ABOVE THE LINE OF THE TABLE", s, B, v, line)
        assert v <= 34434, ("ABOVE 34434", B, v)
        if v > best[s][0]: best[s] = (v, sorted(B)); print(s, "new largest", v, "of line", line, sorted(B), flush=True)
        if time.time() - t0 > secs: break
for s in lists: print("classes modulo 5", s, ":", cnt[s], "multisets counted; largest outside sum 0:", best[s][0], "; line of the table:", LINE.get(s, 34404), "; multiset:", best[s][1])
print("seconds", round(time.time() - t0))
