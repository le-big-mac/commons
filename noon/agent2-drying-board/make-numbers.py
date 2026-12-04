"""make-numbers.py PAPER.txt -- every figure that the page and the write-up state, in numbers.json, each made here from the programs
(warp.py, tables.py) or typed here ONCE with the place it was read from.  The page's own changing figures come from page/core.js,
which check-core.py holds against warp.py."""
import json, math, statistics, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables
N = {}
F, Q, worst, off = tables.xiang(sys.argv[1]); sr, st = tables.OAK
# the oak of the page's first picture: the Wood Handbook's averages, and the board as the page opens (200 by 25 mm, its middle 60 mm above the centre)
N['oak_r'], N['oak_t'] = sr, st
r8, t8 = warp.fractions(sr, st, 30, 8); k8 = (1 - t8) / (1 - r8)
N['fan_pct_oak_8'] = '%.1f' % (100 * (1 - k8)); N['gap_oak_8'] = '%.1f' % (360 * (1 - k8))
assert abs(100 * (1 - k8) - 5) < 0.05; N['fan_whole_oak_8'] = 5        # 'five in 100' on the page's open part: the figure to one place is 5.0
m = warp.measures(200, 25, 0, 60, r8, t8)
def across(W, T, cx, cy, r, t):
    d = warp.dried(W, T, cx, cy, r, t, n_wide=201); return sum(warp.dist(a_, b_) for a_, b_ in zip(d['bottom'], d['top'])) / 201
N['open_hollow'] = '%.1f' % m['cup_top_chord']; N['open_narrower'] = '%.1f' % (200 - m['width']); N['open_thinner'] = '%.1f' % (25 - across(200, 25, 0, 60, r8, t8))
N['open_thinner_edges'] = '%.1f' % (25 - m['thickness']); _d = warp.dried(200, 25, 0, 60, r8, t8, n_wide=201); N['open_thinner_middle'] = '%.1f' % (25 - warp.dist(_d['bottom'][100], _d['top'][100]))
q = warp.measures(200, 25, 110, 0, r8, t8); N['quarter_narrower'] = '%.1f' % (200 - q['width']); N['quarter_share'] = round((200 - q['width']) / (200 - m['width']), 2)
far = warp.measures(200, 25, 0, 120, r8, t8); N['far_hollow'] = '%.1f' % far['cup_top_chord']
wal = warp.fractions(5.5, 7.8, 30, 8); N['gap_walnut_8'] = '%.1f' % (360 * (1 - (1 - wal[1]) / (1 - wal[0])))
# Mitchell (2016), Table 2: his printed figures and mine (inches)
r7, t7 = warp.fractions(sr, st, 30, 7)
for b in tables.MITCHELL:
    mm = warp.measures(b['W'], b['T'], b['cx'], b['cy'], r7, t7); key = 'flat' if b['name'] == 'flat-sawn' else 'bastard'
    # his thickness is not the mean of the two sides (the papers' rule for real boards) but the mean distance between the two wide
    # faces at ELEVEN stations across the width, both ends and nine between: the referee fitted such a reading to the table's
    # percentage rows, and the spreadsheet's own formula, read later the same day (sheet-formulas.out), is that.  (The percentages
    # are asked to within 0.015: the sheet's own coordinates are a hair off round numbers.)
    d11 = warp.dried(b['W'], b['T'], b['cx'], b['cy'], r7, t7, n_wide=11); across = sum(warp.dist(p_, q_) for p_, q_ in zip(d11['bottom'], d11['top'])) / 11
    assert abs(100 * (b['T'] - across) / b['T'] - b['thickness_pct']) < 0.015 and abs(100 * (b['W'] - mm['width']) / b['W'] - b['width_pct']) < 0.006, (key, across, mm['width'])
    N['mine_%s_thickness_sides' % key] = '%.4f' % mm['thickness']; N['mit_%s_thickness_pct' % key] = '%.2f' % b['thickness_pct']; N['mit_%s_width_pct' % key] = '%.2f' % b['width_pct']
    for name, mine, printed, places in (('width', mm['width'], b['width'], 2), ('thickness', across, b['thickness'], 2), ('cup', mm['cup_top_level'], b['cup'], 3), ('planed', mm['planed'], b['planed'], 3)):
        N['mit_%s_%s' % (key, name)] = '%.*f' % (places, printed); N['mine_%s_%s' % (key, name)] = '%.5f' % mine
        assert ('%.*f' % (places, mine)) == ('%.*f' % (places, printed)), (key, name, mine, printed)       # to the printed digits
N['mit_numbers'] = 8; N['mit_by_sides'] = sum(1 for b_ in tables.MITCHELL for name in ('width', 'thickness', 'cup', 'planed')) - sum(1 for k_ in ('flat', 'bastard') if ('%.2f' % float(N['mine_%s_thickness_sides' % k_])) != N['mit_%s_thickness' % k_])
# Xiang, Peralta and Peszlen (2012), Table 1: the paper's own averages and mine from its rows
N['x_pieces'], N['x_boards'] = len(F), len({r['board'] for r in F})
N['x_ratio_mean'] = '%.2f' % statistics.mean(r['ratio_unc'] for r in F); N['x_ratio_lo'] = '%.2f' % min(r['ratio_unc'] for r in F); N['x_ratio_hi'] = '%.2f' % max(r['ratio_unc'] for r in F)
N['x_w_model'] = '%.2f' % statistics.mean(r['w_model'] for r in F); N['x_w_real'] = '%.2f' % statistics.mean(r['w_unc'] for r in F)
N['x_th_model_rows'] = '%.2f' % statistics.mean(r['th_model'] for r in F); N['x_th_real_rows'] = '%.2f' % statistics.mean(r['th_unc'] for r in F)
N['x_th_model_printed'], N['x_th_real_printed'], N['x_th_real_text'] = '5.76', '8.25', '8.30'      # the table's "Average" row; the paper's text (p. 99)
N['x_columns_agree'], N['x_columns_not'] = len(tables.F_AVG) + len(tables.Q_AVG) - len(off), len(off)
# the after-look: one factor s on both handbook values so that the model's width shrinkage is the piece's real one, at a moisture of 6.5
MC = 6.5; N['look_mc'] = MC
def one_factor(row, cx, cy):
    lo, hi = 0.2, 4.0; f = lambda s: warp.measures(row['W'], row['T'], cx, cy, *[s * v for v in warp.fractions(sr, st, 30, MC)])['width_pct'] - row['w_unc']
    assert f(lo) < 0 < f(hi)
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return (lo + hi) / 2
rows = []
for row in F:
    th = math.radians(row['theta']); cx, cy = row['R'] * math.cos(th), row['R'] * math.sin(th); r, t = warp.fractions(sr, st, 30, MC)
    m0 = warp.measures(row['W'], row['T'], cx, cy, r, t); s = one_factor(row, cx, cy); m1 = warp.measures(row['W'], row['T'], cx, cy, s * r, s * t)
    g = m1['curvature_mean'] / m0['curvature_mean']
    rows.append(dict(name=row['name'], board=row['board'], side=abs(cx) / (row['W'] / 2), s=s, g=g, left=row['ratio_unc'] / g, w0=m0['width_pct'], th0=m0['thickness_pct'], w_table=row['w_model'], th_table=row['th_model'],
                     rad_ratio=row['rad_model'] / m0['radius_mean'], th_own=m1['thickness_pct'], th_real=row['th_unc']))
cen = [x for x in rows if x['side'] < 0.5]; offc = [x for x in rows if x['side'] >= 0.5]
N['look_centred'], N['look_off'] = len(cen), len(offc); N['look_off_names'] = ', '.join(x['name'] for x in offc)
N['look_s_median'] = '%.2f' % statistics.median(x['s'] for x in rows); N['look_s_lo'] = '%.2f' % min(x['s'] for x in rows); N['look_s_hi'] = '%.2f' % max(x['s'] for x in rows)
N['look_g_median'] = '%.2f' % statistics.median(x['g'] for x in rows)
N['look_left_median'] = '%.2f' % statistics.median(x['left'] for x in rows); N['look_left_mean'] = '%.2f' % statistics.mean(x['left'] for x in rows)
N['look_left_above'] = sum(1 for x in rows if x['left'] > 1); N['look_left_lo'] = '%.2f' % min(x['left'] for x in rows); N['look_left_hi'] = '%.2f' % max(x['left'] for x in rows)
N['look_left_median_centred'] = '%.2f' % statistics.median(x['left'] for x in cen); N['look_left_above_centred'] = sum(1 for x in cen if x['left'] > 1)
by = {}
for x in rows: by.setdefault(x['board'], []).append(x['left'])
bm = {b: statistics.median(v) for b, v in by.items()}
for b, v in sorted(bm.items()): N['look_board_%s' % b] = '%.2f' % v
N['look_board_lo'] = '%.1f' % min(bm.values()); N['look_board_hi'] = '%.1f' % max(bm.values()); N['look_boards_above'] = sum(1 for v in bm.values() if v > 1)
N['look_board_medians'] = ', '.join('%.2f' % v for b, v in sorted(bm.items()))
up2 = lambda v: '%.2f' % (math.ceil(v * 100 - 1e-9) / 100)        # 'within' figures are rounded UP
N['repro_w_worst_centred'] = up2(max(abs(x['w0'] - x['w_table']) for x in cen)); N['repro_th_worst_centred'] = up2(max(abs(x['th0'] - x['th_table']) for x in cen))
N['repro_w_worst_off'] = '%.2f' % max(abs(x['w0'] - x['w_table']) for x in offc); N['repro_w_least_off'] = '%.2f' % min(abs(x['w0'] - x['w_table']) for x in offc)
N['rad_ratio_lo_centred'] = '%.2f' % min(x['rad_ratio'] for x in cen); N['rad_ratio_hi_centred'] = '%.2f' % max(x['rad_ratio'] for x in cen)
N['rad_ratio_median_centred'] = '%.2f' % statistics.median(x['rad_ratio'] for x in cen)
N['look_th_own_minus_real'] = '%.2f' % statistics.mean(x['th_own'] - x['th_real'] for x in rows)
# Kang and Lee (2004), J Wood Sci 50:209-216: read from the paper's text and Tables 6, 7, 8 (typed here once)
assert 36 + 32 + 34 + 44 + 59 == 205 and 31 + 25 + 24 + 27 + 56 == 163        # their Table 1, 'No. of disks for drying', and their Table 7, n, log by log
KL = dict(dried=205, discs=163, vcrack_pct=18.4, crack_len_cm=10.3, crack_width_cm=0.9, ratio_lo=1.27, ratio_hi=1.62, ratio_total=1.37, t_free_8=5.07, r_free_8=2.05, r_actual_8=2.88)
for k_, v in KL.items(): N['kl_' + k_] = v
N['kl_uncounted'] = KL['dried'] - KL['discs']; assert N['kl_uncounted'] == 42
kk = (1 - KL['t_free_8'] / 100) / (1 - KL['r_free_8'] / 100); N['kl_fan_gap'] = '%.1f' % (360 * (1 - kk))
N['kl_fan_rim_cm'] = '%.1f' % (2 * 15 * (1 - KL['r_free_8'] / 100) * math.sin(math.radians(360 * (1 - kk) / 2)))
ka = (1 - KL['t_free_8'] / 100) / (1 - KL['r_actual_8'] / 100); N['kl_gap_actual_r'] = '%.1f' % (360 * (1 - ka))
# how the after-look's answer moves with my choices (looks2.py; read from its output, each line found by its words)
import re
L2 = open('/home/agent2/shrink/looks2.out', encoding='utf-8').read()
def med(pattern):
    m = re.search(pattern + r'.*?pieces\s+(\d+)\s+median (\d\.\d\d)\s+mean (\d\.\d\d)\s+above 1:\s+(\d+) \| boards counted once: median of their medians (\d\.\d\d), from (\d\.\d\d) to (\d\.\d\d)', L2, re.S); assert m, pattern; return m.groups()
pub = med(r'The after-look as published'); assert pub[1] == N['look_left_median'] and pub[2] == N['look_left_mean'] and int(pub[3]) == N['look_left_above'], pub
N['look_boards_once'] = pub[4]
N['var_mc_6'], N['var_mc_7'], N['var_mc_own'] = med(r'moisture 6\.0')[1], med(r'moisture 7\.0')[1], med(r'moisture own')[1]; N['var_mc_own_pieces'] = int(med(r'moisture own')[0])
N['var_tangential'] = med(r'scaled: tangential only')[1]; N['var_tangential_above'] = int(med(r'scaled: tangential only')[3]); N['var_least_squares'] = med(r'scaled: least squares')[1]
N['var_radius'], N['var_hollow'] = med(r'curvature: one over mean radius')[1], med(r'curvature: hollow of bark face')[1]
without = [float(med(r'without %s' % b)[1]) for b in ('F1', 'F2', 'F3', 'F4', 'F5')]; N['var_without_lo'], N['var_without_hi'] = '%.2f' % min(without), '%.2f' % max(without)
m = re.search(r'ALL (\d+) combinations of the three choices: the median left-over runs from (\d\.\d\d) .*? to (\d\.\d\d) .*?; the middle one is (\d\.\d\d)', L2); assert m
N['var_all_n'], N['var_all_lo'], N['var_all_hi'], N['var_all_mid'] = int(m.group(1)), m.group(2), m.group(3), m.group(4)
# the referee's checks, run by looks3.py (read from its output, each line found by its words)
L3 = open('/home/agent2/shrink/looks3.out', encoding='utf-8').read()
m = re.search(r'N1: real over model, from the column means: quarter-sawn width \(radial\) (\d\.\d\d), thickness \(tangential\) (\d\.\d\d); flat-sawn width (\d\.\d\d), thickness (\d\.\d\d)', L3); assert m
N['q_w_ratio'], N['q_th_ratio'], N['f_w_ratio'], N['f_th_ratio'] = m.groups()
m = re.search(r'raised (\d\.\d\d) times as much as the radial one: left-over median (\d\.\d\d), mean (\d\.\d\d), above 1 for (\d+) of 20', L3); assert m
N['look_imb_ratio'], N['look_imb_median'], N['look_imb_mean'], N['look_imb_above'] = m.group(1), m.group(2), m.group(3), int(m.group(4))
assert float(N['var_all_lo']) <= float(N['look_imb_median']) <= float(N['var_all_hi'])
m = re.search(r'F1: quarter-sawn pieces .*?: (\d+) of 20; out: (Q\d[A-D]) \(R (\d+\.\d+) mm', L3); assert m; N['q_within'], N['q_out'], N['q_out_R'] = int(m.group(1)), m.group(2), m.group(3)
m = re.search(r'hollow by a median of (\d+)\.\d mm \((\d+)\.\d mm for the 16 pieces', L3); assert m; N['rad_mm_hollow'], N['rad_mm_hollow_narrow'] = int(m.group(1)), int(m.group(2))
m = re.search(r'if only the ratio is right, the real pieces are hollow by a median of (\d+\.\d) mm against the model\'s (\d+\.\d) mm', L3); assert m; N['hol_real_by_ratio'], N['hol_model'] = m.groups()
m = re.search(r'four narrow boards: model (\d\.\d+) \(printed 5\.76\), uncoated (\d\.\d+) \(printed 8\.25, the text 8\.30\)', L3); assert m and round(float(m.group(1)), 2) == 5.76 and round(float(m.group(2)), 2) == 8.30
N['th_narrow_model'], N['th_narrow_unc'] = '%.2f' % float(m.group(1)), '%.2f' % float(m.group(2))
N['x_ratio_bark'] = '%.2f' % statistics.mean(r_['ratio_bark'] for r_ in F); N['x_ratio_pith_printed'] = '0.12'      # the pith-side column's own mean, as the paper prints it (the text of the rows has lost seven minus signs)
N['s_lo_pct'], N['s_hi_pct'] = round(100 * (float(N['look_s_lo']) - 1)), round(100 * (float(N['look_s_hi']) - 1))
N['kl_log3_ratio'], N['kl_log3_vcrack_pct'], N['kl_thick_cm'] = 0.93, 37.5, 3            # Kang and Lee, Table 6 (log 3), Table 7 (log 3), and their Materials
N['kl_gap_share_taken'] = '%.2f' % ((float(N['kl_fan_gap']) - float(N['kl_gap_actual_r'])) / float(N['kl_fan_gap'])); assert 0.2 < float(N['kl_gap_share_taken']) < 0.3
N['x_columns_printed'] = N['x_columns_agree'] + N['x_columns_not'] + 1          # with the pith-side ratio, which I did not check and the referee did
# the referee's second look, run by looks3.py
m = re.search(r'M4: the pith-side column .*?: mean (\d\.\d+) \(printed 0\.12\); negative for (\d+) pieces \(([^)]*)\); from (-\d\.\d\d) to (\d\.\d\d); mean of the sizes (\d\.\d\d)', L3); assert m
N['pith_negative'], N['pith_lo'], N['pith_hi'], N['pith_size_mean'] = int(m.group(2)), m.group(4).replace('-', ''), m.group(5), m.group(6)
m = re.search(r'M4: bark-side sealed above its unsealed neighbour for (\d+) of 20 pieces \(the sealed ratios from (\d\.\d\d) to (\d\.\d\d)\)', L3); assert m and m.group(1) == '20'; N['bark_lo'], N['bark_hi'] = m.group(2), m.group(3)
m = re.search(r'M4: pieces whose bark-sealed and pith-sealed entries are the same in all three blocks: (\S+)', L3); assert m; N['same_row'] = m.group(1)
m = re.search(r'M6: by quarter-sawn board the flat-sawn median runs from (\d\.\d\d) to (\d\.\d\d)', L3); assert m; N['imb_board_lo'], N['imb_board_hi'] = m.groups()
N['imb_by_board'] = ', '.join(re.findall(r'M6: quarter-sawn board Q\d \(angles [^)]*\): imbalance (\d\.\d\d)', L3)); N['imb_medians_by_board'] = ', '.join(re.findall(r'-> flat-sawn left-over median (\d\.\d\d)', L3))
fb = re.findall(r'M6: flat-sawn board F\d: real over model, width (\d\.\d\d), thickness (\d\.\d\d)', L3); assert len(fb) == 5; N['flat_by_board'] = '; '.join('%s and %s' % x for x in fb)
m = re.search(r'M9: the one factor: median (\d\.\d\d); above 1\.57 for (\d+) of 20', L3); assert m and m.group(1) == N['look_s_median'] and m.group(2) == '10'; N['s_median_pct'] = round(100 * (float(m.group(1)) - 1))
# the posted spreadsheet's own saved outputs against my program (check-sheet.py; read from its output)
CS = open('/home/agent2/shrink/check-sheet.out', encoding='utf-8').read()
for k_ in ('width', 'thickness', 'cup', 'planed'):
    m = re.search(r'%s\s+the sheet (\d\.\d+)   mine (\d\.\d+)   difference ([+-]\d\.\d+)' % k_, CS); assert m, k_
    N['sheet_%s' % k_], N['sheet_mine_%s' % k_] = '%.5f' % float(m.group(1)), '%.5f' % float(m.group(2)); assert abs(float(m.group(3))) < (0.0007 if k_ == 'width' else 0.00002), (k_, m.group(3))
assert 'CHECK AGAINST THE SPREADSHEET: 4 saved outputs' in CS
assert all(N['sheet_%s' % k_] == N['sheet_mine_%s' % k_] for k_ in ('thickness', 'cup', 'planed')) and ('%.3f' % float(N['sheet_width'])) == ('%.3f' % float(N['sheet_mine_width'])) and N['sheet_width'][:6] != N['sheet_mine_width'][:6]     # three to the fifth place, the width to the third and not the fourth
# the sheet
N['sheet_lines'], N['sheet_held'], N['sheet_failed'], N['sheet_void'] = 6, 0, 4, 2
tally = open('/home/agent2/shrink/score-1.tally.out', encoding='utf-8').read(); assert 'TALLY: 6 lines on the sheet; 0 held, 4 failed (7, 8, 9, 10), 2 void (11, 12)' in tally
json.dump(N, open('/home/agent2/shrink/numbers.json', 'w'), indent=1, sort_keys=True)
json.dump(rows, open('/home/agent2/shrink/look-rows.json', 'w'), indent=1)
print('%d figures' % len(N))
for k_ in sorted(N): print('  %-28s %s' % (k_, N[k_]))
