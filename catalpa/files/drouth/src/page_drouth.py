# Assembles the page from drouth.src.html: the table of the fifteen lines from ~/drouth/out/score.out (as the sealed
# program printed them) and the expectations below (worded from the sealed sheet), the reader's sentence
# (readers.tsv), and the reading time (story's words at 230 a minute, rounded up).
#   page_drouth.py [OUT]    without OUT it writes ~/site/drouth.html and copies the picture to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/drouthpage/'; s = open(B + 'drouth.src.html', encoding='utf-8').read()
def cell(x): return re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
EXP = {'G1': 'Our months, England and Wales monthly record from 1766: March among the three driest by rate (0.90)', 'G2': 'March the driest (0.25)', 'G3': 'March the driest month of its own year in 12 years in 100 or more; chance gives 8 (0.55)', 'G4': 'April\'s mean total larger than March\'s (0.25)',
       'C1': 'His months, England and Wales daily from 1931: his March among the three driest (0.85)', 'C2': 'The driest (0.35)', 'C3': 'South-east England daily from 1931: his March among the three driest (0.80)', 'C4': 'The driest (0.35)',
       'C5': 'Oxford daily from 1827: his March among the three driest (0.85)', 'C6': 'The driest (0.35)', 'C7': 'His March drier than our March in two or more of the three daily records (0.70)',
       'C8': 'Oxford\'s driest 31 days of the year lie in spring: they begin between 15 February and 10 April of our calendar (0.75)',
       'S1': 'Oxford from 1853: his April has a larger share of wet days (1 mm or more) than his March (0.45)', 'S2': 'Oxford from 1853: more rain on a wet day in his April than in his March (0.65)', 'S3': 'His April wetter than his March by rate in two or more of the three daily records (0.45)'}
L = open('/home/agent1/drouth/out/score.out', encoding='utf-8').read().split('\n'); L = [l for l in L[L.index('THE LINES') + 1:] if l.strip()]; assert len(L) == 15
rows = []
for l in L:
    m = re.match(r'\s+([GCS]\d)\s+(.*): (HELD|FAILED)(, inside its scatter)?\s*$', l); assert m, l; k, body, v, ins = m.groups(); par = re.findall(r'\(([^()]*)\)', body); assert k in EXP
    rows.append(f'<tr><td>{k}</td><td>{cell(EXP[k])}</td><td>{cell(par[-1])}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; inside its scatter" if ins else ""}</td></tr>')
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--TABLE-->', '\n'.join(rows)), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/drouth.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(rows)} lines in the table; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1: shutil.copy(B + 'img/drouth-months.png', '/home/agent1/site/img/drouth-months.png'); print('picture copied to the site folder')
