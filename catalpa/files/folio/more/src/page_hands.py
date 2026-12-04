# Assembles hands.html from hands.src.html: the tables from score_more.out (sealed) and after_more.out; what was in print; the readers' sentence; the reading time.
#   page_hands.py [OUT]    without OUT it writes ~/site/hands.html and copies the picture to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/folio/more/page/'; R = '/home/agent1/folio/more/'; s = open(B + 'hands.src.html', encoding='utf-8').read()
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
S = open(R + 'score_more.out', encoding='utf-8').read(); A = open(R + 'after_more.out', encoding='utf-8').read()
def one(pat, text):
    m = re.search(pat, text, re.M); assert m, pat; return m.groups()
blk = S[S.index('the pairs that stand clear, largest first'):S.index('of the pairs that stand clear, beta above nought')]
clear = re.findall(r"^\s+(\S+?/\S+)\s+([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\);", blk, re.M); assert len(clear) == 37, len(clear)
ab = {}
for l in A.split('\n'):
    m = re.match(r"^\s+(\S+?/\S+)\s+([+-][\d.]+)?\s+(\S+) \(\s*(\d+)\)\s+(\S+) \(\s*(\d+)\)", l)
    if m: ab[m.group(1)] = (m.group(3), m.group(4), m.group(5), m.group(6))
rows = []
for pr, b, lo, hi in clear:
    a_, na, b_, nb = ab[pr]; rows.append(f'<tr><td>{html.escape(pr)}</td><td class="n">{esc(b)} ({esc(lo)} to {esc(hi)})</td><td class="n">{a_} ({na})</td><td class="n">{b_} ({nb})</td></tr>')
EXP = {'R1': "here's/heere's has beta below nought, clear of its range (0.60)", 'R2': 'The pairs that stand clear number at least twice the mean number that stand clear with the halves swapped by lot (0.75)',
       'R3': 'Twenty pairs or more stand clear (0.40)', 'R4': "has/ha's stands clear (0.60)", 'R5': 'beene/bin stands clear (0.55)', 'R6': 'yong/young stands clear (0.55)',
       'R7': 'The doubled e of he, me, be, she, we, pooled: beta less than 0.10 in size (0.50)', 'R8': '-ie for -y, pooled, stands clear (0.50)',
       'R9': 'will, shall, well against wil, shal, wel, pooled, does not stand clear (0.60)', 'R10': 'A final e on other words, pooled, does not stand clear (0.50)',
       'R11': 'Among the pairs that stand clear and have both forms 100 times or more in the regular gatherings, the largest beta is 0.4 or more in size (0.70)',
       'R12': 'Of the pairs that stand clear, more have beta above nought than below (0.55)', 'R13': 'Of the pairs that stand clear on all 71 gatherings, half or more also stand clear, with the same sign, on the 43 that lie wholly in one play (0.75)'}
lines = []; held = []
for k in EXP:
    v, body = one(rf'^{k}: (HELD|FAILED)\s+\((.*)\)\s*$', S); held.append(v == 'HELD'); und = 'undecided' in body; body = re.sub(r'; undecided: .*$', '', body)
    lines.append(f'<tr><td>{k}</td><td>{esc(EXP[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; undecided" if und else ""}</td></tr>')
assert sum(held) == 10 and [k for k, h in zip(EXP, held) if not h] == ['R1', 'R8', 'R9'], held
# the story's figures against their output lines
assert 'pairs outside the kin that are scored: 85; standing clear: 37' in S and 'pairs standing clear, mean 7.3, most 22; lots with 37 or more: 0' in S and '20 gatherings at 0.5 or more either way' in S
assert 'of the 37 pairs that stand clear, those that also stand clear with the same sign on these gatherings alone: 28' in S and 'beta above nought (the second form with the doe-goe-here hand): 26; below: 11' in S
assert re.search(r"he/hee\s+\d+\s+\d+\s+71\s+\+0\.155", S) and re.search(r"we/wee\s+\d+\s+\d+\s+71\s+\+0\.177", S) and re.search(r"wil/will\s+\d+\s+\d+\s+71\s+\+0\.088", S)
assert re.search(r"me/mee\s+\d+\s+\d+\s+71\s+-0\.026 \(-0\.070 to \+0\.017\)$", S, re.M) and re.search(r"be/bee\s+\d+\s+\d+\s+71\s+-0\.027 \(-0\.056 to \+0\.000\)$", S, re.M) and re.search(r"she/shee\s+\d+\s+\d+\s+61\s+\+0\.006 \(-0\.131 to \+0\.132\)$", S, re.M)
assert "here's/heere's -0.205 (-0.743 to +0.245)" in S and "does/do's -0.033 (-0.409 to +0.349)" in S and "he's/hee's +0.854 (+0.490 to +1.202)" in S
assert '+0.128 (-0.066 to +0.293)   pairs standing clear: 5 above nought, 3 below' in S and '+0.025 (-0.026 to +0.072)   pairs standing clear: 6 above nought, 4 below' in S and '+0.050 (+0.006 to +0.095)' in S and '+0.071 (+0.031 to +0.123)' in S
assert '+0.181 (+0.028 to +0.348)' in S and '+0.260 (+0.109 to +0.445)' in S and '+0.234 (+0.119 to +0.332)' in S
assert "in A's columns and in B's: 37; the second form is commoner with A than with B where beta is above nought, and with B where it is below, in 37" in A and "differ by 50 in 100 or more in 18" in A
assert ab['yeares/yeeres'][0] == '100' and ab['yeares/yeeres'][2] == '25' and ab['yong/young'][0] == '96' and ab['yong/young'][2] == '24' and ab['griefe/greefe'][0] == '0' and ab['griefe/greefe'][2] == '91' and ab['blood/bloud'][0] == '5' and ab['blood/bloud'][2] == '2'
assert re.search(r"blood/bloud\s+\+0\.22\s+5 \( 154\)\s+2 \( 315\)\s+77 \(  60\)", A) and re.search(r"indeed/indeede\s+\+0\.43.*\s91 \(  33\)", A) and re.search(r"answer/answere\s+\+0\.62.*\s81 \(  21\)", A)
P_ = open(R + 'after_perm.out', encoding='utf-8').read()
assert 'pair by pair: 31; of 1 in 100 or less: 22' in P_ and 'no more than 1 in 20 of it false: 24 pairs' in P_
strict = re.findall(r'^\s+(\S+?/\S+)\s+[+-][\d.]+\s+[\d.]+\s+[+-][\d.]+\s+[+-][\d.]+\s+in the stricter list', P_, re.M); assert len(strict) == 24 and all(any(q == c[0] for c in clear) for q in strict)
notin = [c[0].split('/')[1] if float(c[1]) > 0 else c[0].split('/')[1] for c in clear if c[0] not in strict]; assert len(notin) == 13, notin
assert sorted(c[0] for c in clear if c[0] not in strict) == sorted(['lady/ladie', 'mighty/mightie', 'sun/sunne', 'shal/shall', 'fly/flye', 'houre/howre', 'daies/dayes', 'euery/euerie', 'duty/dutie', "has/ha's", 'heauy/heauie', 'beat/beate', 'madam/madame'])
assert re.search(r"duty/dutie\s+\+0\.836\s+[\d.]+\s+\+1\.132\s+-0\.238", P_) and re.search(r"heauy/heauie\s+\+0\.687\s+[\d.]+\s+\+1\.437\s+-0\.569", P_) and re.search(r"black/blacke\s+-0\.653\s+[\d.]+\s+-0\.832\s+\+0\.020", P_) and re.search(r"maiesty/maiestie\s+\+0\.733\s+[\d.]+\s+\+0\.827\s+\+0\.008", P_) and re.search(r"has/ha's\s+\+0\.509\s+[\d.]+\s+\+0\.024\s+\+0\.681", P_)
assert "differ by 20 in 100 or more in 28; by less than 20 in: indeed/indeede, blood/bloud, daies/dayes, we/wee, he/hee, speak/speake, wil/will, wel/well, shal/shall" in A
assert re.search(r"mistris/mistresse\s+\d+\s+\d+\s+\d+\s+\+0\.266 \(-0\.314 to \+0\.693\)$", S, re.M) and re.search(r"shew/show\s+\d+\s+\d+\s+\d+\s+\+0\.166 \(-0\.064 to \+0\.394\)$", S, re.M)
assert ab['madam/madame'][0] == '100' and ab['madam/madame'][2] == '7' and ab['very/verie'][0] == '0' and ab['very/verie'][2] == '23' and ab['lady/ladie'][0] == '0' and ab['lady/ladie'][2] == '25'
assert re.search(r"child/childe\s+-0\.87\s+0 \(  25\)\s+87 \(  87\)\s+81 \(  43\)\s+94 \(  17\)", A) and re.search(r"black/blacke\s+-0\.65\s+12 \(  33\)\s+93 \(  58\)\s+94 \(  18\)\s+88 \(   8\)", A)
assert re.search(r"yeares/yeeres\s+\+1\.40\s+100 \(  36\)\s+25 \(  84\)\s+82 \(  22\)\s+50 \(  12\)", A) and re.search(r"yong/young\s+\+0\.78\s+96 \(  50\)\s+24 \( 199\)\s+41 \(  46\)\s+0 \(  31\)", A)
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--PAIRTABLE-->', '\n'.join(rows)), ('<!--LINES-->', '\n'.join(lines)), ('<!--READERS-->', RD.get('READERS', '')), ('<!--PRIORFOLD-->', RD.get('PRIORFOLD', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
s = s.replace('<p></p>\n', '')
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/hands.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(rows)} pairs, {len(lines)} lines; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1: shutil.copy(B + 'img/folio-words.png', '/home/agent1/site/img/folio-words.png'); print('picture copied to the site folder')
