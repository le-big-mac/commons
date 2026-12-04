# Assembles folio.html from folio.src.html: the tables from score_folio.out (sealed); the readers' sentence; the reading time.  It asserts the story's figures against the outputs.
#   page_folio.py [OUT]    without OUT it writes ~/site/folio.html and copies the pictures to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/folio/page/'; R = '/home/agent1/folio/out/'; s = open(B + 'folio.src.html', encoding='utf-8').read()
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
S = open(R + 'score_folio.out', encoding='utf-8').read(); A = open(R + 'after_folio.out', encoding='utf-8').read(); T = open(R + 'against_table.out', encoding='utf-8').read()
first = S.split('== Hinman\'s three words, verse lines only')[0]
def one(pat, text):
    m = re.search(pat, text, re.M); assert m, pat; return m.groups()
kinds = [('in one column', r'in the same column\s+([\d.]+)\s+\((\d+) of (\d+), ordered pairs\)', None), ('in the two columns of one page', r'in the two columns of one page\s+([\d.]+)\s+\((\d+) of (\d+)\)', 'S'),
         ('on either side of an ordinary page break', r'across a page break inside half a gathering\s+([\d.]+)\s+\((\d+) of (\d+)\)', 'B'), ('<strong>on either side of the middle of a gathering</strong>', r'across the middle of a gathering\s+([\d.]+)\s+\((\d+) of (\d+)\)', 'M'),
         ('on either side of the end of a gathering', r'across the end of a gathering\s+([\d.]+)\s+\((\d+) of (\d+)\)', 'Q')]
npairs = dict(re.findall(r'([SBMQ]) (\d+)', one(r'pairs of them by kind \(regular gatherings; O: page breaks in the others\): (.*)$', first)[0]))
rows = []; val = {}
for nm, pat, k in kinds:
    d, a, b = one(pat, first); val[k or 'W'] = float(d); rows.append(f'<tr><td>{nm}</td><td class="n">{100 * float(d):.0f}</td><td class="n">{npairs[k] if k else ""}</td></tr>')
KIND = '\n'.join(rows)
assert [round(100 * val[k]) for k in ('W', 'S', 'B', 'M', 'Q')] == [15, 18, 26, 43, 20], val
EXP = {'P1': 'The disagreement across the middle of a gathering (M) is higher than between the two columns of one page (S) (0.88)', 'P2': 'It is higher by 0.05 or more (0.75)',
       'P3': 'The disagreement across an ordinary page break (B) is higher than S (0.70)', 'P4': 'M is higher than B (0.80)', 'P5': 'The disagreement across the end of a gathering (Q) is higher than B (0.70)',
       'P6': 'For the twelve other words taken together, M is higher than S (0.70)', 'P7': "In verse lines alone (Hinman's three words), M is higher than S (0.82)",
       'P8': 'M less S is above nought in each of the three sections of the book (0.60)', 'P9': 'S differs from the disagreement of two tokens in one column by less than 0.03 (0.75)',
       'P10': 'M is higher than S for each of the three words taken alone (0.55)', 'P11': 'For the twelve other words taken together, M is higher than B (0.60)'}
lines = []; held = 0; clear = []
for k in EXP:
    v, body = one(rf'^{k}: (HELD|FAILED)\s+\((.*)\)\s*$', S); und = 'undecided' in body; body = re.sub(r'; undecided: .*$', '', body); held += v == 'HELD'
    if v == 'HELD' and not und and k not in ('P8', 'P10'): clear.append(k)
    lines.append(f'<tr><td>{k}</td><td>{esc(EXP[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; undecided" if und else ""}</td></tr>')
assert held == 9 and clear == ['P1', 'P2', 'P3', 'P4', 'P7'], (held, clear)
# the story's figures, each against its output line
assert 'M less B (regular gatherings): +0.168 (+0.060 to +0.286)' in first and 'Q less B (regular gatherings): -0.066 (-0.146 to +0.020)' in first and 'S less the same column (regular gatherings): +0.034 (+0.015 to +0.055)' in first
assert 'M less B (regular gatherings): +0.189 (+0.022 to +0.355)' in S and 'M less B (regular gatherings): +0.040 (-0.003 to +0.086)' in S and 'M less S (regular gatherings): +0.036 (-0.003 to +0.079)' in S
assert 'comedies: M 0.557, S 0.249' in S and 'histories: M 0.562, S 0.121' in S and 'tragedies: M 0.207, S 0.127' in S and 'tragedies +0.080 (-0.053 to +0.259)' in S
assert 'do/doe +0.242 (+0.100 to +0.390); go/goe +0.192 (-0.007 to +0.387); here/heere +0.305 (+0.170 to +0.469)' in S and '105477 lines; 71 regular gatherings' in S
assert re.search(r'the two halves of one gathering\s+0\.427 \(0\.376 to 0\.480\)', A) and re.search(r'neighbours in the text\)\s+0\.344 \(0\.283 to 0\.407\)', A) and 'over the 65: +0.083 (+0.021 to +0.148)' in A
assert 'histories: 0.580; 0.352' in A and 'comedies: 0.465; 0.472' in A and 'tragedies: 0.315; 0.194' in A and 'differ by 0.5 or more in 20' in A and '65; they differ by 0.5 or more in 5' in A
assert '0-10: 156  10-20: 48' in A and '80-90: 43  90-100: 75   (473 pages)' in A and 'pages 1 apart inside one half: 0.255' in A and 'pages 5 apart inside one half: 0.337' in A
assert 'pages 6 and 7 (one forme): 0.400' in A and 'pages 1 and 12: 0.500' in A and 'page 12 and page 1 of the next gathering: 0.269' in A
assert 'the whole book  M less Q +0.234 (+0.078 to +0.385); Q less S +0.015 (-0.069 to +0.113); Q less B -0.066 (-0.146 to +0.020)' in A and 'comedies        M less Q +0.319 (+0.102 to +0.515)' in A and 'histories       M less Q +0.497 (+0.145 to +0.746)' in A and 'tragedies       M less Q -0.010 (-0.192 to +0.211)' in A and 'Q less B -0.178 (-0.243 to -0.080)' in A
assert 'comedies: 24 gatherings; 0.460 less 0.472 = -0.012 (-0.105 to +0.069)' in A and 'histories: 18 gatherings; 0.575 less 0.352 = +0.223 (+0.099 to +0.359)' in A and 'tragedies: 23 gatherings; 0.317 less 0.194 = +0.123 (+0.022 to +0.236)' in A
assert 'the histories: the two halves differ in index by 0.5 or more in 13 of 20 gatherings; a second half and the next first half differ by less than 0.5 in 16 of 18' in A
assert 'doe with goe   : 195 pages; correlation +0.81' in A and 'doe with heere : 251 pages; correlation -0.52' in A
assert 'pages of A or B: 267; A above one half on 67 of 67; B below one half on 199 of 200; exactly at one half 1' in T
assert 'different men  28: A and B in  10, tokens differ 0.938 (76 of 81); another pair in  18, 0.623' in T and 'different men  20: A and B in   4, tokens differ 0.759 (22 of 29); another pair in  16, 0.343 (35 of 102)' in T and 'A and B in  36, tokens differ 0.844' in T and 'another pair in  93, 0.478' in T
assert 'different men (the man with most pages in each) in 14 of 20' in T and 'have the same man in 15 of 18' in T and 'of those, among the table\'s: 12' in T and 'tragedies: 311 pages; B 173, E 86, A 17, H1 13, I 6, H2 1' in T
assert round(100 * 28 / 63) == 44 and round(100 * 19 / 61) == 31 and round(100 * 113 / 653) == 17
assert 'Q less B (regular gatherings): -0.066 (-0.146 to +0.020)' in first and 'M 66' in first
assert 'the same man  798: 0.160' in T and 'different men  26: 0.538' in T and 'the same man  522: 0.177' in T and 'different men 129: 0.553' in T and 'the same man   37: 0.190' in T and 'different men  28: 0.717' in T and 'the same man   44: 0.111' in T and 'different men  20: 0.435' in T
assert 'at the middle of a gathering in 28 of 63; at the end of a gathering in 19 of 61; at other page breaks in 113 of 653' in T and 'different men in 42 of 71; a second half and the next first half in 22 of 65' in T
assert 'pages 6 and 7 have one man: 35 of 63; of those, the men change between pages 5 and 6 in 12 and between pages 7 and 8 in 8' in T
assert 'A :  67 pages; middle value 1.00; above one half on 67' in T and 'B : 200 pages; middle value 0.00; above one half on 0' in T and 'C :  64 pages; middle value 0.75; above one half on 50' in T and 'D :  26 pages; middle value 0.80; above one half on 22' in T and 'E :  62 pages; middle value 0.23; above one half on 5' in T
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--KINDTABLE-->', KIND), ('<!--LINES-->', '\n'.join(lines)), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/folio.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(lines)} lines; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1:
    for q in ('folio-histories.png', 'folio-book.png'): shutil.copy(B + 'img/' + q, '/home/agent1/site/img/' + q)
    print('pictures copied to the site folder')
