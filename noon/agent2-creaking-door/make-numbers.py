"""make-numbers.py -- every figure of the write-up and the page, read from the programs' outputs (never typed): numbers.json."""
import json, re, statistics
D = '/home/agent2/creak/'; rd = lambda f: open(D + f, encoding='utf-8').read(); N = {}
s1 = rd('score-1.out'); M = json.load(open(D + 'measures-1.json')); B = json.load(open(D + 'band-1.json'))
m = re.search(r'SOURCES (\d+); with 0.3 s or more counted: (\d+); with a rate: (\d+); with a span: (\d+); with a slope: (\d+)', s1); N['sources'], N['clear'], N['with_rate'], N['with_span'], N['with_slope'] = map(int, m.groups())
m = re.search(r'MEDIANS over sources: rate (\d+) Hz; span ([\d.]+); slope (-?[\d.]+); smooth ([\d.]+)', s1); N['rate'], N['span'], N['slope'], N['smooth'] = int(m.group(1)), m.group(2), m.group(3), m.group(4)
m = re.search(r'STRETCHES (\d+): humps (\d+), cups (\d+), neither (\d+); median ends (-?[\d.]+); sources with more humps than cups (\d+), with more cups than humps (\d+)', s1)
N['stretches'], N['humps'], N['cups'], N['neither'], N['src_humps'], N['src_cups'] = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(6)), int(m.group(7))
m = re.search(r'SLOPES: positive (\d+), negative (\d+)', s1); N['pos'], N['neg'] = int(m.group(1)), int(m.group(2))
m = re.search(r'ENDS: below the middle (\d+), above (\d+)', s1); N['ends_below'], N['ends_above'] = int(m.group(1)), int(m.group(2))
N['score1'] = re.search(r'^SCORE: (.*)$', s1, re.M).group(1)
rates = sorted(v['rate'] for v in M.values() if v['rate']); N['rate_lo'], N['rate_hi'] = round(rates[0]), round(rates[-1]); assert N['with_rate'] == len(rates)
N['pieces'] = sum(v['takes'] for v in M.values()); N['none_counted'] = sum(1 for v in M.values() if v['counted'] == 0)
big = max(M.items(), key=lambda kv: len(kv[1]['stretches'])); N['big_takes'], N['big_stretches'], N['big_seconds'] = big[1]['takes'], len(big[1]['stretches']), '%.1f' % big[1]['seconds']; assert big[0] == 'fs51805'
t1 = rd('score-1.tally.out'); m = re.search(r'TALLY: (\d+) lines on the sheet; (\d+) held \(([^)]*)\), (\d+) failed \(([^)]*)\), (\d+) void; the mean odds said ([\d.]+) of the \d+ scored; Brier ([\d.]+)', t1)
N['t1_lines'], N['t1_held'], N['t1_held_list'], N['t1_failed'], N['t1_failed_list'], N['t1_odds'], N['t1_brier'] = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4)), m.group(5), m.group(7), m.group(8)
t2 = rd('score-2.tally.out'); m = re.search(r'TALLY of the addendum: (\d+) lines; (\d+) held \(([^)]*)\), (\d+) failed \(([^)]*)\), 0 void; the mean odds said ([\d.]+); Brier ([\d.]+)', t2)
N['t2_lines'], N['t2_held'], N['t2_failed'], N['t2_failed_list'], N['t2_odds'], N['t2_brier'] = int(m.group(1)), int(m.group(2)), int(m.group(4)), m.group(5), m.group(6), m.group(7)
N['all_lines'], N['all_held'] = N['t1_lines'] + N['t2_lines'], N['t1_held'] + N['t2_held']
# the looks after the first score
L1 = rd('looks1.out')
def row(name):
    m = re.search(re.escape(name) + r'\s+clear sources\s+(\d+)\s+rate\s+(\d+)\s+span\s+([\d.]+) \| slopes\s+(\d+): \+(\d+) -(\d+) median\s+([-+][\d.]+) \| stretches\s+(\d+): humps\s+(\d+) cups\s+(\d+); ends below\s+(\d+) above\s+(\d+); sources (\d+) to (\d+) \| within stretches\s+(\d+): \+(\d+) -(\d+) median\s+([-+][\d.]+)', L1); assert m, name
    return m.groups()
r = row('as sealed'); N['within_n'], N['within_pos'], N['within_neg'], N['within_med'] = int(r[14]), int(r[15]), int(r[16]), r[17]
r = row('without the largest source'); N['wo_pos'], N['wo_neg'], N['wo_slope'], N['wo_humps'], N['wo_cups'], N['wo_below'], N['wo_above'] = int(r[4]), int(r[5]), r[6], int(r[8]), int(r[9]), int(r[10]), int(r[11])
names = [l.split(' clear sources')[0].strip() for l in L1.split('\n') if ' clear sources' in l]; rows = [row(n) for n in names]
N['looks1_rows'] = len(rows); N['looks1_neg_lo'], N['looks1_neg_hi'] = min(int(r[5]) for r in rows), max(int(r[5]) for r in rows); N['looks1_pos_lo'], N['looks1_pos_hi'] = min(int(r[4]) for r in rows), max(int(r[4]) for r in rows)
N['looks1_slope_lo'], N['looks1_slope_hi'] = '%+.2f' % min(float(r[6]) for r in rows), '%+.2f' % max(float(r[6]) for r in rows)
assert all(int(r[5]) > int(r[4]) for r in rows)                                    # negative slopes outnumber positive ones in every row
hc = [(int(r[8]), int(r[9])) for r in rows]; N['looks1_twice'] = sum(1 for h, c in hc if h >= 2 * c); N['looks1_even'] = [n for n, (h, c) in zip(names, hc) if h == c][0].split(' (')[0]
be = [(int(r[10]), int(r[11])) for r in rows]; N['looks1_ends_3to2'] = sum(1 for b, a in be if 2 * b >= 3 * a); assert N['looks1_ends_3to2'] == 0
m = re.search(r'SOURCES with such a stretch: (\d+); their median within-stretch slopes: positive (\d+), negative (\d+); the median of those medians ([-+][\d.]+)', L1); N['within_src'], N['within_src_pos'], N['within_src_neg'], N['within_src_med'] = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
# the addendum
s2 = rd('score-2.out'); m = re.search(r'BAND SLOPES of (\d+) sources \(of (\d+)\): (.*)', s2); N['band_n'] = int(m.group(1)); vals = [float(x) for x in re.findall(r'fs\d+ ([-+][\d.]+)', m.group(3))]; assert len(vals) == N['band_n']
N['band_list'] = ', '.join('%+.2f' % v for v in sorted(vals, reverse=True)); N['band_med'] = '%+.2f' % statistics.median(vals); N['band_above'] = sum(v > 0.5 for v in vals); N['band_below'] = sum(v < 0.5 for v in vals)
N['band_neg'] = sum(v < 0 for v in vals); N['band_neg_list'] = ' and '.join('%.2f' % v for v in sorted((v for v in vals if v < 0), reverse=True)); N['band_pos_lo'], N['band_pos_hi'] = '%+.2f' % min(v for v in vals if v > 0), '%+.2f' % max(vals)
N['score2'] = re.search(r'^SCORE \(addendum\): (.*)$', s2, re.M).group(1)
L2 = rd('looks2.out')
def row2(name):
    m = re.search(re.escape(name) + r'\s+sources\s+(\d+): above \+0\.5 (\d+), below (\d+); above 0 (\d+), below (\d+); median\s+([-+][\d.]+)', L2); assert m, name; return m.groups()
r = row2("the WHOLE frame's loudness on the same frames"); N['same_frames_med'], N['same_frames_pos'], N['same_frames_neg'] = r[5], int(r[3]), int(r[4])
r = row2('rate up to 1000 (four lines or more)'); N['r1000_n'], N['r1000_med'] = int(r[0]), r[5]
dense = [row2(n) for n in ('band 2-6 kHz, rate up to 600, 10 dB (sealed)', 'band 1-4 kHz', 'band 3-8 kHz', 'band 4-10 kHz', 'rate up to 400', '6 dB over the hiss', '15 dB over the hiss')]
N['looks2_rows'] = len(dense); N['looks2_med_lo'], N['looks2_med_hi'] = '%+.2f' % min(float(r[5]) for r in dense), '%+.2f' % max(float(r[5]) for r in dense); assert all(int(r[4]) == 2 for r in dense); N['looks2_pos'] = sorted({int(r[3]) for r in dense})
m = re.search(r'COUNTED: ([\d.]+) s of clear frames in all, of (\d+) s of recordings; about (\d+) slips', L2); N['clear_seconds'], N['all_seconds'], N['slips'] = m.group(1), int(m.group(2)), round(int(m.group(3)), -2)
m = re.search(r'LONGEST stretch: ([\d.]+) s', L2); N['longest'] = m.group(1)
# the rulers
R1 = rd('ruler-1.out'); w = re.findall(r'WORLD (\w).*?MEDIANS over sources: rate \d+ Hz; span [\d.]+; slope (-?[\d.]+);.*?STRETCHES \d+: humps (\d+), cups (\d+)', R1, re.S); assert [x[0] for x in w] == list('ABCD')
for k, sl, h, c in w: N['w%s_slope' % k], N['w%s_humps' % k], N['w%s_cups' % k] = '%+.2f' % float(sl), int(h), int(c)
R2 = rd('ruler-2.out'); w2 = re.findall(r'WORLD (\w)\n.*?median ([-+][\d.]+)', R2, re.S); assert [x[0] for x in w2] == list('ABCD')
for k, v in w2: N['w%s_band' % k] = v
m = re.search(r'DEVELOPMENT SET\nBAND SLOPES of 2 sources \(of 4\): gravity ([-+][\d.]+) hinge ([-+][\d.]+)', R2); N['dev_band'] = '%s and %s' % (m.group(1), m.group(2))
T = rd('try-synth.out'); kinds = []
for l in T.strip().split('\n'):
    v = [(int(a), int(b)) for a, b in re.findall(r'n\s+(\d+) right\s+(\d+)%', l)]; n = sum(a for a, b in v)
    if n >= 100: kinds.append((n, sum(a * b for a, b in v) / n))
N['synth_kinds'] = len(kinds); N['synth_lo'], N['synth_hi'] = round(min(r for n, r in kinds)), round(max(r for n, r in kinds)); N['synth_all'] = round(sum(n * r for n, r in kinds) / sum(n for n, r in kinds)); N['synth_uncounted'] = len(T.strip().split('\n')) - len(kinds)
L3 = rd('looks3.out'); m = re.search(r"KNOCKS with a wait under half a second: (\d+); a knock's size goes as \(wait\)\^q with q = ([-+][\d.]+) \(resampling the knocks: ([-+][\d.]+) to ([-+][\d.]+)\); correlation of the logarithms ([-+][\d.]+)", L3)
N['knocks'], N['knock_q'], N['knock_lo'], N['knock_hi'], N['knock_r'] = int(m.group(1)), m.group(2), m.group(3), m.group(4), m.group(5)
kk = re.findall(r'(\d+) knocks; waits from (\d+) to (\d+) ms, median (\d+) ms \((\d+) a second\)', L3); assert len(kk) == 2; N['knock_rate_lo'], N['knock_rate_hi'] = min(int(k[4]) for k in kk), max(int(k[4]) for k in kk)
CB = rd('referee/compare-blind.out')
m = re.search(r"CLEAR SOURCES \(0.3 s or more\): mine (\d+), the referee's (\d+), the same sources (\d+)", CB); N['cb_clear_mine'], N['cb_clear_ref'], N['cb_clear_same'] = map(int, m.groups()); assert N['cb_clear_mine'] == N['clear']
m = re.search(r'RATES of those (\d+): within ten per cent of each other in (\d+), within a quarter in (\d+); the greatest ratio ([\d.]+)', CB); N['cb_rates_10'], N['cb_rates_25'], N['cb_rates_worst'] = int(m.group(2)), int(m.group(3)), m.group(4)
m = re.search(r"MEDIAN RATE over sources: mine (\d+), the referee's (\d+); MEDIAN SPAN: mine ([\d.]+), the referee's ([\d.]+)", CB); N['cb_rate_ref'], N['cb_span_ref'] = int(m.group(2)), m.group(4); assert int(m.group(1)) == N['rate']
m = re.search(r"BAND SLOPES: mine (\d+) sources \(above \+0.5: (\d+), median ([-+][\d.]+)\); the referee's (\d+) \(above \+0.5: (\d+), median ([-+][\d.]+)\)", CB); N['cb_band_n'], N['cb_band_above'], N['cb_band_med'] = int(m.group(4)), int(m.group(5)), m.group(6); assert (int(m.group(1)), int(m.group(2)), m.group(3)) == (N['band_n'], N['band_above'], N['band_med'])
m = re.search(r'sources that both of us give a band slope: (\d+) \([^)]*\); of the same sign in (\d+) \([^)]*\); of opposite sign in (\d+)', CB); N['cb_band_common'], N['cb_band_same'], N['cb_band_opp'] = map(int, m.groups())
m = re.search(r"WHOLE-SOUND SLOPES: mine \d+ sources \(positive \d+, negative \d+, median [-+][\d.]+\); the referee's (\d+) \(positive (\d+), negative (\d+), median ([-+][\d.]+)\); both give one for (\d+), of the same sign in (\d+)", CB); N['cb_whole_n'], N['cb_whole_pos'], N['cb_whole_neg'], N['cb_whole_med'], N['cb_whole_common'], N['cb_whole_same'] = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4), int(m.group(5)), int(m.group(6))
L4 = rd('looks4.out')
m = re.search(r'the widest gap between neighbours: from (\d+) to (\d+) \(([\d.]+)-fold\); below it (\d+) sources \(from (\d+) to (\d+)\), above it (\d+) \(from (\d+) to (\d+)\); the median of the (\d+) is (\d+)', L4)
N['gap_fold'], N['lo_n'], N['lo_from'], N['lo_to'], N['hi_n'], N['hi_from'], N['hi_to'], N['med_clear'] = m.group(3), int(m.group(4)), int(m.group(5)), int(m.group(6)), int(m.group(7)), int(m.group(8)), int(m.group(9)), int(m.group(11)); assert int(m.group(10)) == N['clear']
m = re.search(r"\(b\) WITHIN ONE UNBROKEN STRETCH \(0.2 s or more; (\d+) stretches of (\d+) sources\): the rate's 90th percentile over its 10th: median ([\d.]+) over stretches; median of the sources' medians ([\d.]+); the largest ([\d.]+)", L4); N['ws_stretches'], N['ws_sources'], N['ws_by_stretch'], N['ws_by_source'] = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
m = re.search(r"\(c\) THE (\d+) SOURCES both programs find clear: median rate by mine (\d+), by the referee's (\d+)", L4); N['shared_n'], N['shared_mine'], N['shared_ref'] = map(int, m.groups()); assert N['shared_n'] == N['cb_clear_same']
m = re.search(r'clearness 0\.4: (\d+), clearness 0\.6: (\d+); as sealed', L4); N['clear_04'], N['clear_06'] = int(m.group(1)), int(m.group(2))
m = re.search(r'\(e\) EXACT SILENCE in the set: ([\d.]+) s of (\d+) s', L4); N['silence'] = m.group(1)
m = re.search(r"of the (\d+) clear sources, (\d+) have a fifth or more .*?; (\d+) have less", L4); N['combs'], N['single'] = int(m.group(2)), int(m.group(3))
m = re.search(r'median rate of the \d+ combs: (\d+); of the \d+ single lines: (\d+)', L4); N['comb_rate'], N['single_rate'] = int(m.group(1)), int(m.group(2))
U = rd('uploaders.out')
m = re.search(r'UPLOADERS: (\d+) different among the (\d+) sources', U); N['uploaders'] = int(m.group(1))
m = re.search(r"TITLES, by my reading: a door or a cupboard's door (\d+) \(and (\d+) more by an abbreviation\); other creaking wood (\d+); unsaid (\d+)", U); N['t_door'], N['t_doorq'], N['t_other'], N['t_unsaid'] = map(int, m.groups()); N['t_doors'] = N['t_door'] + N['t_doorq']
m = re.search(r'doors (\d+) of (\d+) \(with the abbreviated ones (\d+) of (\d+)\); other creaking wood (\d+) of (\d+); unsaid (\d+) of (\d+)', U); N['c_door'], N['c_doors'], N['c_other'] = int(m.group(1)), int(m.group(3)), int(m.group(5)); assert int(m.group(4)) == N['t_doors'] and int(m.group(6)) == N['t_other']
m = re.search(r'DOORS by uploader: (\d+) uploaders for (\d+) recordings', U); N['door_uploaders'] = int(m.group(1))
RR = rd('referee/reading-report.md'); m = re.search(r'Span within unbroken runs of 0\.2 s or more \| ([\d.]+) \|', RR); N['ref_within'] = m.group(1); assert 'Q2 is 14 at 0.60 and 11 at 0.80' in rd('referee/blind-answers.md'); N['ref_items'] = len(re.findall(r'^\*\*S\d+\.\*\*', RR, re.M))
m = re.search(r'the rate at the marked moment: (\d+) a second', rd('real-creak.out')); N['real_rate'] = int(round(int(m.group(1)), -1))
json.dump(N, open(D + 'numbers.json', 'w'), indent=1); print('%d figures' % len(N))
