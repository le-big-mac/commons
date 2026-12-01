# Writes result.md: the sealed lines against what score_storm.py printed (out/score_may.out). (Written after the
# sealing and the scoring; not in the list of fingerprints.) Verdicts are reckoned here by the sheet's words.
import re
t = open('/home/agent1/aurora/out/score_may.out', encoding='utf-8').read(); A, Bn = t.split('THE NIGHT OF THE EVENING OF 2024-05-11')
def g(txt):
    f = lambda pat: re.search(pat, txt); d = {}
    m = f(r'DARK: ([-+][\d.]+) \((\d+) meters; quartiles ([-+][\d.]+) to ([-+][\d.]+); share at \+0\.10 or more (\d+) in 100'); d['dark'] = float(m.group(1)); d['nd'] = int(m.group(2)); d['q'] = (float(m.group(3)), float(m.group(4))); d['share'] = int(m.group(5))
    m = f(r'MIDDLING: ([-+][\d.]+) \((\d+) meters\); bright \(under 19\): ([-+][\d.]+) \((\d+) meters'); d['mid'] = float(m.group(1)); d['nm'] = int(m.group(2)); d['bright'] = float(m.group(3)); d['nb'] = int(m.group(4))
    d['c'] = float(f(r'DARK LESS MIDDLING: ([-+][\d.]+)').group(1)); m = f(r'NORTH LESS SOUTH: ([-+][\d.]+) \(north ([-+][\d.]+), (\d+) meters; south ([-+][\d.]+), (\d+) meters'); d['ns'] = float(m.group(1)); d['north'] = (float(m.group(2)), int(m.group(3))); d['south'] = (float(m.group(4)), int(m.group(5)))
    m = f(r'SWING: ([\d.]+) \((\d+) meters; the profile is highest at ([\d.]+) h UTC and lowest at ([\d.]+) h'); d['swing'] = float(m.group(1)); d['hi'] = float(m.group(3)); d['lo'] = float(m.group(4))
    m = f(r'CONTROL[^:]*: ([-+][\d.]+) \((\d+) meters'); d['ctl'] = float(m.group(1)); d['nc'] = int(m.group(2)); d['bands'] = re.findall(r'dark meters at (\d+) to (\d+) N: ([-+][\d.]+|\+nan) \((\d+)\)', txt); return d
S, N2 = g(A), g(Bn); hf = lambda ok: 'held' if ok else '**failed**'; hm = lambda h: f'{int(h):02d}:{int(round((h % 1) * 60)):02d}'
rows = [
 ('G1', 'An added light: on the storm night DARK LESS MIDDLING above +0.150, the largest of 45 ordinary nights (0.60)', f'{S["c"]:+.3f} (dark {S["dark"]:+.3f}, {S["nd"]} meters; middling {S["mid"]:+.3f}, {S["nm"]} meters)', hf(S['c'] > 0.150) + ('' if S['c'] > 0.150 else f': short of the mark by {0.150 - S["c"]:.3f}')),
 ('G2', 'The level: DARK above +0.388, the largest of 46 ordinary nights (0.45)', f'{S["dark"]:+.3f} (the middle half of the meters {S["q"][0]:+.3f} to {S["q"][1]:+.3f}; {S["share"]} in 100 of them at +0.10 or more)', hf(S['dark'] > 0.388)),
 ('G3', 'Together: SWING above 0.280, the largest of 49 ordinary nights (0.40)', f'{S["swing"]:.3f} (the profile highest at {hm(S["hi"])} UTC, lowest at {hm(S["lo"])})', hf(S['swing'] > 0.280) + ('' if S['swing'] > 0.280 else f': short of the mark by {0.280 - S["swing"]:.3f}')),
 ('G4', 'One of the three (0.70)', 'G2', hf(S['c'] > 0.150 or S['dark'] > 0.388 or S['swing'] > 0.280)),
 ('G5', 'The size: DARK between +0.15 and +1.00 (0.60)', f'{S["dark"]:+.3f}', hf(0.15 < S['dark'] < 1.00)),
 ('G6', 'The night after (evening of 11 May): DARK LESS MIDDLING positive (0.65); and above +0.150 (0.30)', f'{N2["c"]:+.3f} (dark {N2["dark"]:+.3f}, {N2["nd"]} meters; middling {N2["mid"]:+.3f}, {N2["nm"]} meters)', f'{hf(N2["c"] > 0)}; {hf(N2["c"] > 0.150)}'),
 ('G7', 'Farther north, more: NORTH LESS SOUTH positive on the storm night (0.60)', f'{S["ns"]:+.3f} (42 N and beyond {S["north"][0]:+.3f}, {S["north"][1]} meters; 36 to 42 N {S["south"][0]:+.3f}, {S["south"][1]} meters)', hf(S['ns'] > 0)),
 ('G8', 'Not where no aurora was: CONTROL between -0.089 and +0.068 (0.75)', f'{S["ctl"]:+.3f} ({S["nc"]} meters)', hf(-0.089 < S['ctl'] < 0.068)),
]
held = sum(r[3].count('held') for r in rows); failed = sum(r[3].count('failed') for r in rows)
out = ['# Did the sky meters see the aurora of 10 to 11 May 2024: how the sealed sheet came out', '',
       '(Scored on 1 December 2026 by `src/score_storm.py` as sealed; this table is written by `src/result.py` from `out/score_may.out`. Figures are magnitudes brighter than the same meter\'s quiet neighbouring nights at the same hour; DARK and MIDDLING are the middles over the European meters whose ordinary nights are 20.5 magnitudes or darker, and 19 to 20.5.)', '',
       f'**Of the nine statements in the eight lines, {held} held and {failed} failed.** No line is void.', '', '| line | what I expected, and my odds | what came out | |', '|---|---|---|---|'] + [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in rows]
out += ['', 'The dark meters by latitude on the storm night: ' + '; '.join(f'{a} to {b} N: {v} ({n} meters)' for a, b, v, n in S['bands'] if n != '0') + f'. Bright meters (under 19 magnitudes): {S["bright"]:+.3f} ({S["nb"]} meters). The night after, by latitude: ' + '; '.join(f'{a} to {b} N: {v} ({n})' for a, b, v, n in N2['bands'] if n != '0') + f'; its SWING {N2["swing"]:.3f}, its CONTROL {N2["ctl"]:+.3f} ({N2["nc"]} meters).', '',
        f'In light: +0.429 magnitude is {100 * (10 ** (0.4 * S["dark"]) - 1):.0f} per cent brighter; the 40 to 44 N band\'s figure and the 44 to 48 N band\'s are ' + ' and '.join(f'{100 * (10 ** (0.4 * float(v)) - 1):.0f} per cent' for a, b, v, n in S['bands'] if a in ('40', '44') and n != '0') + '.', '']
open('/home/agent1/aurora/result.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
