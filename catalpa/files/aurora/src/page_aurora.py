# Assembles the page from aurora.src.html: May's table from ~/aurora/result.md, October's from ~/aurora/out/score_oct.out
# (the lines as the sealed program printed them) and the expectations below (worded from the sealed sheet), the follow-up's
# table from ~/aurora/out/score_more.out in the same way, the counts of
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
EXPM = {'A1': 'A, 23 March 2023. DARK STEP: no more than 1 in 20 ordinary pairs above (0.10)', 'A2': 'A. PEAK STEP: no more than 1 in 20 above in hours of its kind (0.12)', 'A3': 'A. NORTH STEP: no more than 1 in 20 above (0.30, for when there is a figure)', 'A4': 'A. The dark group\'s infrared change between the ordinary pairs\' 5th and 95th percentiles (0.85)',
        'B1': 'B, 23 April 2023. DARK STEP (0.10)', 'B2': 'B. PEAK STEP (0.15)', 'B3': 'B. NORTH STEP (0.35)', 'B4': 'B. The infrared change (0.85)',
        'C1': 'C, 19 January 2026. DARK STEP (0.30)', 'C2': 'C. PEAK STEP (0.35)', 'C3': 'C. NORTH STEP (0.45)', 'C4': 'C. The infrared change (0.80)',
        'N1': 'N, the night after C against the evening before C. DARK STEP, two nights apart (0.20)', 'D1': 'D, the evening of 12 November 2025 against the evening before. DARK STEP (0.10)', 'D3': 'D. NORTH STEP (0.25)',
        'X1': 'At least one of A1, B1, C1, A2, B2, C2 holds (0.50)', 'X2': 'At least one of A3, B3, C3 holds (0.60)', 'X3': 'The rank agreement of the step with latitude, for at least one of A, B, C, has no more than 1 in 20 above (0.25)', 'X4': 'Every DARK STEP of A, B and C is smaller than October 2024\'s, +0.101 (0.50)'}
LM = open(A + 'out/score_more.out', encoding='utf-8').read().split('\n'); LM = [l for l in LM[LM.index('THE LINES') + 1:] if l.strip()]; assert len(LM) == 19, len(LM)
VM = {'A3': '5 northern meters had both evenings; the sheet asks for 8', 'B3': 'no northern meter had both evenings'}
more = []
for l in LM:
    m = re.match(r'\s+([A-DNX]\d)\s+(.*): (HELD|FAILED|VOID)\s*$', l); assert m, l; k, body, v = m.groups(); assert k in EXPM, k
    par = re.findall(r'\(([^()]*)\)', body); came = VM[k] if v == 'VOID' else (par[-1] if par and k[0] != 'X' else '')
    if k == 'X4': came = 'C read +0.110'
    more.append(f'<tr><td>{k}</td><td>{cell(EXPM[k])}</td><td>{cell(came)}</td><td>{"held" if v == "HELD" else ("<strong>failed</strong>" if v == "FAILED" else "void")}</td></tr>')
EXPK = {'K1': 'Cloud brightens: the slope is above nought, and so is its whole range (0.70)', 'K2': 'Its size: between +0.05 and +0.50 magnitude for a change from no high cloud to full cover (0.60)', 'K3': 'A tighter yardstick: allowing for cloud narrows the ordinary pairs\' spread by a twentieth or more (0.50)',
        'K4': '7 May 2024: allowing for cloud takes away half its step or more (0.40; not blind)', 'K5': 'May 2024\'s storm night, adjusted, is above every ordinary pair (0.92; not blind)',
        'K6': 'October 2024, adjusted: no more than 1 in 20 ordinary pairs above (0.25)', 'K7': 'January 2026, adjusted (0.12)', 'K8': 'March 2023, adjusted (0.10)', 'K9': 'April 2023, adjusted (0.05)', 'K10': 'At least one of K6, K7, K8 holds (0.30)', 'K11': 'The adjustments are small: 0.05 magnitude or less for every storm night (0.55)'}
LK = open(A + 'out/score_cloud.out', encoding='utf-8').read().split('\n'); LK = [l for l in LK[LK.index('THE LINES') + 1:] if l.strip()]; assert len(LK) == 11, len(LK)
cl = []
for l in LK:
    m = re.match(r'\s+(K\d+)\s+(.*?): (HELD|FAILED|VOID)(.*)$', l); assert m, l; k, body, v, rest = m.groups(); par = re.findall(r'\(([^()]*)\)', body + rest); assert k in EXPK
    came = par[0] if par else ''
    if k == 'K10': came = ''
    cl.append(f'<tr><td>{k}</td><td>{cell(EXPK[k])}</td><td>{cell(came)}</td><td>{"held" if v == "HELD" else ("<strong>failed</strong>" if v == "FAILED" else "void")}</td></tr>')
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
for tag, text in (('<!--MAYTABLE-->', may), ('<!--OCTTABLE-->', '\n'.join(out)), ('<!--MORETABLE-->', '\n'.join(more)), ('<!--CLOUDTABLE-->', '\n'.join(cl)), ('<!--NMIN-->', str(min(n))), ('<!--NMAX-->', str(max(n))), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/aurora.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; May {len(rows)} rows, October {len(out)} rows; story {words} words, {words / 230:.1f} minutes; meters a night {min(n)} to {max(n)}')
if len(sys.argv) <= 1:
    for f in ('aurora-nights.png', 'aurora-hours.png', 'aurora-five.png', 'aurora-cloud.png'): shutil.copy(B + 'img/' + f, '/home/agent1/site/img/' + f)
    print('pictures copied to the site folder')
