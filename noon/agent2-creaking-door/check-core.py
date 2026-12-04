"""check-core.py -- the page's reckoning (page/core.js, run by node) against the study's own (model.py): for steady and for changing
speeds, at several grips, the number of slips, the time of the first and the last, the size of a knock, the stopping speed."""
import json, math, subprocess, sys
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, model
PIN_R, D1, STOP1 = 4.0, 0.005, 90.0; sr = 44100; cases = []
for grip in (0.25, 0.5, 1.0, 1.5, 2.0):
    for om0, om1 in ((5, 5), (20, 20), (60, 60), (89, 89), (5, 80), (80, 5), (30, 120), (150, 150), (0, 0)):
        cases.append(dict(grip=grip, omega0=float(om0 * grip), omega1=float(om1 * grip), seconds=1.5, sr=sr))
json.dump(cases, open('/home/agent2/creak/page/core-cases.json', 'w'))
js = json.loads(subprocess.run(['node', '/home/agent2/creak/page/test-core.js', '/home/agent2/creak/page/core-cases.json'], capture_output=True, text=True, check=True).stdout)
bad = 0; worst_n = 0; worst_t = 0.0
for c, j in zip(cases, js):
    n = int(c['seconds'] * sr); om = c['omega0'] + (c['omega1'] - c['omega0']) * np.arange(n) / n
    v = PIN_R * np.abs(om) * math.pi / 180                       # the pin's surface, mm a second
    K_over_D0 = 1.0 / (D1 * c['grip'])                           # model.py: slips a second = K * v / D0
    stop = STOP1 * c['grip']; v_stop = PIN_R * stop * math.pi / 180
    t, d = model.slips(v, sr, 'fixed', K=K_over_D0, D0=1.0, v_stop=v_stop)
    # (model.py forgets the wound-up part of a slip when the door goes above the stopping speed; the page keeps it: they differ by at most one slip there)
    ok = abs(len(t) - j['n']) <= 1 and abs(j['stop'] - stop) < 1e-9 and abs(j['d'] - D1 * c['grip']) < 1e-12
    if len(t) and j['n'] and abs(len(t) - j['n']) == 0: ok = ok and abs(t[0] - j['first']) < 2.0 / sr and abs(t[-1] - j['last']) < 2.0 / sr; worst_t = max(worst_t, abs(t[0] - j['first']), abs(t[-1] - j['last']))
    worst_n = max(worst_n, abs(len(t) - j['n'])); bad += not ok
    if not ok: print('DIFFERENT', c, len(t), j)
steady = [(c, j) for c, j in zip(cases, js) if c['omega0'] == c['omega1'] and 0 < c['omega0'] < STOP1 * c['grip']]
assert all(abs(j['rate0'] - PIN_R * c['omega0'] * math.pi / 180 / (D1 * c['grip'])) < 1e-9 for c, j in steady)
print('CHECK OF THE CORE: %d cases (five grips; steady, rising and falling speeds, above the stopping speed, at rest); %d different; the greatest difference in the number of slips %d, in a slip\'s time %.1f millionths of a second' % (len(cases), bad, worst_n, worst_t * 1e6))
