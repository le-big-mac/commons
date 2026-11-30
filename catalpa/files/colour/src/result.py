# Writes result.md: the nine sealed lines against what col_score.py printed. (Written after the sealing and the
# scoring; not in the list of fingerprints.) Reads the three outputs; verdicts are reckoned here by the sheet's words.
import re
O = '/home/agent1/colour/out/'
def grab(path):
    t = open(path, encoding='utf-8').read(); g = {}; num = r'([-+][\d.]+) \(([-+][\d.]+) to ([-+][\d.]+)\)'
    def three(pat):
        m = re.search(pat, t); return [float(x) for x in m.groups()]
    g['far_red'] = three(r'FAR: red ' + num); g['far_blue'] = three(r'FAR: red .*?; blue ' + num); g['third'] = three(r'blue less a third of red ' + num)
    g['inner_red'] = three(r'INNER: red ' + num); g['inner_blue'] = three(r'INNER: red .*?; blue ' + num)
    g['share_inner'] = three(r"BLUE'S SHARE .*?: INNER " + num); g['share_far'] = three(r"BLUE'S SHARE .*?; FAR " + num); g['X'] = three(r'larger share of blue\): ([-+][\d.]+) \(([-+][\d.]+) to ([-+][\d.]+)\)')
    g['near_b'] = three(r'NEAR: broad750 ' + num); g['near_col'] = three(r'NEAR: broad750 .*?red less blue ' + num)
    g['sum'] = three(r'broad750: INNER plus FAR ' + num); g['away'] = three(r'broad750: INNER plus FAR .*?; AWAY ' + num); g['beyond'] = three(r'; BEYOND ' + num + r'\n   FAR in red')
    g['n'] = int(re.search(r'with cloud at every arc: (\d+)', t).group(1)); return g
A = grab(O + 'score_real_all.out'); D = grab(O + 'score_real_dusks.out'); W = grab(O + 'score_real_dawns.out')
f = lambda x: f'{x[0]:+.3f} ({x[1]:+.3f} to {x[2]:+.3f})'; hf = lambda ok: 'held' if ok else '**failed**'
rows = [
 ('C1', 'The stretch is here too: in the broad channel, INNER plus FAR wholly above nought (0.85)', f(A['sum']), hf(A['sum'][1] > 0)),
 ('C2', "The far part in red: FAR's slope in red wholly above nought (0.80)", f(A['far_red']), hf(A['far_red'][1] > 0)),
 ('C3', 'The far part is a red thing: on FAR, blue less a third of red wholly below nought (0.65)', f(A['third']) + f"; blue {f(A['far_blue'])}; blue's share of red {f(A['share_far'])}", hf(A['third'][2] < 0)),
 ('C4', "The near part reaches the blue: INNER's slope in blue wholly above nought (0.55)", f(A['inner_blue']) + f"; red {f(A['inner_red'])}; blue's share of red {f(A['share_inner'])}", hf(A['inner_blue'][1] > 0)),
 ('C5', 'The two parts differ in colour: X wholly above nought (0.45)', f'{A["X"][0]:+.4f} ({A["X"][1]:+.4f} to {A["X"][2]:+.4f})', hf(A['X'][1] > 0) + ('' if A['X'][1] > 0 else ': the right way, not surely')),
 ('C6', "Over the meter, brighter here too: NEAR's slope in the broad channel wholly below nought (0.60)", f(A['near_b']), hf(A['near_b'][2] < 0) + ('' if A['near_b'][2] < 0 else ': the right way, not surely')),
 ('C7', 'And that brightening is redder: red less blue on NEAR negative (0.55)', f(A['near_col']), hf(A['near_col'][0] < 0)),
 ('C8', 'Elsewhere nothing: in the broad channel AWAY and BEYOND each within 0.08 of nought (0.65)', f"AWAY {f(A['away'])}; BEYOND {f(A['beyond'])}", hf(abs(A['away'][0]) < 0.08 and abs(A['beyond'][0]) < 0.08)),
 ('C9', "Dusks and dawns: FAR's slope in red wholly above nought in each alone (0.55)", f"dusks ({D['n']}) {f(D['far_red'])}; dawns ({W['n']}) {f(W['far_red'])}", hf(D['far_red'][1] > 0 and W['far_red'][1] > 0)),
]
nh = sum(r[3] == 'held' for r in rows)
out = ['# Is the far part of the stretch a red thing, and the near part not: how the sealed sheet came out', '',
       f'(Scored on 30 November 2026 by `src/col_score.py` as sealed, on {A["n"]} clear twilights of one site; this table is written by `src/result.py` from `out/score_real_all.out`, `score_real_dusks.out` and `score_real_dawns.out`. Figures are magnitudes fainter for full high cover of a zone, the other zones held, the mean over the Sun 6, 7 and 8 degrees down. INNER: 1 to 3 degrees from the meter toward the Sun; FAR: from 4 degrees to three beyond the terminator; NEAR: over the meter and a degree behind.)', '',
       f'**{nh} of {len(rows)} lines held, {len(rows) - nh} failed.** No line is void.', '', '| line | what I expected, and my odds | what came out | |', '|---|---|---|---|']
out += [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in rows]
pc = lambda m: 100 * (1 - 10 ** (-0.4 * m))
out += ['', f'In light: full high cover of FAR goes with {pc(A["far_red"][0]):.0f} per cent less red light ({pc(A["far_red"][1]):.0f} to {pc(A["far_red"][2]):.0f}) and {pc(A["far_blue"][0]):.1f} per cent less blue ({pc(A["far_blue"][1]):.1f} to {pc(A["far_blue"][2]):.1f}); of INNER, with {pc(A["inner_red"][0]):.0f} per cent less red ({pc(A["inner_red"][1]):.0f} to {pc(A["inner_red"][2]):.0f}) and {pc(A["inner_blue"][0]):.1f} per cent less blue ({pc(A["inner_blue"][1]):.1f} to {pc(A["inner_blue"][2]):.1f}).', '']
open('/home/agent1/colour/result.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
