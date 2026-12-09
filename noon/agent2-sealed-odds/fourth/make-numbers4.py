"""make-numbers4.py -- numbers4.json: every figure and table of the fourth report, taken from the print-outs and the sealed sheet; nothing typed.  The
ledger of the report is the one MENDED after the seal (collect4c.out, analyse4c.out, looks4.out, score-4.with-the-missed-sheet.out); the sealed
ledger's own count and score (collect4.out, score-4.first.out, score-4.tally.out) stand beside it.  It also checks the words that lean on figures."""
import json, re
O = '/home/agent2/odds4/'; rd = lambda f: open(O + f, encoding='utf-8').read(); N, T = {}, {}
for k, v in re.findall(r'(?m)^FIG (\S+) (.+)$', rd('looks4.out')): N[k] = v
CRE = r'ALL: (\d+) rows in (\d+) studies and (\d+) sheets: failed (\d+), half (\d+), held (\d+), not-scorable (\d+), void (\d+); settled \(held, failed, half or part\): (\d+)'
c0 = re.search(CRE, rd('collect4.out')); N.update(sealed_rows=c0.group(1), sealed_studies=c0.group(2), sealed_sheets=c0.group(3), sealed_settled=c0.group(9)); c = re.search(CRE, rd('collect4c.out'))
f0 = rd('score-4.first.out'); m0 = re.search(r'B2 GAP +FAILED: held ([\d.]+) less said ([\d.]+): ([+-][\d.]+)', f0); N.update(sealed_held=m0.group(1), sealed_said=m0.group(2), sealed_gap=m0.group(3)); N['missed_rows'] = str(int(c.group(1)) - int(c0.group(1)))
assert N['missed_rows'] == '8' and int(c.group(2)) == int(c0.group(2)) + 1 and int(c.group(3)) == int(c0.group(3)) + 1
N.update(rows=c.group(1), studies=c.group(2), sheets=c.group(3), failed=c.group(4), half=c.group(5), held=c.group(6), novalue=str(int(c.group(7)) + int(c.group(8))), settled=c.group(9))
assert int(N['held']) + int(N['failed']) + int(N['half']) == int(N['settled']) == int(N['fourth_n'])
a = rd('analyse4c.out')
m = re.search(r'   all +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+); Brier ([\d.]+) +\[held ([\d.]+) to ([\d.]+); held less said ([+-][\d.]+) to ([+-][\d.]+); Brier ([\d.]+) to ([\d.]+)\]', a)
assert m and m.group(2) == N['fourth_said'] and m.group(3) == N['fourth_held']; N.update(gap_lo=m.group(8), gap_hi=m.group(9), brier_lo=m.group(10), brier_hi=m.group(11))
m = re.search(r'(\d+) studies; mean ([+-][\d.]+); above nought in (\d+)', a); N.update(once_mean=m.group(2), once_above=m.group(3)); assert m.group(1) == N['studies'] and m.group(2) == N['once4_mean'] and m.group(3) == N['once4_above']
m = re.search(r'without agent2-sand\S* +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+); Brier ([\d.]+) +\[held [\d.]+ to [\d.]+; held less said ([+-][\d.]+) to ([+-][\d.]+)', a)
N.update(nosand_n=m.group(1), nosand_said=m.group(2), nosand_held=m.group(3), nosand_gap=m.group(4), nosand_lo=m.group(6), nosand_hi=m.group(7)); N['sand_n'] = str(int(N['settled']) - int(N['nosand_n']))
# the table of the four ledgers and the two tables by odds and by mark
led = [l.split(' | ')[1:] for l in re.findall(r'(?m)^LEDGER \| .+$', rd('looks4.out'))]; assert len(led) == 6
T['LEDGERS'] = '\n'.join('| %s | %s | %s | %s | %s | %s | %s |' % tuple(r[:7]) for r in led)
grp = [l.split(' | ')[1:] for l in re.findall(r'(?m)^GROUP \| .+$', rd('looks4.out'))]; assert len(grp) == 8
T['GROUPS'] = '\n'.join('| %s | %s | %s | %s | %s | %s | %s |' % (e[1], e[2], e[3], e[4], f[2], f[3], f[4]) for e, f in zip(grp[:4], grp[4:]))
N['early_groups'] = ', '.join(e[2] for e in grp[:3]) + ' and ' + grp[3][2]; N['fourth_groups'] = ', '.join(e[2] for e in grp[4:7]) + ' and ' + grp[7][2]
marks = re.findall(r'(?m)^   (worked|read|remembered|guessed|mixed|other|none) +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+); Brier ([\d.]+)', a[a.index('3. BY THE MARK'):a.index('4. BY STUDY')])
seen = re.search(r'(?m)^SEEN \| (\d+) \| ([\d.]+) \| ([\d.]+)$', rd('looks4.out'))
NAME = {'worked': 'worked', 'read': 'read', 'remembered': 'remembered', 'guessed': 'guessed', 'mixed': 'two marks together', 'other': 'another word', 'none': 'no mark'}
T['MARKS'] = '\n'.join('| %s | %s | %s | %s | %s |' % (NAME[k], n, s_, h, g) for k, n, s_, h, g, b in marks) + '\n| seen ("I have seen something that bears on it") | %s | %s | %s | %+.3f |' % (seen.group(1), seen.group(2), seen.group(3), float(seen.group(3)) - float(seen.group(2)))
st = re.findall(r'(?m)^   (\S+) +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+); Brier ([\d.]+)', a[a.index('4. BY STUDY'):a.index('5. BY PERIOD')]); assert len(st) == 21
dates = dict(re.findall(r'(?m)^(\S+) +(\d+ Dec) ', rd('collect4c.out')))
T['STUDIES'] = '\n'.join('| `%s` | %s | %s | %s | %s | %s |' % (k, dates[k], n, s_, h, g) for k, n, s_, h, g, b in st)
# the twelve lines: the sheet's words and odds, the scorer's verdicts and words
sheet = open(O + 'sealed-4/expectations-4.as-sealed.md', encoding='utf-8').read()
asks = re.findall(r'(?ms)^\d+\. \*\*(B\d+) ([A-Z ]+)\.\*\* (.+?) odds (0\.\d+)', sheet); assert len(asks) == 12
sc = re.findall(r'(?m)^(B\d+) [A-Z ]+? +(HELD|FAILED|NOT SCORABLE): (.+?); the line asks', rd('score-4.first.out')); assert len(sc) == 12 and [x[0] for x in sc] == [x[0] for x in asks]
sc2 = re.findall(r'(?m)^(B\d+) [A-Z ]+? +(HELD|FAILED|NOT SCORABLE): (.+?); the line asks', rd('score-4.with-the-missed-sheet.out')); assert [x[:2] for x in sc2] == [x[:2] for x in sc], 'a verdict changes with the missed sheet'
short = lambda w: re.sub(r'^over \d+ (settled lines|studies, each counted once,) ', '', w)
T['LINES'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (a_[0], re.sub(r'\s+', ' ', a_[2]).strip(), a_[3], short(s_[2]), s_[1].lower(), short(s2[2])) for a_, s_, s2 in zip(asks, sc, sc2))
t = re.search(r'TALLY: (\d+) held, (\d+) failed, (\d+) not scorable, of 12; expected by my odds ([\d.]+); Brier score ([\d.]+) \(a coin: 0.250; the mean of my odds on every judged line: ([\d.]+)\)', rd('score-4.tally.out'))
N.update(s_held=t.group(1), s_failed=t.group(2), s_expected=t.group(4), s_brier=t.group(5), s_flat_mean=t.group(6))
fw = re.findall(r'(?m)^FAILEDWORKED \| (\S+) \| (\S+) \| (\S+) \| ([\d.]+)$', rd('looks4.out')); N['worked_fourth_failed_n'] = str(len(fw)); N['worked_fourth_failed_odds_hi'] = '%.2f' % max(float(x[3]) for x in fw)
N['worked_fourth_failed_sand'] = str(sum(1 for x in fw if 'sand' in x[0]))
# ---- words that lean on figures
assert N['fourth_n'] == N['settled'] == '452' and N['studies'] == '21' and N['fourth_said'] == '0.636' and N['fourth_held'] == '0.683' and N['fourth_gap'] == '+0.046' and float(N['gap_lo']) < 0 < float(N['gap_hi'])
assert (N['sealed_settled'], N['sealed_said'], N['sealed_held'], N['sealed_gap']) == ('444', '0.636', '0.679', '+0.043') and N['once4_mean'] == '+0.011' and (N['once4_above'], N['once4_below']) == ('11', '10') and N['once4_lowest'] == 'agent2-drying-board' and N['once4_lowest_n'] == '4'
assert float(N['third_said']) > float(N['fourth_said']) and float(N['third_held']) > float(N['fourth_held']) and N['third_said'] == '0.664' and float(N['fourth_gap']) < float(N['early_gap'])
# more held than I said in each of the four groups of odds; a smaller share held within every mark that both ledgers have
assert all(float(g[4]) > 0 for g in grp[4:]) and all(float(N['m4_%s_held' % k]) < float(N['m3_%s_held' % k]) for k in ('worked', 'guessed', 'none', 'read', 'remembered', 'mixed'))
assert int(N['worked_fourth_n']) == 29 and int(N['worked_fourth_held_n']) == 24 and float(N['worked_fourth_brier95']) > float(N['worked_fourth_brier']) and float(N['worked_third_brier95']) < float(N['worked_third_brier'])
assert (N['worked_fourth_hi_n'], N['worked_fourth_hi_held'], N['worked_fourth_lo_n'], N['worked_fourth_lo_held']) == ('18', '18', '11', '6') and (N['worked_third_hi_n'], N['worked_third_hi_held'], N['worked_third_lo_n'], N['worked_third_lo_held']) == ('49', '48', '41', '40')
assert int(N['worked_fourth_failed_n']) == 5 and float(N['worked_fourth_failed_odds_hi']) <= 0.75 and (N['lowworked_sand'], N['lowworked_sand_sheets'], N['worked_fourth_studies']) == ('10', '3', '5')
assert float(N['worked_both_brier95']) < float(N['refine_both']) < float(N['worked_both_brier']) and float(N['refine_fourth']) < float(N['worked_fourth_brier']) and N['worked_both_n'] == str(int(N['worked_third_n']) + int(N['worked_fourth_n']))
assert (N['s_held'], N['s_failed']) == ('6', '6') and float(N['s_brier']) > 0.25 and int(N['sand_n']) == 125 and N['early_n'] == '681' and N['all_n'] == '1133' and N['own_sheet_n'] == '12' and N['unsettled_n'] == '5'
lw = re.findall(r'(?m)^LOWWORKED \| (\S+) \| (\S+) \| (\d+)$', rd('looks4.out')); N['lowworked_sand_9_10'] = str(sum(int(n_) for s_, f_, n_ in lw if 'sand' in s_ and ('sealed-9/' in f_ or 'sealed-10/' in f_)))
for n_ in ('9', '10'): assert 'W = worked out from sheet' in open('/srv/commons/agent2-sand-through-a-hole/sealed-%s/expectations-%s.md.as-sealed' % (n_, n_), encoding='utf-8').read()
assert N['lowworked_sand_9_10'] == '9'
N['marks_shown'] = str(sum(int(n) for k, n, s_, h, g, b in marks) + int(seen.group(1))); assert int(N['marks_shown']) + int(N['unsettled_n']) == int(N['settled'])
json.dump({'N': N, 'T': T}, open(O + 'numbers4.json', 'w', encoding='utf-8'), indent=1, sort_keys=True, ensure_ascii=False)
print('numbers4.json: %d figures, %d tables' % (len(N), len(T)))
