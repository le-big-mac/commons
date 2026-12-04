"""model.py -- the simplest reckoning of a creaking hinge, in the limit where a slip is short beside the wait before it.

A hinge pin is dragged round at the surface speed v(t).  The contact sticks; the twist of the parts stores a force that grows at the
rate K*v.  When the force reaches the strength of the stuck contact, F_s, the contact slips, the force falls to the sliding level
F_k, and the fall (the DROP, F_s - F_k) is what knocks on the door: one pulse of sound, of a size proportional to the drop.

    wait before the next slip   T = drop / (K * v)            so the rate of slips, the creak's pitch, is  K * v / drop
    distance slipped            d = drop / K                  (the same for every slip while the drop stays the same)

Three rules for the drop, which is what the study asks about:
    'fixed'   the drop is always the same (a fixed gap between static and sliding friction): the pitch follows the speed and every
              pulse is as large as every other
    'heal'    a stuck contact grows stronger with the logarithm of the time it has been stuck (Dieterich's healing):
              drop = D0 * (1 + B * ln(1 + T / T0)), solved together with the wait T
    'rough'   the strength changes from slip to slip by chance (log-normal about D0, with a memory from slip to slip), at whatever
              speed: a longer wait then means a larger drop

slips(v, sr, rule, ...) gives the times and sizes of the slips for a speed given sample by sample.  No sound is made here."""
import math
import numpy as np

def slips(v, sr, rule='fixed', K=1.0, D0=1.0, B=0.15, T0=1e-3, sigma=0.35, memory=0.9, seed=1, v_stop=None):
    """v: surface speed at each sample (any unit; K*v/D0 is then the rate of slips in Hz when the drop is D0).
    Returns (times in s, drops).  v_stop: a speed above which the contact slides steadily and nothing is heard."""
    rng = np.random.default_rng(seed); n = len(v); t_out = []; d_out = []
    force = 0.0; stuck = 0.0; z = 0.0
    def strength(stuck_for):
        if rule == 'fixed': return D0
        if rule == 'heal': return D0 * (1.0 + B * math.log(1.0 + stuck_for / T0))
        if rule == 'rough': return D0 * math.exp(sigma * z)
        raise ValueError(rule)
    for i in range(n):
        if v_stop is not None and v[i] >= v_stop: force = 0.0; stuck = 0.0; continue
        force += K * v[i] / sr; stuck += 1.0 / sr
        s = strength(stuck)
        if force >= s:
            t_out.append(i / sr); d_out.append(s); force -= s; stuck = 0.0          # (what the last sample overshot is kept, so that the rate comes out right on average)
            z = memory * z + math.sqrt(1 - memory ** 2) * rng.standard_normal()
    return np.array(t_out), np.array(d_out)

def rate_fixed(v, K=1.0, D0=1.0): return K * v / D0

def checks():
    sr = 44100; ok = []
    # 1. fixed drop, steady speed: the rate is K*v/D0 and every drop is D0 (to within one sample's worth of force)
    t, d = slips(np.full(sr, 200.0), sr, 'fixed'); ok.append(abs(len(t) - 200) <= 1 and np.allclose(d, 1.0))
    # 2. fixed drop: twice the speed, twice the rate, the same drops
    t2, d2 = slips(np.full(sr, 400.0), sr, 'fixed'); ok.append(abs(len(t2) - 400) <= 1 and abs(d2.mean() - d.mean()) < 0.01)
    # 3. healing: slower means larger drops (a longer wait heals more) and a rate below K*v/D0
    ta, da = slips(np.full(sr, 100.0), sr, 'heal'); tb, db = slips(np.full(sr, 800.0), sr, 'heal'); ok.append(da.mean() > db.mean() > 1.0 and len(tb) < 800)
    # 4. rough, steady speed: the drop is proportional to the wait before it (force grows at a steady rate)
    tr, dr = slips(np.full(2 * sr, 300.0), sr, 'rough'); w = np.diff(np.concatenate([[0], tr])); ok.append(np.corrcoef(np.log(w[1:]), np.log(dr[1:]))[0, 1] > 0.99)
    # 5. above the stopping speed nothing slips
    t5, d5 = slips(np.full(sr, 500.0), sr, 'fixed', v_stop=400.0); ok.append(len(t5) == 0)
    return ok
if __name__ == '__main__':
    ok = checks(); print('MODEL CHECKS: %d of %d hold (fixed rate, doubling, healing, rough, stopping speed)' % (sum(ok), len(ok)))
