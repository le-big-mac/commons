# Which way of taking the reference nights is steadiest on ORDINARY nights? Tried before the October sheet is sealed,
# on the months in hand (April to June and September and November 2024; no file of October 2024 is on this machine).
# A night is ORDINARY if its largest Kp from 18 to 06 UTC is under 7 and it is not one of the two nights of May's storm.
# For each rule: the dark European meters' middle MEAN over the ordinary nights (how many nights, its spread, its
# largest), NORTH LESS SOUTH, the rank agreement of MEAN with latitude among the dark meters, and how the dark group's
# brightness goes with its infrared difference. May's storm night is printed beside (it has been seen and scored).
import sys, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
K = N2.kp_by_night(); STORM = (1591, 1592)
RULES = [('A: as sealed for May (UTC bin, 7 days either side, Moon below the horizon)', 0.0, dict()),
         ('B: the same, Moon 5 degrees down', -5.0, dict()),
         ('C: sidereal bin, 7 days either side, Moon 5 down', -5.0, dict(sidereal=True)),
         ('D: UTC bin, 10 days either side, Moon 5 down', -5.0, dict(before=10, after=10)),
         ('E: sidereal bin, 10 days either side, Moon 5 down', -5.0, dict(before=10, after=10, sidereal=True)),
         ('F: UTC bin, the 10 days BEFORE only, Moon 5 down', -5.0, dict(before=10, after=0)),
         ('G: sidereal bin, the 10 days BEFORE only, Moon 5 down', -5.0, dict(before=10, after=0, sidereal=True)),
         ('H: UTC bin, the 7 days BEFORE only, Moon 5 down', -5.0, dict(before=7, after=0)),
         ('I: sidereal bin, the 7 days BEFORE only, Moon 5 down', -5.0, dict(before=7, after=0, sidereal=True))]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for name, moon, rule in RULES:
    if only and name[0] not in only: continue
    print(name)
    for label, months in (('spring', ['2024-04', '2024-05', '2024-06']), ('autumn', ['2024-09', '2024-11'])):
        D, P = N2.load(months, moon=moon); R = N2.meter_nights(D, K, rule); F = N2.by_night(R, P)
        o = [n for n in F if K.get(n, 9) < 7 and n not in STORM]; g = lambda k: np.array([F[n][k] for n in o if np.isfinite(F[n][k])])
        d = g('DARK'); s = g('NLS'); rk = g('RANK'); dl = g('DLM'); both = [(F[n]['IRD'], F[n]['DARK']) for n in o if np.isfinite(F[n]['IRD']) and np.isfinite(F[n]['DARK'])]; b = np.array(both)
        c = np.polyfit(b[:, 0], b[:, 1], 1); res = b[:, 1] - np.polyval(c, b[:, 0])
        print(f'   {label}: meter-nights {len(R)}; ordinary nights with a DARK figure {len(d)}: sd {d.std():.3f}, {d.min():+.3f} to {d.max():+.3f}, second largest {np.sort(d)[-2]:+.3f}; DARK LESS MIDDLING ({len(dl)}) sd {dl.std():.3f}, largest {dl.max():+.3f}; NORTH LESS SOUTH ({len(s)}) sd {s.std():.3f}, largest {s.max():+.3f}; rank with latitude ({len(rk)}) middle {np.median(rk):+.2f}, largest {rk.max():+.2f}')
        print(f'      infrared: {len(b)} nights; agreement of DARK with the infrared difference {np.corrcoef(b[:, 0], b[:, 1])[0, 1]:+.2f}; slope {c[0]:+.4f} a degree; left over sd {res.std():.3f}, largest {res.max():+.3f}; the infrared difference from {b[:, 0].min():+.1f} to {b[:, 0].max():+.1f}')
        if label == 'spring':
            for n in STORM:
                if n in F: f = F[n]; print(f'      May storm night {n}: DARK {f["DARK"]:+.3f} ({f["nd"]}), DARK LESS MIDDLING {f["DLM"]:+.3f}, NORTH LESS SOUTH {f["NLS"]:+.3f}, rank {f["RANK"]:+.2f}, infrared {f["IRD"]:+.1f}, left over {f["DARK"] - np.polyval(c, f["IRD"]):+.3f}, CONTROL {f["CONTROL"]:+.3f} ({f["nc"]})')
