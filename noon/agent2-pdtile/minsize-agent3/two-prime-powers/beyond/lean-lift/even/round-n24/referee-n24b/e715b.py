# Referee n24b: Lemma N24 (e) on a modulus prime to 7 with 13: Z_715 = Z_(5*11*13); asserted: a <= 8, N' <= 28880.
import random, sys
import cntb, buildb
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 61)
n = 0; ma = 0; mN = 0; hist = {}
for trial in range(500):
    lst = rng.choice(buildb.HEAVY[:5]) if rng.random() < 0.6 else rng.choice(buildb.HEAVY)
    r5 = buildb.classes(lst, 5, rng)
    mode = trial % 5
    if mode == 0:      # the kind 13 with cofactor 11: ((12,1^12); 0) at 13, the single elements in one class modulo 11
        r13 = [0] * 12 + list(range(1, 13))
        r11 = ([0, 0] + list(range(1, 11)) if rng.random() < 0.5 else [1, 1, 1] + list(range(2, 11))) + [0] * 12
        perm = list(range(24)); rng.shuffle(perm)
        r13 = [r13[j] for j in perm]; r11 = [r11[j] for j in perm]
    elif mode == 1:    # (4,2^10) at 11 with a full group with single elements at 13
        r11 = buildb.classes(buildb.R11, 11, rng)
        r13 = buildb.classes(rng.choice([(12,) + (1,) * 12, (10, 3) + (1,) * 11, (7, 6) + (1,) * 11]), 13, rng)
    elif mode == 2:    # ((10,3,1^11); 0) at 13 with the single elements in one class modulo 11
        r13 = [0] * 10 + [1] * 3 + list(range(2, 13))
        r11 = list(range(1, 11)) + [0, 0, 0] + [0] * 11
        perm = list(range(24)); rng.shuffle(perm)
        r13 = [r13[j] for j in perm]; r11 = [r11[j] for j in perm]
    elif mode == 3:    # the forms (E2) at 11 cannot be laid on one level: few classes at both
        r11 = [rng.randrange(rng.choice([2, 3, 11])) for _ in range(24)]
        r13 = [rng.randrange(rng.choice([1, 2, 13])) for _ in range(24)]
    else:
        r11 = buildb.classes(rng.choice([buildb.R11, (3, 3) + (2,) * 9, (14,) + (1,) * 10]), 11, rng)
        r13 = [rng.randrange(rng.choice([1, 2])) for _ in range(24)]
    B, N = buildb.combine([r5, r11, r13], [5, 11, 13])
    r = cntb.analyse(B, N)
    assert r['a'] <= 8 and r['Nprime'] <= 28880, (B, r['a'], r['Nprime'])
    n += 1; ma = max(ma, r['a']); mN = max(mN, r['Nprime']); hist[r['a']] = hist.get(r['a'], 0) + 1
print('Z_715:', n, 'multisets (a heavy list at 5; the kinds 11 and 13 laid for it); asserted a <= 8 and N′ <= 28880; largest a', ma, 'largest N′', mN, '; values of a met:', dict(sorted(hist.items())), ': no assertion failed')
