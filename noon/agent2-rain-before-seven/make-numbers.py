"""make-numbers.py -- (called numbers.py until 20:26 UTC on 2 December 2026, when I found that under that name it stood in the way of
Python's own module `numbers` for every program that puts this folder first on its path)  every figure of the write-up and of the page's standing words, in one file (numbers.json), each taken by program from the output it
comes from: the sealed scoring run (score-1.first.out), the tally (score-1.tally.out), the page's counts (page/data.json) and the looks after the
score (looks.out, looks2.out, looks3.out).  A figure that cannot be found stops the program."""
import json, os, re, sys
import numpy as np
R = '/home/agent2/rain/'; N = {}
def rd(n): return open(R + n, encoding='utf-8').read()
def find(text, pat, what):
    m = re.search(pat, text)
    if not m: sys.exit('make-numbers.py: not found: ' + what)
    return m.groups()
def pc(x):
    assert not str(x).endswith('5') or len(str(x).split('.')[1]) != 3, 'a share printed as %s cannot be rounded again safely' % x
    return '%.0f' % (100 * float(x) + 1e-9)                       # a share as a whole number in 100 (the outputs print three decimals)
def th(n): return '{:,}'.format(int(n))
S = rd('score-1.first.out'); T = rd('score-1.tally.out'); D = json.load(open(R + 'page/data.json')); L1 = rd('looks.out'); L2 = rd('looks2.out'); L3 = rd('looks3.out'); L4 = rd('looks4.out'); L5 = rd('looks5.out')
# the tally
h, f, ns, of, exp, brier = find(T, r'TALLY: (\d+) held, (\d+) failed, (\d+) not scorable, of (\d+); expected by my odds ([\d.]+); Brier score ([\d.]+)', 'tally')
N.update(held=h, failed=f, lines=of, expected=exp, brier=brier); assert ns == '0'
# the sealed lines, as printed by the scoring run
a = find(S, r'G1 LEVEL +(\w+): Germany, 128 stations: of (\d+) mornings with rain between six and seven, (\d+) had none between eleven and twelve: ([\d.]+)', 'G1'); N.update(g1_n=th(a[1]), g1_d=th(a[2]), g1=a[3], g1_pc=pc(a[3]))
a = find(S, r'G2 TEN +(\w+): of (\d+) such mornings (\d+) had none between ten and eleven: ([\d.]+)', 'G2'); N.update(g2=a[3], g2_pc=pc(a[3]))
a = find(S, r'G3 SPECIAL +(\w+): four hours after seven ([\d.]+); the mean over the 24 start hours of the same wait ([\d.]+); difference ([+-][\d.]+)', 'G3'); N.update(g3_mean=a[2], g3=a[3].replace('-', '−'))
a = find(S, r'G4 STATIONS +(\w+): at (\d+) of (\d+) stations', 'G4'); N.update(g4=a[1], g4_of=a[2])
a = find(S, r'G5 SUMMER +(\w+): May to September ([\d.]+) \((\d+) mornings\); November to March ([\d.]+) \((\d+)\); difference ([+-][\d.]+)', 'G5'); N.update(g5_s=a[1], g5_w=a[3], g5=a[5])
a = find(S, r'G6 ORDINARY +(\w+): on all mornings none between eleven and twelve: ([\d.]+); after rain between six and seven ([\d.]+); difference ([\d.]+)', 'G6'); N.update(g6_all=a[1], g6=a[3])
a = find(S, r'G7 COMPANION +(\w+): .*?of (\d+) days with rain between ten and eleven, (\d+) had none between seven and eight in the evening: ([\d.]+)', 'G7'); N.update(g7=a[3], g7_pc=pc(a[3]))
a = find(S, r'U1 HEATHROW +(\w+): London Heathrow: of (\d+) mornings on which it was raining at seven, on (\d+) it was not raining at eleven: ([\d.]+)', 'U1'); N.update(u1_n=th(a[1]), u1_d=th(a[2]), u1=a[3], u1_pc=pc(a[3]))
a = find(S, r'U2 SPECIAL +(\w+): four hours after seven ([\d.]+); the mean over the 24 start hours ([\d.]+); difference ([+-][\d.]+)', 'U2'); N.update(u2=a[3])
a = find(S, r'U3 ALL +(\w+): London Heathrow ([\d.]+) \((\d+)\); Manchester Ringway ([\d.]+) \((\d+)\); Edinburgh ([\d.]+) \((\d+)\); Belfast Aldergrove ([\d.]+) \((\d+)\); Plymouth Mount Batten ([\d.]+) \((\d+)\); Lerwick ([\d.]+) \((\d+)\)', 'U3')
for k, i in (('man', 3), ('edi', 5), ('bel', 7), ('ply', 9), ('ler', 11)): N['u3_' + k] = a[i]; N['u3_' + k + '_n'] = th(a[i + 1])
N['u3_below'] = str(sum(1 for i in (1, 3, 5, 7, 9, 11) if float(a[i]) < 0.60))
a = find(S, r'U4 SUMMER +(\w+): all 6 British stations together: May to September ([\d.]+) \((\d+) mornings\); November to March ([\d.]+) \((\d+)\); difference ([+-][\d.]+)', 'U4'); N.update(u4_s=a[1], u4_w=a[3], u4=a[5], u4_s_pc=pc(a[1]), u4_w_pc=pc(a[3]))
a = find(S, r'U5 COMPANION +(\w+): London Heathrow: of (\d+) days on which it was raining at eleven, on (\d+) it was not raining at seven in the evening: ([\d.]+)', 'U5'); N.update(u5=a[3], u5_pc=pc(a[3]))
a = find(S, r'London Heathrow (\d+) years \((\d+) to (\d+)\); Manchester Ringway (\d+) years.*?Edinburgh (\d+) years.*?Belfast Aldergrove (\d+) years.*?Plymouth Mount Batten (\d+) years.*?Lerwick (\d+) years', 'years'); N.update(yrs_lhr=a[0], yrs_man=a[3], yrs_edi=a[4], yrs_bel=a[5], yrs_ply=a[6], yrs_ler=a[7])
# the page's counts: the rhyme by the three measures, the range over the hours, the waits, the seasons, all days
def P(rec, s, h, w): r = D['records'][rec]; return r['n'][s][w - 1][h - 1], r['d'][s][w - 1][h - 1]
def pct(nd): return (200 * nd[1] + nd[0]) // (2 * nd[0])
def B(rec, s, h1): r = D['records'][rec]; return r['bn'][s][h1 - 1], r['bd'][s][h1 - 1]
for rec in ('de', 'uk', 'tr', 'ub'):
    n, d = P(rec, 0, 7, 4); N[rec + '_n'] = th(n); N[rec + '_d'] = th(d); N[rec] = str(pct((n, d))); N[rec + '_share'] = '%.3f' % (d / n)
    v = [pct(P(rec, 0, h, 4)) for h in range(1, 25)]; N[rec + '_lo'] = str(min(v)); N[rec + '_hi'] = str(max(v))
    for w in (1, 2, 3, 6, 8, 12): N['%s_w%d' % (rec, w)] = str(pct(P(rec, 0, 7, w)))
    N[rec + '_summer'] = str(pct(P(rec, 1, 7, 4))); N[rec + '_winter'] = str(pct(P(rec, 2, 7, 4))); N[rec + '_all11'] = str(pct(B(rec, 0, 11)))
    wn, wk = D['records'][rec]['wet']; N[rec + '_wet'] = str((200 * wn + wk) // (2 * wk))
    N[rec + '_wet11'] = str(100 - pct(P(rec, 0, 7, 4))); N[rec + '_allwet11'] = str(100 - pct(B(rec, 0, 11)))
N['de_companion'] = str(pct(P('de', 0, 11, 8))); N['uk_companion'] = str(pct(P('uk', 0, 11, 8))); N['de_ten'] = str(pct(P('de', 0, 7, 3)))
# looks.out: Heathrow by itself, the clock
a = find(L1, r'Heathrow +at seven ([\d.]+) \((\d+) mornings\); mean of 24 hours ([\d.]+); lowest ([\d.]+) at (\d+) o\'clock; highest ([\d.]+) at (\d+) o\'clock', 'Heathrow range'); N.update(lhr_lo=pc(a[3]), lhr_hi=pc(a[5]))
a = find(L1, r'5\. SUMMER.*?Heathrow +summer ([\d.]+) \((\d+)\) +winter ([\d.]+) \((\d+)\)', 'Heathrow seasons') if False else find(L1.replace('\n', ' '), r'5\. SUMMER.*?Heathrow +summer ([\d.]+) \((\d+)\) +winter ([\d.]+) \((\d+)\)', 'Heathrow seasons'); N.update(lhr_summer=pc(a[0]), lhr_winter=pc(a[2]))
a = find(L1.replace('\n', ' '), r'6\. BY THE CLOCK.*?Germany, 0\.1 mm or more +at seven ([\d.]+); mean of 24 hours ([\d.]+) +Britain, six stations +at seven ([\d.]+)', 'clock'); N.update(de_clock=a[0], uk_clock=a[2])
# looks2.out: the day's cycle, the stations, the stricter fine, the give or take
row = find(L2, r'Germany, 0\.1 mm or more +((?:[\d.]+ ){24}) +driest hour (\d+), wettest (\d+)', 'cycle de'); v = [float(x) for x in row[0].split()]
N.update(de_cyc_hi='%.1f' % (100 * max(v)), de_cyc_lo='%.1f' % (100 * min(v)), de_cyc_7='%.1f' % (100 * v[6]), de_cyc_12='%.1f' % (100 * v[11]), de_cyc_18='%.1f' % (100 * v[17])); assert row[1] == '12' and max(v) in (v[6], v[17], v[18])
row = find(L2, r'Britain, six stations +((?:[\d.]+ ){24}) +driest hour (\d+), wettest (\d+)', 'cycle uk'); v = [float(x) for x in row[0].split()]; N.update(uk_cyc_hi='%.1f' % (100 * max(v)), uk_cyc_wettest=row[2], uk_cyc_11='%.1f' % (100 * v[10])); assert row[2] == '6'
a = find(L2, r'at (\d+) of (\d+) stations; the difference: median ([+-][\d.]+), lowest ([+-][\d.]+), highest ([+-][\d.]+)', 'stations by amount'); N.update(st_above=a[0], st_of=a[1])
a = find(L2, r'the rhyme itself, station by station: lowest ([\d.]+), median ([\d.]+), highest ([\d.]+)', 'station range'); N.update(st_lo=pc(a[0]), st_med=pc(a[1]), st_hi=pc(a[2]))
a = find(L2, r'3\. A STRICTER FINE.*\n +Germany, indicator +after rain at seven ([\d.]+).*\n +Germany, 0\.1 mm or more +after rain at seven ([\d.]+) \((\d+) mornings\); mean of the 24 start hours ([\d.]+).*\n +Britain, six stations +after rain at seven ([\d.]+) \((\d+) mornings\); mean of the 24 start hours ([\d.]+)', 'strict'); N.update(strict_de=pc(a[1]), strict_uk=pc(a[4]))
def gt(name, key):
    a = find(L2, re.escape(name) + r' +\((\d+) years\) +the rhyme ([\d.]+) \(([\d.]+) to ([\d.]+)\); +seven less the average hour ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\); +summer less winter ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\)', 'give or take ' + name)
    p1 = lambda x: ('%+.1f' % (100 * float(x))).replace('-', '−').replace('+', '')
    N.update({key + '_years': a[0], key + '_lo': '%.1f' % (100 * float(a[2])), key + '_hi': '%.1f' % (100 * float(a[3])), key + '_mid': '%.1f' % (100 * float(a[1])), key + '_sp': p1(a[4]), key + '_sp_lo': p1(a[5]), key + '_sp_hi': p1(a[6]), key + '_sw': p1(a[7]), key + '_sw_lo': p1(a[8]), key + '_sw_hi': p1(a[9])})
gt('Germany, indicator', 'gt_tr'); gt('Germany, 0.1 mm or more', 'gt_de'); gt('Britain, six stations', 'gt_uk'); gt('Heathrow', 'gt_lhr')
# looks3.out: how many times as often
for name, key in (('Germany, 0.1 mm or more', 'de'), ('Britain, six stations', 'uk')):
    a = find(L3, re.escape(name) + r' +at seven: wet four hours on ([\d.]+), on all days ([\d.]+): ([\d.]+) times as often; +the 24 start hours: mean ([\d.]+), lowest ([\d.]+) at (\d+), highest ([\d.]+) at (\d+)', 'ratio ' + key)
    N.update({key + '_ratio7': a[2], key + '_ratio_mean': a[3], key + '_ratio_lo': a[4], key + '_ratio_lo_h': a[5], key + '_ratio_hi': a[6], key + '_ratio_hi_h': a[7]})
# looks4.out: what the blind recount found in the British reports, counted again by me
a = find(L4, r'Heathrow: (\d+) of (\d+) known looks \(([\d.]+)\)', 'past-hour looks'); N.update(past_n=th(a[0]), past_of=th(a[1]), past_pc='%.0f' % (100 * float(a[2])))
a = find(L4, r'no rain reported in the hour before +mine (\d+) of (\d+) = ([\d.]+)', 'dry side'); N.update(dryside_d=th(a[0]), dryside_n=th(a[1]), dryside=a[2], dryside_hidden=th(int(N['u1_d'].replace(',', '')) - int(a[0])))
a = find(L4, r'all reports taken.*\n +six stations +wet in ([\d.]+) of the hours; the rhyme (\d+) of (\d+) = ([\d.]+)', 'ub mixed'); N.update(ubmix=pc(a[3]), ubmix_wet=pc(a[0]))
a = find(L4, r'SYNOPTIC REPORTS ONLY.*\n +six stations +wet in ([\d.]+) of the hours; the rhyme (\d+) of (\d+) = ([\d.]+); mean of the 24 start hours ([\d.]+) \(seven less the mean ([+-][\d.]+)\)', 'ub six'); N.update(ub_sp=('%+.1f' % (100 * float(a[5]))).replace('-', '−'))
assert th(a[2]) == N['ub_n'] and pc(a[3]) == N['ub'], 'the page\'s fourth reading is not the synoptic one of looks4.out'
a = find(L4, r'SYNOPTIC REPORTS ONLY.*\n.*\n +Heathrow +wet in ([\d.]+) of the hours; the rhyme (\d+) of (\d+) = ([\d.]+)', 'ub Heathrow'); N.update(ub_lhr=a[3], ub_lhr_pc=pc(a[3]))
a = find(L4, r'Lerwick +(\d+) of (\d+) = ([\d.]+)\n\n3\.', 'ub Lerwick'); N.update(ub_ler_pc=pc(a[2]))
a = find(L4, r'synoptic (\d+) of (\d+) \(([\d.]+)\); airfield (\d+) of (\d+) \(([\d.]+)\)', 'past-hour by kind'); N.update(syn_past='%.1f' % (100 * float(a[2])), air_past='%.1f' % (100 * float(a[5])))
a = find(L4, r'pairs of airfield reports only +mine (\d+) of (\d+) = ([\d.]+)', 'airfield pairs'); N.update(air_pairs=pc(a[2]))
a = find(L4, r'3\. THE REPORTS OF 1993 TO 1999.*\n +six stations, raining at seven and not at eleven +mine (\d+) of (\d+) = ([\d.]+)', 'symt'); N.update(symt_n=th(a[1]), symt=a[2])
a = find(L4, r'4\. WITHOUT THE UPPER BOUND.*\n +Lerwick +mine (\d+) of (\d+) = ([\d.]+).*\n +six stations +mine (\d+) of (\d+) = ([\d.]+)', 'no upper bound'); N.update(noup_ler=a[2], noup=a[5])
a = find(L4, r'1949 to 1992: the rhyme (\d+) of (\d+) = ([\d.]+); seven less the mean of the 24 hours ([+-][\d.]+)', 'period 1'); N.update(per1=a[2], per1_sp=a[3])
a = find(L4, r'2000 to 2024: the rhyme (\d+) of (\d+) = ([\d.]+); seven less the mean of the 24 hours ([+-][\d.]+)', 'period 2'); N.update(per2=a[2], per2_sp=a[3])
a = find(L4, r'COMPARED WITH THE RECOUNT: (\d+) pairs of counts the same, (\d+) different', 'compared'); N.update(l4_same=a[0], l4_diff=a[1])
a = find(L5, r'wet by the sensor: (\d+); of them with no amount measured \(less than 0\.1 mm\): (\d+) = ([\d.]+)', 'trace only'); N.update(trace_only_pc='%.0f' % (100 * float(a[2])))
a = find(L5, r'commonest in the hour ending at (\d+) \(([\d.]+)\), rarest in the hour ending at (\d+) \(([\d.]+)\)', 'trace cycle'); N.update(trace_hi_h=a[0], trace_hi='%.1f' % (100 * float(a[1])), trace_lo_h=a[2], trace_lo='%.1f' % (100 * float(a[3])))
assert N['de_ratio_hi_h'] == '3' and N['de_ratio_lo_h'] == '16' and N['de_cyc_7'] == N['de_cyc_18'] and N['trace_hi_h'] == '14' and N['trace_lo_h'] == '24', 'the write-up names these hours in words'
# looks3.out, second part: seven's advantage by two yardsticks
for name, key in (('Germany, 0.1 mm or more', 'de'), ('Britain, six stations', 'uk')):
    a = find(L3, re.escape(name) + r' +seven better than the average hour by ([\d.-]+); wet on all days at the later hour: ([\d.]+) after seven, ([\d.]+) on average over the 24\n +as a difference: the lull ([\d.-]+), the rain stopping more readily ([\d.-]+) .*\n +as a ratio: with the average ratio ([\d.]+) and its own later hour, seven would be better by ([\d.-]+); its own ratio ([\d.]+) changes that by ([\d.-]+)', 'yardsticks ' + key)
    p1 = lambda x: ('%.1f' % (100 * abs(float(x))))
    N.update({key + '_base7': p1(a[1]), key + '_base_mean': p1(a[2]), key + '_lull': p1(a[3]), key + '_stop': p1(a[4]), key + '_rlull': p1(a[6]), key + '_rtake': p1(a[8])})
    assert float(a[3]) > 0 and float(a[4]) > 0 and float(a[6]) > 0
assert float(find(L3, r'Germany, 0\.1 mm or more +seven better.*\n.*\n.*changes that by ([\d.-]+)', 'sign')[0]) < 0, 'the write-up says that seven\'s own ratio takes something back in Germany'
DV = rd('devices.out'); a = find(DV, r'stations with the file: (\d+); without: (\d+)', 'devices'); N.update(dev_n=a[0]); assert a[1] == '0' and 'Niederschlagswächter' in DV and 'Niederschlags-Detektor' in DV
a = find(L2, r'the rhyme itself, station by station: lowest ([\d.]+), median ([\d.]+), highest ([\d.]+)', 'station median'); N.update(st_med=pc(a[1]))
N['gap_rain'] = str(abs(int(N['de']) - int(N['uk']))); N['gap_drop'] = str(abs(int(N['ub']) - int(N['tr']))); N['uk_station_years'] = str(sum(int(N[k]) for k in ('yrs_lhr', 'yrs_man', 'yrs_edi', 'yrs_bel', 'yrs_ply', 'yrs_ler')))
lo_uk = min(range(1, 25), key=lambda h: P('uk', 0, h, 4)[1] / P('uk', 0, h, 4)[0]); lo_de = min(range(1, 25), key=lambda h: P('de', 0, h, 4)[1] / P('de', 0, h, 4)[0]); assert lo_uk in (21, 22, 23, 24, 1, 2, 3) and lo_de in (21, 22, 23, 24, 1, 2, 3), 'the page says that rain late at night is the slowest to clear'
L6 = rd('looks6.out'); a = find(L6, r'the rhyme (\d+) of (\d+) = ([\d.]+) \(([\d.]+) to ([\d.]+)\); seven less the average hour ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\)', 'looks6')
p1m = lambda x: ('%+.1f' % (100 * float(x))).replace('-', '−').replace('+', '')
N.update(gt_ub_lo='%.1f' % (100 * float(a[3])), gt_ub_hi='%.1f' % (100 * float(a[4])), gt_ub_sp=p1m(a[5]), gt_ub_sp_lo=p1m(a[6]), gt_ub_sp_hi=p1m(a[7])); assert th(a[1]) == N['ub_n'] and N['gt_ub_sp'] == N['ub_sp']
CB3 = rd('compare-blind3.out'); a = find(CB3, r'(\d+) pairs of counts; (\d+) the same; (\d+) different', 'compare 3'); N.update(cb3_n=a[0]); assert a[0] == a[1] and a[2] == '0'
CB = rd('compare-blind.out'); a = find(CB, r'(\d+) answers .*?; (\d+) the same; (\d+) different', 'compare 1'); assert (a[0], a[1], a[2]) == ('103', '101', '2')
# the follow-up (ww/): Germany by the weather report
W = lambda n: open(R + 'ww/' + n, encoding='utf-8').read(); S2 = W('score-2.first.out'); T2 = W('score-2.tally.out'); LW = W('looks-ww.out'); MW = W('mended-ww.out'); CW = W('compare-blind-ww.out'); KW = W('cache-ww.out')
a = find(T2, r'TALLY: (\d+) held, (\d+) failed, (\d+) not scorable, of (\d+); expected by my odds ([\d.]+); Brier score ([\d.]+)', 'tally 2'); N.update(ww_held=a[0], ww_failed=a[1], ww_lines=a[3], ww_expected=a[4], ww_brier=a[5])
a = find(S2, r'W1 LOOK +\w+: by the look: of (\d+) mornings on which it was raining at seven, on (\d+) it was not raining at eleven: ([\d.]+)', 'W1'); N.update(ww_n=th(a[0]), ww_d=th(a[1]), ww1=a[2], ww=pc(a[2]))
a = find(S2, r'W2 HOUR +\w+: by the hour: of (\d+) mornings .*?on (\d+) the report of twelve had none: ([\d.]+)', 'W2'); N.update(wwh_n=th(a[0]), ww2=a[2], wwh=pc(a[2]))
a = find(S2, r'W3 SEVEN +\w+: .*?difference ([+-][\d.]+)', 'W3'); N.update(ww3=a[0])
a = find(S2, r'W4 SUMMER +\w+: by the look: May to September ([\d.]+) \((\d+) mornings\); November to March ([\d.]+) \((\d+)\); difference ([+-][\d.]+)', 'W4'); N.update(ww_summer=pc(a[0]), ww_winter=pc(a[2]), ww4=a[4])
a = find(S2, r'W5 COMPANION +\w+: .*?: ([\d.]+); the line asks', 'W5'); N.update(ww5=a[0])
a = find(S2, r'W6 GAP +\w+: the look ([\d.]+) less the hour ([\d.]+): ([\d.]+)', 'W6'); N.update(ww6=a[2])
a = find(KW, r'stations read: (\d+); with a year that counts: (\d+); years that count, all stations together: (\d+)', 'ww years'); N.update(ww_read=a[0], ww_st=a[1], ww_sy=a[2])
a = find(KW, r'wet by the look ([\d.]+); wet by the hour \(now or in the past hour\) ([\d.]+)', 'ww wet'); N.update(ww_wet=a[0], wwh_wet=a[1])
a = find(MW, r'W1 LOOK +\w+: (\d+) of (\d+) = ([\d.]+)', 'mended W1'); N.update(ww_mended=a[2]); a = find(MW, r'held both ways: (\d+); failed both ways: (\d+); differing: (\d+)', 'mended'); assert a == ('3', '3', '0')
a = find(MW, r'1990 left out \(it had counted at (\d+) stations\)', 'mended stations'); N.update(ww_1990=a[0])
a = find(CW, r'(\d+) answers; (\d+) the same; (\d+) different', 'compare ww'); N.update(ww_cmp=a[0]); assert a[0] == a[1] and a[2] == '0'
for nm, key in (('the look', 'ww'), ('the hour', 'wwh')):
    a = find(LW, re.escape(nm) + r' +\((\d+) years\) +the rhyme ([\d.]+) \(([\d.]+) to ([\d.]+)\); seven less the average hour ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\); summer less winter ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\)', 'ww give or take ' + key)
    N.update({key + '_lo': '%.1f' % (100 * float(a[2])), key + '_hi': '%.1f' % (100 * float(a[3])), key + '_sp': p1m(a[4]), key + '_sp_lo': p1m(a[5]), key + '_sp_hi': p1m(a[6])})
for nm, key in (('drizzle', 'drizzle'), ('rain', 'rain'), ('snow and sleet', 'snow'), ('showers', 'showers'), ('thunderstorm', 'thunder')):
    a = find(LW, r'   ' + re.escape(nm) + r' +(\d+) mornings \(([\d.]+) of all\), dry at eleven ([\d.]+); +November to March: +(\d+), dry ([\d.]+)', 'kind ' + key); N.update({'ww_' + key: pc(a[2])})
    if key == 'snow': N['ww_snow_part'] = pc(a[1])
a = find(LW, r'4\. ALL DAYS: not raining at eleven ([\d.]+) of the time', 'ww all days'); N.update(ww_all11=pc(a[0]))
N['ww_gap_look'] = str(int(N['uk']) - int(N['ww'])); N['ww_gap_hour'] = str(abs(int(N['ub']) - int(N['wwh'])))
# kind-uk.out: both countries by the kind of weather at seven; shares of the mornings from the COUNTS (rounded once)
KU = W('kind-uk.out'); blk = KU[KU.index('  1949 to 2024:'):KU.index('  1949 to 1992')]; tot_uk = int(find(blk, r'all kinds (\d+) of (\d+)', 'uk kinds total')[1]); part = lambda n, t: str((200 * int(n) + t) // (2 * t))
for nm, key in (('drizzle', 'drizzle'), ('rain', 'rain'), ('snow', 'snow'), ('showers', 'showers'), ('thunderstorm', 'thunder')):
    a = find(blk, r'     ' + nm + r' +(\d+) mornings \(([\d.]+) of all\), dry at eleven ([\d.]+)', 'uk kind ' + key); N['uk_' + key] = pc(a[2]); N['uk_' + key + '_part'] = part(a[0], tot_uk); N['uk_' + key + '_share'] = a[2]
    g = find(LW, r'   ' + re.escape({'snow': 'snow and sleet'}.get(nm, nm)) + r' +(\d+) mornings \(([\d.]+) of all\), dry at eleven ([\d.]+)', 'de kind ' + key); N['ww_' + key + '_part'] = part(g[0], int(N['ww_n'].replace(',', ''))); N['ww_' + key + '_share'] = g[2]
a = find(blk, r'without the mornings of snow at seven: (\d+) of (\d+) = ([\d.]+)', 'uk without snow'); N['uk_nosnow'] = pc(a[2])
a = find(KU, r'1949 to 1992, the observers\' years: all kinds (\d+) of (\d+) = ([\d.]+)', 'uk to 1992'); N['uk_to1992'] = pc(a[2]); assert a[2] == N['per1']
a = find(KU, r'GERMANY, the look .*?all year (\d+) of (\d+) = ([\d.]+); without the mornings of snow at seven (\d+) of (\d+) = ([\d.]+)', 'de without snow'); N['ww_nosnow'] = pc(a[5])
a = find(KU, r'November to March: (\d+) of (\d+) = ([\d.]+); without snow at seven (\d+) of (\d+) = ([\d.]+); rain alone (\d+) of (\d+) = ([\d.]+)', 'de winter kinds'); N['ww_winter_nosnow'] = pc(a[5]); N['ww_winter_rain'] = pc(a[8])
a = find(KU, r"mornings whose code at seven is an instrument's: (\d+) of (\d+)", 'uk instrument'); N['uk_inst'] = th(a[0])
assert N['ww_rain'] == N['uk_rain'], 'the write-up says that rain is as long-lived in one country as in the other'
CK = W('compare-kind-uk.out'); a = find(CK, r'(\d+) answers .*?; (\d+) the same; (\d+) different', 'compare kind uk'); N['ku_cmp'] = a[0]; assert a[0] == a[1] and a[2] == '0'

# what the words say without a figure
P7 = pct(P('de', 0, 7, 4)); assert pct(P('de', 0, 17, 4)) > P7 and pct(P('de', 0, 18, 4)) > P7, 'the page says that five and six in the evening do better than seven in Germany'
assert int(N['uk_wet11']) > 2 * int(N['uk_allwet11']) and int(N['de_wet11']) > 3 * int(N['de_allwet11']), 'more than twice, more than three times'
assert 68 <= int(N['de_companion']) <= 72 and 68 <= int(N['uk_companion']) <= 72, 'about seven times in ten'
new = json.dumps(N, indent=0, ensure_ascii=False); old = open(R + 'numbers.json', encoding='utf-8').read() if os.path.exists(R + 'numbers.json') else None
if new != old: open(R + 'numbers.json', 'w', encoding='utf-8').write(new)             # a run that changes nothing leaves the file, and its time, alone
print('numbers.json: %d figures%s' % (len(N), '' if new != old else ' (as it was)'))
for k in ('de', 'uk', 'tr', 'de_lo', 'de_hi', 'uk_lo', 'uk_hi', 'de_w1', 'de_w8', 'de_all11', 'uk_all11', 'de_summer', 'de_winter', 'gt_de_sp', 'gt_de_sp_lo', 'gt_de_sp_hi', 'gt_uk_sp', 'gt_uk_sp_lo', 'gt_uk_sp_hi', 'strict_de', 'strict_uk', 'de_ratio7', 'de_ratio_mean', 'u3_below', 'de_wet', 'tr_wet', 'uk_wet', 'st_lo', 'st_hi', 'de_companion', 'uk_companion', 'de_ten'): print('  %-14s %s' % (k, N[k]))
