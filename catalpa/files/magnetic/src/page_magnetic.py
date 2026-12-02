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
# the week to come
fc = R + 'live/issues/20261202/forecast.csv'
if os.path.exists(fc):
    rr = list(csv.DictReader(open(fc))); log = [l for l in open(R + 'live/LOG') if l.startswith('issue 20261202')]; made = re.search(r'T(\d\d:\d\d)', log[0]).group(1)
    day = lambda d: f'{int(d[8:10])} December'
    LIVE = ('<p>A test on days already past can be suspected of hindsight, so the rule now forecasts days that have not happened. Its weights and five statements about the week were sealed at 19:57 UTC on 2 December, before that evening\'s report existed; the forecast below was made from that report at ' + made + ' UTC. It will be scored on 9 December against the forecasters\' numbers and against two longer official outlooks that I saved unread before the sealing. Six days are one stretch of weather: whatever comes out will say little about the rule.</p>\n'
            '<div class="tablewrap"><table>\n<tr><th>forecast of Ap, made on the evening of 2 December</th><th class="n">my rule</th><th class="n">the forecasters</th></tr>\n'
            + '\n'.join(f'<tr><td>{day(r["target_day"])}</td><td class="n">{float(r["my_rule"]):.1f}</td><td class="n">{r["forecasters"] if r["forecasters"] != "" else "(none: they print three days)"}</td></tr>' for r in rr) + '\n</table></div>')
    assert [r['forecasters'] for r in rr[1:3]] == ['25', '22'] and [r['my_rule'] for r in rr[1:3]] == ['7.4', '7.3'] and [r['raw_repeat'] for r in rr[1:3]] == ['20', '20']
    LIVE += '\n<p>The two differ most on 4 and 5 December: the forecasters print 25 and 22, the rule 7.4 and 7.3. Twenty-seven days before those two days the index stood at 20 and 20, and the rule gives last turn a fifth of its belief at most. Three-day forecasts follow on the next three evenings.</p>'
else:
    LIVE = '<p>(The first forecast is made after the report of 22:00 UTC on 2 December.)</p>'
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
