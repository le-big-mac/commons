# Referee, second look: the sentence on twenty-two elements in the remark in (A3):
# 11 at ((2^11); 0) at level 1, the classes not splitting at higher levels; signings bad at 11^a.
import sys, random
sys.path.insert(0, '.')
import rk_lib as L
rnd = random.Random(5)
for e in (2, 3):
    for trial in range(3):
        o = list(range(22)); rnd.shuffle(o); d1 = list(range(11)); rnd.shuffle(d1); B = [0] * 22
        for t in range(11):
            hi = rnd.randrange(11 ** (e - 1))
            for i in o[2 * t:2 * t + 2]: B[i] = d1[t] + 11 * hi
        live = L.live_levels(B, range(22), 11, e)
        res = [2 * L.bad_at(B, [(11, a)]).size for a in range(1, e + 1)]
        print('twenty-two elements on Z_%d, classes (2^11) modulo 11, not splitting above; live levels of 11: %s; signings bad at 11^a, a = 1..%d: %s' % (11 ** e, live, e, res))
        assert live == [1] and res == [2050] + [2048] * (e - 1)
print('ASSERTED: 2050 at 11 and 2048 = 2^11 at every 11^a, a >= 2 (a level that is not live)')
