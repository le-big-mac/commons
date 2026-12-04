"""looks4.py -- looks after the referee's reading (not sealed): figures its report asks for, by my own program.
(a) the sources' median rates: in clumps?   (b) how far the rate moves WITHIN one unbroken stretch   (c) the median rate on the twelve
sources that both programs find clear, each by its own program   (d) how many clear sources as the cut of clearness moves
(e) how much of the set is exact digital silence   (f) is a clear source a COMB of lines or a single line: the share of a counted
frame's power that lies above 2.5 times its rate (the referee's test, on my frames)."""
import json, re, statistics, sys
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track, shape
S = json.load(open('/home/agent2/creak/set-esc.json')); M = json.load(open('/home/agent2/creak/measures-1.json')); med = statistics.median
clear = sorted((k for k, v in M.items() if v['seconds'] >= 0.3), key=lambda k: M[k]['rate']); rates = [round(M[k]['rate']) for k in clear]
gaps = sorted(((rates[i + 1] / rates[i], rates[i], rates[i + 1]) for i in range(len(rates) - 1)), reverse=True)
print('(a) MEDIAN RATES of the %d clear sources, in order: %s' % (len(rates), ' '.join(map(str, rates))))
print('    the widest gap between neighbours: from %d to %d (%.1f-fold); below it %d sources (from %d to %d), above it %d (from %d to %d); the median of the %d is %d' % (gaps[0][1], gaps[0][2], gaps[0][0], sum(r <= gaps[0][1] for r in rates), rates[0], gaps[0][1], sum(r >= gaps[0][2] for r in rates), gaps[0][2], rates[-1], len(rates), med(rates)))
spans = []; by = {}; silent = 0.0; total = 0.0; comb = {}
for s in S:
    shares = []
    for w in s['wavs']:
        sr, x = wavio.read(w); total += len(x) / sr; z = (x == 0); run = 0; i = 0
        # exact silence: runs of at least a tenth of a second of samples that are exactly nought
        d = np.diff(np.concatenate([[0], z.astype(int), [0]])); st = np.where(d == 1)[0]; en = np.where(d == -1)[0]; silent += sum((e - a) for a, e in zip(st, en) if e - a >= sr // 10) / sr
        fr = track.frames(x, sr); m = track.counted(fr)
        for stc in shape.stretches(fr, m):
            r = fr[stc, 1]; sp = float(np.percentile(r, 90) / np.percentile(r, 10)); spans.append(sp); by.setdefault(s['source'], []).append(sp)
        f = np.fft.rfftfreq(2048, 1 / sr); win = np.hanning(2048)
        for t, rate in fr[m][:, :2]:
            c = int(round(t * sr)); seg = x[c - 1024:c + 1024]
            if len(seg) == 2048: P = np.abs(np.fft.rfft(seg * win)) ** 2; band = f >= 100; shares.append(float(P[band & (f > 2.5 * rate)].sum() / max(P[band].sum(), 1e-20)))
    if s['source'] in clear and shares: comb[s['source']] = med(shares)
print('(b) WITHIN ONE UNBROKEN STRETCH (0.2 s or more; %d stretches of %d sources): the rate\'s 90th percentile over its 10th: median %.2f over stretches; median of the sources\' medians %.2f; the largest %.2f' % (len(spans), len(by), med(spans), med([med(v) for v in by.values()]), max(spans)))
CB = open('/home/agent2/creak/referee/blind-answers.md', encoding='utf-8').read(); ref = {m.group(1): (float(m.group(2)), None if m.group(3) == 'none' else float(m.group(3))) for m in re.finditer(r'^S (fs\d+) seconds ([\d.]+) rate (none|[\d.]+)', CB, re.M)}
shared = [k for k in clear if ref[k][0] >= 0.3]; print('(c) THE %d SOURCES both programs find clear: median rate by mine %d, by the referee\'s %d' % (len(shared), round(med(M[k]['rate'] for k in shared)), round(med(ref[k][1] for k in shared))))
L1 = open('/home/agent2/creak/looks1.out', encoding='utf-8').read(); cl = {n: int(v) for n, v in re.findall(r'(clearness 0\.\d) \(sealed 0\.5\)\s+clear sources\s+(\d+)', L1)}
print('(d) CLEAR SOURCES as the cut of clearness moves: %s; as sealed (0.5): %d' % (', '.join('%s: %d' % kv for kv in sorted(cl.items())), len(clear)))
print('(e) EXACT SILENCE in the set: %.1f s of %.0f s' % (silent, total))
c_yes = [k for k, v in comb.items() if v >= 0.2]; c_no = [k for k, v in comb.items() if v < 0.2]
print('(f) COMB OR SINGLE LINE: of the %d clear sources, %d have a fifth or more of a typical counted frame\'s power above 2.5 times its rate (a comb); %d have less (nearly one line): %s' % (len(comb), len(c_yes), len(c_no), ' '.join('%s %.2f' % (k, comb[k]) for k in sorted(c_no))))
print('    median rate of the %d combs: %d; of the %d single lines: %d' % (len(c_yes), round(med(M[k]['rate'] for k in c_yes)), len(c_no), round(med(M[k]['rate'] for k in c_no)) if c_no else 0))
