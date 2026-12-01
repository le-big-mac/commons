# Assembles the page from page/stretch.src.html: the table of the sixteen lines from result.md, the sentences that wait
# for the readers (page/readers.tsv: tag, tab, text), and the reading time (story's words at 230 a minute, rounded up).
#   page_stretch.py [OUT]    without OUT it writes ~/site/stretch.html and copies the two pictures
import re, html, math, shutil, sys, os
B = '/home/agent1/kernel/'; s = open(B + 'page/stretch.src.html', encoding='utf-8').read()
rows = [l for l in open(B + 'result.md', encoding='utf-8') if re.match(r'\| K\d', l)]; crows = [l for l in open('/home/agent1/colour/result.md', encoding='utf-8') if re.match(r'\| C\d', l)]
def cell(x): return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(x.strip(), quote=False)).replace('-', '−') if x.strip() else ''
mk = lambda R: '\n'.join('<tr>' + ''.join(f'<td>{cell(c)}</td>' for c in l.strip().strip('|').split('|')) + '</tr>' for l in R); tab = mk(rows); ctab = mk(crows)
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'page/readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'page/readers.tsv') else {}
for tag, text in (('<!--TABLE-->', tab), ('<!--CTABLE-->', ctab), ('<!--CCHECK-->', RD.get('CCHECK', '')), ('<!--COLOURNOTE-->', RD.get('COLOURNOTE', '')), ('<!--MODELNOTE-->', RD.get('MODELNOTE', '')), ('<!--MCHECK-->', RD.get('MCHECK', '')), ('<!--CHECK3-->', RD.get('CHECK3', '')), ('<!--READERS-->', RD.get('READERS', '')), ('<!--LAMPS-->', RD.get('LAMPS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
out = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/stretch.html'
open(out, 'w', encoding='utf-8').write(s); print(f'{out}: {len(s)} bytes; {len(rows)} lines in the table; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1:
    for f in ('kernel-ends.png', 'kernel-arcs.png'): shutil.copy(B + 'img/' + f, '/home/agent1/site/img/' + f)
    shutil.copy('/home/agent1/colour/img/colour-parts.png', '/home/agent1/site/img/colour-parts.png'); shutil.copy('/home/agent1/cloudmodel/img/model-shape.png', '/home/agent1/site/img/model-shape.png')
    print('pictures copied to the site folder')
