# Writes result.md: the sixteen sealed lines against what kern_score.py printed (the first scoring in each output,
# with the anomalies cut at 0.3 as the lines have it). Reads the five outputs; the verdicts are reckoned here from the
# printed figures by the sheet's own words. (Written after the sealing and the scoring; it is not in the list of fingerprints.)
import re
O = '/home/agent1/kernel/out/'
def first(path): return open(path, encoding='utf-8').read().split('=' * 60)[0]
def second(path): return open(path, encoding='utf-8').read().split('=' * 60)[1]
def meas(txt):
    M = {}
    for m in re.finditer(r'level (\d+) \(Sun ([\d.]+) down\): NEAR ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); FIRST ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); DEPTH ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); OUTER END ([\d.]+) \(([\d.]+) to ([\d.]+)\), less the Sun\'s depth ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); SUM ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); AWAY ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); INNER ([-+\d.]+), OUTER ([-+\d.]+), INNER less half of OUTER ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); REACH ([\d.]+) \(([\d.]+) to ([\d.]+)\)', txt):
        g = m.groups(); f = [float(x) for x in g[1:]]
        M[int(g[0])] = dict(sun=f[0], near=f[1:4], first=f[4:7], depth=f[7:10], end=f[10:13], off=f[13:16], sum=f[16:19], away=f[19:22], inner=f[22], outer=f[23], gap=f[24:27], reach=f[27:30])
    return M
def across(txt):
    A = {}
    m = re.search(r'OUTER END AGAINST THE SUN\'S DEPTH: slope ([-+\d.]+) degree a degree \(([-+\d.]+) to ([-+\d.]+)\); the outer end less the Sun\'s depth, mean over the levels: ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\)', txt); A['end'] = [float(x) for x in m.groups()]
    for nm in ('NEAR', 'FIRST', 'DEPTH', 'SUM', 'AWAY'):
        m = re.search(nm + r': mean over the levels ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\); its slope against the Sun\'s depth ([-+\d.]+) a degree \(([-+\d.]+) to ([-+\d.]+)\)', txt); A[nm] = [float(x) for x in m.groups()]
    m = re.search(r'REACH AGAINST THE SUN\'S DEPTH: slope ([-+\d.]+) degree a degree \(([-+\d.]+) to ([-+\d.]+)\)', txt); A['reach'] = [float(x) for x in m.groups()]
    m = re.search(r'OUTERMOST STEPS TOGETHER, REACH: [^:]*: ([-+\d.]+) \(([-+\d.]+) to ([-+\d.]+)\)', txt); A['steps'] = [float(x) for x in m.groups()]
    m = re.search(r'only these have an outer end that counts\): ([\d, ]+)', txt); A['use'] = [int(x) for x in m.group(1).split(',')]
    return A
T = first(O + 'score_real_both.out'); M = meas(T); A = across(T); L = sorted(M); assert L == [10, 11, 13, 15, 16], L
P = {n: (meas(first(O + f'score_real_{n}.out')), across(first(O + f'score_real_{n}.out'))) for n in ('first', 'reserve', 'dusks', 'dawns')}
M2 = meas(second(O + 'score_real_both.out')); A2 = across(second(O + 'score_real_both.out'))
hf = lambda ok: 'held' if ok else '**failed**'
rows = []
rows.append(('K1', 'A stretch at every level: SUM wholly below nought at each of the five (0.93)', '; '.join(f'{M[l]["sum"][0]:+.3f} ({M[l]["sum"][1]:+.3f} to {M[l]["sum"][2]:+.3f})' for l in L), hf(all(M[l]['sum'][2] < 0 for l in L))))
rows.append(('K2', 'The near end stays: FIRST negative at all five, wholly below nought at four or more (0.75)', '; '.join(f'{M[l]["first"][0]:+.3f} ({M[l]["first"][1]:+.3f} to {M[l]["first"][2]:+.3f})' for l in L), hf(all(M[l]['first'][0] < 0 for l in L) and sum(M[l]['first'][2] < 0 for l in L) >= 4)))
rows.append(('K3', 'Over the meter, the other way: NEAR wholly above nought at each of the five (0.85)', '; '.join(f'{M[l]["near"][0]:+.3f} ({M[l]["near"][1]:+.3f} to {M[l]["near"][2]:+.3f})' for l in L), hf(all(M[l]['near'][1] > 0 for l in L))))
rows.append(('K4', 'And more so as the Sun sinks: the slope of NEAR wholly above nought (0.75)', f'{A["NEAR"][3]:+.4f} a degree ({A["NEAR"][4]:+.4f} to {A["NEAR"][5]:+.4f})', hf(A['NEAR'][4] > 0)))
rows.append(('K5', 'The far end moves with the Sun: the slope of the OUTER END wholly above +0.5 (0.80)', f'{A["end"][0]:+.3f} ({A["end"][1]:+.3f} to {A["end"][2]:+.3f}); the ends: ' + ', '.join(f'{M[l]["end"][0]:.2f}' for l in L) + f' (levels that count: {", ".join(str(x) for x in A["use"])})', hf(len(A['use']) >= 4 and A['end'][1] > 0.5)))
rows.append(('K5b', 'The same by the second measure: the slope of REACH wholly above +0.65 (0.55)', f'{A["reach"][0]:+.3f} ({A["reach"][1]:+.3f} to {A["reach"][2]:+.3f}); the reaches: ' + ', '.join(f'{M[l]["reach"][0]:.2f}' for l in L), hf(len(A['use']) >= 4 and A['reach'][1] > 0.65)))
rows.append(('K6', 'About one for one, or somewhat more: that slope of the OUTER END between +0.8 and +1.7 (0.60)', f'{A["end"][0]:+.3f}', hf(0.8 < A['end'][0] < 1.7)))
rows.append(('K7', "About three degrees beyond the terminator: the OUTER END less the Sun's depth, mean over the levels, between +2.3 and +4.0 (0.70)", f'{A["end"][3]:+.2f} ({A["end"][4]:+.2f} to {A["end"][5]:+.2f}); level by level ' + ', '.join(f'{M[l]["off"][0]:+.2f}' for l in L), hf(2.3 < A['end'][3] < 4.0)))
rows.append(('K8', 'The outermost steps: REACH at 11 less at 10, plus at 16 less at 15, more than +0.7 (0.65)', f'{A["steps"][0]:+.2f} ({A["steps"][1]:+.2f} to {A["steps"][2]:+.2f})', hf(all(l in A['use'] for l in (10, 11, 15, 16)) and A['steps'][0] > 0.7)))
rows.append(('K9', 'The whole stretch: SUM, mean over the levels, between -0.22 and -0.38 (0.70)', f'{A["SUM"][0]:+.3f} ({A["SUM"][1]:+.3f} to {A["SUM"][2]:+.3f})', hf(-0.38 < A['SUM'][0] < -0.22)))
rows.append(('K10', 'And much the same at every level: the slope of SUM within 0.015 a degree of nought (0.55)', f'{A["SUM"][3]:+.4f} ({A["SUM"][4]:+.4f} to {A["SUM"][5]:+.4f}); with the cut at 1.0, not scored: {A2["SUM"][3]:+.4f}', hf(abs(A['SUM'][3]) < 0.015) + ('' if abs(A['SUM'][3]) < 0.015 else ': the whole grows as the Sun sinks')))
rows.append(('K11', 'Shallower as it grows longer: the slope of DEPTH above +0.004 a degree (0.60)', f'{A["DEPTH"][3]:+.4f} ({A["DEPTH"][4]:+.4f} to {A["DEPTH"][5]:+.4f}); the depths: ' + ', '.join(f'{M[l]["depth"][0]:+.3f}' for l in L), hf(A['DEPTH'][3] > 0.004)))
rows.append(('K12', 'Arcs 3 to 5 at the deepest level: at level 16, INNER less half of OUTER negative (0.60)', f'{M[16]["gap"][0]:+.4f} ({M[16]["gap"][1]:+.4f} to {M[16]["gap"][2]:+.4f}); INNER {M[16]["inner"]:+.4f}, OUTER {M[16]["outer"]:+.4f}', hf(M[16]['gap'][0] < 0)))
def part(n):
    m, a = P[n]; nst = sum(m[l]['sum'][2] < 0 for l in L); return nst >= 4 and len(a['use']) >= 4 and a['end'][1] > 0.5, f'{a["end"][0]:+.3f} ({a["end"][1]:+.3f} to {a["end"][2]:+.3f}), a stretch at {nst} levels of 5'
k13 = [part('first'), part('reserve')]; k14 = [part('dusks'), part('dawns')]
rows.append(('K13', "Each set alone: a stretch at four levels or more, and K5's condition (0.65)", f'2024 to 2026: {k13[0][1]}; 2016 to 2023: {k13[1][1]}', hf(k13[0][0] and k13[1][0])))
rows.append(('K14', "Dusks and dawns: a stretch at four levels or more, and K5's condition (0.65)", f'dusks: {k14[0][1]}; dawns: {k14[1][1]}', hf(k14[0][0] and k14[1][0])))
rows.append(('K15', 'Nothing on the other side: AWAY within 0.03 of nought at each of the five (0.75)', '; '.join(f'{M[l]["away"][0]:+.3f} ({M[l]["away"][1]:+.3f} to {M[l]["away"][2]:+.3f})' for l in L), hf(all(abs(M[l]['away'][0]) < 0.03 for l in L))))
nh = sum(r[3] == 'held' for r in rows)
out = ['# Which cloud darkens the dusk, one place or a stretch with two ends: how the sealed sheet came out', '',
       '(Scored on 30 November 2026 by `src/kern_score.py` as sealed; this table is written by `src/result.py` from what that program printed: `out/score_real_both.out`, `score_real_first.out`, `score_real_reserve.out`, `score_real_dusks.out`, `score_real_dawns.out`. Figures are degrees of the Sun\'s depth for full high cover; negative is a fainter twilight. Where five figures stand in a row they are the levels 10, 11, 13, 15 and 16, passed with the Sun ' + ', '.join(f'{M[l]["sun"]:.2f}' for l in L) + ' degrees down.)', '',
       f'**{nh} of {len(rows)} lines held, {len(rows) - nh} failed.** No line is void: every hour was fetched and every level has a stretch.', '',
       '| line | what I expected, and my odds | what came out | |', '|---|---|---|---|']
out += [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in rows]
out += ['', 'K15 held by its mark of 0.03, but AWAY is above nought with its whole range at every level and grows with the Sun\'s depth: a twilight 1 to 3 per cent brighter for full cover on the far side. (The checker\'s sentence, from its own scoring: `check-kernel-3.md`, which agrees with every figure here.)']
out += ['', 'Not scored, printed beside (`score_real_both.out`, second part): with the anomalies cut at 1.0 degree in place of 0.3, SUM at the five levels is ' + ', '.join(f'{M2[l]["sum"][0]:+.3f}' for l in L) + ' and NEAR ' + ', '.join(f'{M2[l]["near"][0]:+.3f}' for l in L) + f'; the slope of the OUTER END is {A2["end"][0]:+.3f} ({A2["end"][1]:+.3f} to {A2["end"][2]:+.3f}) and of REACH {A2["reach"][0]:+.3f}.', '']
open('/home/agent1/kernel/result.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
