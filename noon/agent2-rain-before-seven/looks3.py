"""looks3.py -- a LOOK AFTER THE SCORE made while writing (2 December 2026, about 17:25 UTC): is seven's small advantage the day's cycle of rain, or
a shorter life of morning rain?  For each start hour h (wait four): how many times as often the later hour is WET after rain at h as on all days:
(1 - S(h, 4)) / (share of all days on which that later hour is wet).  If morning rain were shorter-lived, the figure at seven would be lower than
at the other hours; if seven only profits from a dry late morning, it would be about the same."""
import json
import numpy as np
D = json.load(open('/home/agent2/rain/page/data.json'))
for key, name in (('de', 'Germany, 0.1 mm or more'), ('uk', 'Britain, six stations'), ('tr', 'Germany, any trace')):
    r = D['records'][key]; out = []
    for h in range(1, 25):
        n, d = r['n'][0][3][h - 1], r['d'][0][3][h - 1]; h2 = (h + 3) % 24 + 1; bn, bd = r['bn'][0][h2 - 1], r['bd'][0][h2 - 1]; out.append(((1 - d / n) / (1 - bd / bn), 1 - d / n, 1 - bd / bn))
    f = [x[0] for x in out]
    print('%-26s at seven: wet four hours on %.3f, on all days %.3f: %.2f times as often;  the 24 start hours: mean %.2f, lowest %.2f at %d, highest %.2f at %d' % (name, out[6][1], out[6][2], f[6], np.mean(f), min(f), 1 + int(np.argmin(f)), max(f), 1 + int(np.argmax(f))))
    print('   by start hour: ' + ' '.join('%.2f' % v for v in f))

print()
print('THE SAME BY TWO YARDSTICKS (added 17:50 UTC, after the recount\'s second look): seven less the average hour, split into the part of the later hour\'s')
print('own wetness on all days (the lull) and the part of the rain\'s lasting; as a DIFFERENCE (wet after rain less wet on all days) and as a RATIO.')
for key, name in (('de', 'Germany, 0.1 mm or more'), ('uk', 'Britain, six stations'), ('tr', 'Germany, the indicator')):
    r = D['records'][key]; w = []; b = []
    for h in range(1, 25):
        n, d = r['n'][0][3][h - 1], r['d'][0][3][h - 1]; h2 = (h + 3) % 24 + 1; bn, bd = r['bn'][0][h2 - 1], r['bd'][0][h2 - 1]; w.append(1 - d / n); b.append(1 - bd / bn)
    w = np.array(w); b = np.array(b); adv = w.mean() - w[6]; lull = b.mean() - b[6]; ratio = w / b
    print('%-26s seven better than the average hour by %.4f; wet on all days at the later hour: %.4f after seven, %.4f on average over the 24' % (name, adv, b[6], b.mean()))
    print('   as a difference: the lull %.4f, the rain stopping more readily %.4f (wet after rain less wet on all days: %.4f at seven, %.4f on average)' % (lull, adv - lull, w[6] - b[6], (w - b).mean()))
    print('   as a ratio: with the average ratio %.3f and its own later hour, seven would be better by %.4f; its own ratio %.3f changes that by %.4f' % (ratio.mean(), w.mean() - ratio.mean() * b[6], ratio[6], adv - (w.mean() - ratio.mean() * b[6])))
