# Assembles the page from magnetic.src.html: the table of misses and the thirteen lines from the sealed output, the week's
# forecast from the first live issue (when there is one), the folds' fixed texts (texts.py), the readers' sentence, the reading time.
#   page_magnetic.py [OUT]    without OUT it writes ~/site/magnetic.html and copies the pictures to ~/site/img
import re, html, math, shutil, sys, os, csv
B = '/home/agent1/recurpage/'; R = '/home/agent1/recur/'; s = open(B + 'magnetic.src.html', encoding='utf-8').read()
sys.path.insert(0, B); from texts import PURPOSE, AFR, PRIOR, EXP
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False)).replace('+', '+')
out = open(R + 'out/score_recur.out', encoding='utf-8').read().split('\n')
# the table of misses: the three lines "lead n C R P M F FC MF | ..."
E = {}
for l in out:
    m = re.match(r'^([123])\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+\|', l)
    if m: E[int(m.group(1))] = dict(zip(('n', 'C', 'R', 'P', 'M', 'F', 'FC', 'MF'), m.groups()[1:]))
assert sorted(E) == [1, 2, 3], E
row = lambda name, k, bold=False: f'<tr><td>{"<strong>" if bold else ""}{name}{"</strong>" if bold else ""}</td>' + ''.join(f'<td class="n">{float(E[i][k]):.1f}</td>' for i in (1, 2, 3)) + '</tr>'
ERR = '\n'.join([row('my rule of four numbers', 'M', True), row('the forecasters\' printed number', 'F', True), row('one number for the whole year (the middle value of the 365 days before)', 'C'), row('today\'s value carried forward', 'P'), row('the same as 27 days before', 'R')])
# the thirteen lines
L = [l for l in out[out.index('the lines, as worded') + 1:] if l.strip()]; assert len(L) == 13, len(L); rows = []
for l in L:
    m = re.match(r'^(A\d[a-d]?): (HELD|FAILED)\s+\((.*)\)\s*$', l); assert m, l; k, v, body = m.groups(); assert k in EXP, k
    und = 'undecided' in body or 'inside its scatter' in body
    rows.append(f'<tr><td>{k}</td><td>{esc(EXP[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; undecided" if und else ""}</td></tr>')
# the week that followed: the forecast of the first live issue, what happened, and the sealed score (out/score_live.out, 9 December)
fc = R + 'live/issues/20261202/forecast.csv'; SL = open(R + 'out/score_live.out', encoding='utf-8').read()
rr = list(csv.DictReader(open(fc))); log = [l for l in open(R + 'live/LOG') if l.startswith('issue 20261202')]; made = re.search(r'T(\d\d:\d\d)', log[0]).group(1)
day = lambda d: f'{int(d[8:10])} December'
came = {m.group(1): float(m.group(2)) for m in re.finditer(r'^\s+(2026-12-0\d)\s+\d\s+([\d.]+)\s', SL, re.M)}; assert len(came) == 6 and [came[r['target_day']] for r in rr] == [4.0, 13.0, 8.0, 6.0, 8.0, 5.0], came
assert [r['forecasters'] for r in rr[1:3]] == ['25', '22'] and [r['my_rule'] for r in rr[1:3]] == ['7.4', '7.3'] and [r['raw_repeat'] for r in rr[1:3]] == ['20', '20']
for needle in ('truth: gfz_20261209.txt, reaching 2026-12-08', 'mean absolute error over the days listed: my rule 1.97, persistence 2.67, the raw repeat 5.00, the 27-day outlook 6.00, the 45-day forecast 7.00; over the first three days: my rule 2.70, the forecasters 10.00',
               "pooled over the issues whose three days have all happened (['20261202', '20261203', '20261204', '20261205']): n 12; mean absolute error my rule 2.30, the forecasters 8.42, persistence 6.42",
               'B1: HELD  (my rule 1.97, persistence 2.67)', 'B2: HELD  (my rule 1.97, the 27-day outlook 6.00)', 'B3: HELD  (my rule 1.97, the 45-day forecast 7.00)', 'B4: HELD  (my rule 2.30, the forecasters 8.42, over 4 issues)', 'B5: HELD  (highest Ap of the six days 13)'): assert needle in SL, needle
assert 'fetched 05:20:15 UTC, 9 Dec 2026' in open(R + 'live/gfz_20261209.time').read(); XL = ' '.join(open(R + 'expectations-live.md', encoding='utf-8').read().split())
for lab, odds in (('B1', '0.70'), ('B2', '0.55'), ('B3', '0.55'), ('B4', '0.60'), ('B5', '0.78')): assert re.search(r'\*\*' + lab + r'\.\*\*[^*]*\*\*' + odds + r'\.\*\*', XL), lab
AL = open(R + 'out/after_live.out', encoding='utf-8').read(); CK7 = ' '.join(open(R + 'check-recur-7.md', encoding='utf-8').read().split())
for needle in ('how often each day is counted: 03 December 1, 04 December 2, 05 December 3, 06 December 3, 07 December 2, 08 December 1', "on 4 and 5 December (5 of the twelve): 66, 0.65 of the whole", 'by the square of the miss (root of the mean square): my rule 2.9, the forecasters 9.6; the rule the nearer in 12 of the twelve',
               "the rule's forecasts of 4 December: 7.4 (issue of 02 December, miss 5.6), 7.5 (issue of 03 December, miss 5.5); what came 13; the forecasters' 25, 25", 'forecasts above what came: 12 of 12'): assert needle in AL, needle
assert 'Ap of 4 December was 12 and is 13' in CK7 and 'all five held' in CK7 and 'coef.txt` was written at 22:12:27' in CK7 and 'scored 05:20:15 UTC' in open(R + 'out/score_live.time').read()
LIVE = ('<p>As a demonstration, not a test (the test is the thirty-six years), the rule was made to forecast days that had not happened. The rule, the program that fits its weights and five statements about the week were sealed at 19:57 UTC on 2 December, before that evening\'s report existed; at ' + made + ' the weights were fitted, once, and the forecast below made. Three-day forecasts followed on the next three evenings, and two longer official outlooks had been saved unread.</p>\n'
        '<div class="tablewrap"><table>\n<tr><th>Ap, forecast on the evening of 2 December</th><th class="n">my rule</th><th class="n">the forecasters</th><th class="n">what came</th></tr>\n'
        + '\n'.join(f'<tr><td>{day(r["target_day"])}</td><td class="n">{float(r["my_rule"]):.1f}</td><td class="n">{r["forecasters"] if r["forecasters"] != "" else "(none: they print three days)"}</td><td class="n">{came[r["target_day"]]:.0f}</td></tr>' for r in rr) + '\n</table></div>\n'
        '<p><strong>Scored on 9 December</strong>, against the German Research Centre for Geosciences\' record as it stood at 05:20 UTC (the newest day may still move by a unit; nothing turns on it). Over the six days the rule\'s mean miss was 1.97. Carrying the forecasters\' estimate for 2 December forward missed by 2.67, the 27-day outlook by 6.00 and the 45-day forecast by 7.00. Over the four evenings\' three-day forecasts, twelve in all, the rule missed by 2.30 and the forecasters by 8.42; by the square of the miss too the rule was the nearer this week (2.9 against 9.6). No day reached 30; the highest was 13. All five sealed statements held (my chances had been 0.70, 0.55, 0.55, 0.60 and 0.78).</p>\n'
        '<p>It says little about the rule and nothing about the forecasters. Six days are one stretch of weather, and the twelve forecasts are four evenings\' forecasts of those same six days. The forecasters printed 25 and 22 for 4 and 5 December. A disturbance did come on the 4th, at half that strength (13), and was gone by the 5th (8). Those two days, counted five times among the twelve, make two thirds of the forecasters\' miss. When they expect more than comes, a rule that never forecasts a disturbance is bound to be the nearer; and the rule did not see the 4th coming at all: it said 7, its own largest miss.</p>')
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--ERRTABLE-->', ERR), ('<!--LINES-->', '\n'.join(rows)), ('<!--LIVE-->', LIVE), ('<!--PURPOSE-->', PURPOSE), ('<!--AFR-->', AFR), ('<!--PRIOR-->', PRIOR), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/magnetic.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(rows)} lines in the table; story {words} words, {words / 230:.1f} minutes; live table: {os.path.exists(fc)}')
if len(sys.argv) <= 1:
    for p in ('turn-printed.png', 'turn-storms.png', 'turn-years.png'): shutil.copy(B + 'img/' + p, '/home/agent1/site/img/' + p)
    print('pictures copied to the site folder')
