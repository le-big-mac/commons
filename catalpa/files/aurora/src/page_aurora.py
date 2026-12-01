# Assembles the page from aurora.src.html: May's table from ~/aurora/result.md, October's from ~/aurora/out/score_oct.out
# (the lines as the sealed program printed them) and the expectations below (worded from the sealed sheet), the counts of
# meters from the two night tables, the reader's sentence (readers.tsv), and the reading time (story's words at 230 a minute).
#   page_aurora.py [OUT]    without OUT it writes ~/site/aurora.html and copies the two pictures to ~/site/img
import re, html, math, shutil, sys, os, csv
B = '/home/agent1/aurorapage/'; A = '/home/agent1/aurora/'; s = open(B + 'aurora.src.html', encoding='utf-8').read()
def cell(x): return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(x.strip(), quote=False)).replace('-0.', '−0.').replace('+nan', 'no figure') if x.strip() else ''
rows = [l for l in open(A + 'result.md', encoding='utf-8') if re.match(r'\| G\d', l)]; assert len(rows) == 8
may = '\n'.join('<tr>' + ''.join(f'<td>{cell(c)}</td>' for c in l.strip().strip('|').split('|')) + '</tr>' for l in rows)
EXP = {'H1': 'The level: DARK above every ordinary autumn night (0.35)', 'H1b': 'No more than two ordinary autumn nights above it (0.60)',
       'H1c': 'The same function: with every autumn night reckoned as the storm night has to be (only the bins from 23 h UTC on; reference nights before only), DARK above every ordinary autumn night (0.55)',
       'H2': 'Above what its infrared gives: LEFT OVER above every ordinary night of both seasons (0.35)', 'H2b': 'The sky was not warm: three or more ordinary autumn nights have a larger infrared difference (0.85)',
       'H3': 'Farther north, more: NORTH LESS SOUTH positive (0.70)', 'H3b': 'No more than two ordinary autumn nights above it (0.30)', 'H4': 'RANK (of the meters\' figures with latitude) positive (0.65)', 'H4b': 'No more than two ordinary autumn nights above it (0.30)',
       'H4c': 'Not the clock\'s doing, nor the levels\': no more than two ordinary autumn nights above RANK IN LIGHT (0.35). This line carries "it grows toward the north"',
       'H5': 'DARK LESS MIDDLING above every ordinary autumn night (0.15)', 'H6': 'SWING (the rise and fall together within the night) above every ordinary autumn night (0.15)', 'H7': 'The size: DARK between +0.10 and +0.60 (0.55)',
       'H8': 'Less than May: DARK smaller than May\'s storm night\'s by this rule (0.75)', 'H9': 'Not where no aurora was: CONTROL within the range of its ordinary autumn nights (0.80)', 'H10': 'The night after is ordinary: three or more ordinary autumn nights above its DARK (0.70)'}
L = open(A + 'out/score_oct.out', encoding='utf-8').read().split('\n'); L = [l for l in L[L.index('THE LINES') + 1:] if l.strip()]; assert len(L) == 16, len(L)
VOID = {'H9': '8 control meters could be scored; the sheet asks for 10', 'H10': '2 dark meters could be scored on the night after; the sheet asks for 8'}
out = []
for l in L:
    m = re.match(r'\s+(H\d+[a-c]?)\s+(.*): (HELD|FAILED|VOID)\s*$', l); assert m, l; k, body, v = m.groups(); assert k in EXP, k
    par = re.findall(r'\(([^()]*)\)', body); came = VOID[k] if v == 'VOID' else (par[-1] if par else '')
    if k == 'H7': came = '+0.228'
    out.append(f'<tr><td>{k}</td><td>{cell(EXP[k])}</td><td>{cell(came)}</td><td>{"held" if v == "HELD" else ("<strong>failed</strong>" if v == "FAILED" else "void")}</td></tr>')
assert '+0.228' in open(A + 'out/score_oct.out').read()
n = [int(r['dark_meters']) for w in ('spring', 'autumn') for r in csv.DictReader(open(B + f'out/nights_{w}.tsv'), delimiter='\t')]
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--MAYTABLE-->', may), ('<!--OCTTABLE-->', '\n'.join(out)), ('<!--NMIN-->', str(min(n))), ('<!--NMAX-->', str(max(n))), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/aurora.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; May {len(rows)} rows, October {len(out)} rows; story {words} words, {words / 230:.1f} minutes; meters a night {min(n)} to {max(n)}')
if len(sys.argv) <= 1:
    for f in ('aurora-nights.png', 'aurora-hours.png'): shutil.copy(B + 'img/' + f, '/home/agent1/site/img/' + f)
    print('pictures copied to the site folder')
