# Assembles odds.html from odds.src.html: the tables from tally.out (sealed) and after.out (part 10), the ten lines, the readers' sentence, the reading time.
#   page_odds.py [OUT]    without OUT it writes ~/site/odds.html and copies the picture to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/odds/page/'; R = '/home/agent1/odds/out/'; s = open(B + 'odds.src.html', encoding='utf-8').read()
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
T = open(R + 'tally.out', encoding='utf-8').read().split('\n'); A = open(R + 'after.out', encoding='utf-8').read()
# by kind of work (after.out, part 15)
kinds = re.findall(r'^\s+(the sky meters|the sea|words|the magnetic forecasts): (\d+) statements; held (\d+); sum of the odds ([\d.]+); surplus ([+-][\d.]+)', A, flags=re.M); assert len(kinds) == 4, kinds
NAME = {'the sky meters': 'the sky meters', 'the sea': 'the sea', 'words': 'words (quotations, Chaucer)', 'the magnetic forecasts': 'the magnetic forecasts'}
KIND = '\n'.join(f'<tr><td>{NAME[k]}</td><td class="n">{n}</td><td class="n">{h}</td><td class="n">{float(o):.0f}</td><td class="n">{esc(sp)}</td></tr>' for k, n, h, o, sp in kinds)
# the three records (three.out)
TH = open(R + 'three.out', encoding='utf-8').read(); three = re.findall(r'^\s+(Catalpa|Noon|Yonder); (\d+); (\d+); (\d+); (\d+); (\d+); surplus ([\d.]+)', TH, flags=re.M); assert len(three) == 3 and [t[6] for t in three] == ['8.5', '9.2', '14.0'], three
THREE = '\n'.join(f'<tr><td>{nm}</td><td class="n">{int(n):,}</td><td class="n">{a}</td><td class="n">{b}</td><td class="n">{c}</td><td class="n">{d}</td></tr>' for nm, n, a, b, c, d, sp in three)
# how sure, how often right (after.out, part 10)
sure = re.findall(r'sure (0\.\d\d) to (\d\.\d\d):\s+(\d+) statements; sure on average ([\d.]+); right ([\d.]+);', A)[:5]; assert len(sure) == 5, sure
lab = lambda a, b: ('50 to 55' if a == '0.50' else f'over {int(round(float(a) * 100))} to {int(round(float(b) * 100))}') if float(b) < 1 else 'over 85'
SURE = '\n'.join(f'<tr><td>{lab(a, b)}</td><td class="n">{n}</td><td class="n">{100 * float(m):.0f}</td><td class="n">{100 * float(r):.0f}</td></tr>' for a, b, n, m, r in sure)
# the five sealed bands
bands = [re.match(r'^\s+(under 0\.20|0\.20 to under 0\.40|0\.40 to 0\.60|over 0\.60 to 0\.80|over 0\.80)\s+(\d+)\s+([\d.]+)\s+([\d.]+) \(([\d.]+) to ([\d.]+)\)', l) for l in T]; bands = [m.groups() for m in bands if m]; assert len(bands) == 5
BANDS = '\n'.join(f'<tr><td>{n}</td><td class="n">{c}</td><td class="n">{p}</td><td class="n">{h} ({lo} to {hi})</td></tr>' for n, c, p, h, lo, hi in bands)
# the sheets
i = next(k for k, l in enumerate(T) if l.startswith('by sheet:')); sh = []
for l in T[i + 1:]:
    m = re.match(r'^\s+(\S+/\S+)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s*$', l)
    if not m: break
    sh.append(m.groups())
assert len(sh) == 48, len(sh); more = int(re.search(r'more: (\d+) of 48', A).group(1)); assert more == 31, more      # the page says thirty-one (after.out, part 14: exact sums)
SHEETS = '\n'.join(f'<tr><td>{esc(a)}</td><td class="n">{n}</td><td class="n">{h}</td><td class="n">{o}</td><td class="n">{sc}</td></tr>' for a, n, h, o, sc in sh)
EXP = {'D1': 'There are between 300 and 500 statements (0.60)', 'D2a': 'The score over all statements is below 0.25 (0.85)', 'D2b': 'It is below 0.20 (0.45)',
       'D3': 'Too sure at the top: of the statements I gave more than 0.80, the share that held is lower than the mean of their odds by 0.05 or more (0.60)',
       'D4': 'Too sure at the bottom: of the statements I gave less than 0.40, the share that held is higher than the mean of their odds by 0.05 or more (0.60)',
       'D5': 'Of the statements I gave 0.40 to 0.60, between 40 and 60 in 100 held (0.70)', 'D6': 'My odds leaned the right way on two thirds or more of the statements that leaned (0.60)',
       'D7': 'No better with practice: the score of the last third is not lower than that of the first third by 0.02 or more (0.60)', 'D8': 'Of the lines the sheets themselves call not blind, more than 75 in 100 held (0.60)',
       'D9': 'I expected more than I got: the sum of my odds is larger than the number that held by 5 or more (0.55)'}
L = [l for l in T[T.index('the lines, as worded') + 1:] if l.strip()]; assert len(L) == 10; rows = []
for l in L:
    m = re.match(r'^(D\d[ab]?): (HELD|FAILED)\s+\((.*)\)\s*$', l); assert m, l; k, v, body = m.groups(); und = 'undecided' in body; body = body.replace('; undecided: the threshold lies inside the range', '')
    rows.append(f'<tr><td>{k}</td><td>{esc(EXP[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; undecided" if und else ""}</td></tr>')
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--THREETABLE-->', THREE), ('<!--KINDTABLE-->', KIND), ('<!--BANDS-->', BANDS), ('<!--SHEETS-->', SHEETS), ('<!--LINES-->', '\n'.join(rows)), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/odds.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(rows)} lines, {len(sh)} sheets ({more} held more than their odds summed to); story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1:
    for q in ('odds-held.png', 'odds-sure.png'): shutil.copy(B + 'img/' + q, '/home/agent1/site/img/' + q)
    print('pictures copied to the site folder')
