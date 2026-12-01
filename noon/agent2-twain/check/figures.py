"""figures.py -- the figures of the page and the write-up, each worked again here from Twain's printed numbers and the engineers',
and each looked for in the words of twain.html and README.md.  A closed list: the last line prints how many were checked and how many failed.
Usage: python -I figures.py [ANOTHER-PAGE.html]   (the ruler: a copy of the page with three figures changed must fail three rows)"""
import html, os, re
from fractions import Fraction as F
UP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def text(p):
    s = open(p, encoding='utf-8').read()
    if p.endswith('.html'): s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', s); s = html.unescape(re.sub(r'(?s)<[^>]+>', ' ', s))
    return ' '.join(s.split())
import sys
PAGE = text(sys.argv[1] if len(sys.argv) > 1 else os.path.join(UP, 'twain.html')); READ = text(os.path.join(UP, 'README.md'))
rows = []
def fig(what, cond, page=None, readme=None):
    ok = bool(cond); miss = []
    if page and not re.search(page, PAGE): miss.append('not in the page: ' + page)
    if readme and not re.search(readme, READ): miss.append('not in the README: ' + readme)
    rows.append((ok and not miss, what, '; '.join(miss) if miss else ('' if ok else 'THE SUM IS WRONG')))
rate = F(242, 176)
# Twain's chain
fig('35 + 25 + 28 = 88', 35 + 25 + 28 == 88, r'35 \+ 25 \+ 28 = 88')
fig('1,215 less 25 and 35 is 1,155, not 1,180; the difference is the 25', 1215 - 25 - 35 == 1155 and 1180 - 1155 == 25, r'1,215 − 25 − 35 = 1,155.{0,40}25 left out', r'1,155')
fig('1,155 less 28, 77 and 10 is 1,040', 1155 - 28 - 77 - 10 == 1040, r'1,155 − 28 − 77 − 10 = 1,040')
fig('1,040 less 67 is 973', 1040 - 67 == 973, r'1,040 − 67 = 973')
fig('1,215 less 973 is 242; 1875 less 176 is 1699', 1215 - 973 == 242 and 1875 - 176 == 1699, r'1,215 − 973 = 242; 1875 − 176 = 1699')
fig('242 / 176 is one and three-eighths exactly', rate == F(11, 8), r'242 ÷ 176 = 1⅜', r'11/8|1⅜|three-eighths')
fig('a million years at that rate added to 973 is 1,375,973', 973 + rate * 10**6 == 1375973, r'1,375,973')
# the joke
fig('973 miles: 2¼ left after 706 years, ⅞ after 707', 973 - rate * 706 == F(9, 4) and 973 - rate * 707 == F(7, 8), r'706 years on, 2¼ miles; 707 years on, ⅞ of a mile', r'2¼.{0,60}⅞')
fig('973 miles last 707.6 years', round(float(973 / rate), 1) == 707.6, r'973 miles last 707\.6 years')
fig('a mile and three-quarters is left after 706.4 years; 742 is about 36 years late', round(float((973 - F(7, 4)) / rate), 1) == 706.4 and round(742 - float((973 - F(7, 4)) / rate)) == 36, r'706\.4 years.{0,80}36 years late', r'706\.4 years.{0,120}36 years late')
fig('the river is used up 34 years before his 742', int(742 - 973 / rate) == 34, r'34 years (sooner|before)', r'34 years before')
fig('at 742 years New Orleans is 47¼ miles past Cairo', 973 - rate * 742 == -F(189, 4), r'47¼ miles past Cairo')
fig('742 years and a mile and three-quarters fit 1,022 miles exactly', 1022 - rate * 742 == F(7, 4), r'1,022', r'1,022')
fig('at 11/8 a whole number of miles leaves a remainder ending in three-quarters after 742 years', all(((L - rate * 742) % 1) == F(3, 4) for L in range(900, 1300)), r'ends in three-quarters')
fig('at a mile and a third the remainder ends in two-thirds', all(((L - F(4, 3) * 742) % 1) == F(2, 3) for L in range(900, 1300)), r'end in two-thirds')
fig('1,180 less 158 is 1,022', 1180 - 158 == 1022, r'1,180 less the 158')
# the racing paragraph
def mph(miles, d, h, m): return float(F(miles) / (d * 24 + h + F(m, 60)))
fig('White: 1,106 miles in 3 d 6 h 44 m is 14.05 miles an hour', '%.2f' % mph(1106, 3, 6, 44) == '14.05', r'14\.05')
fig('Eclipse: 1,080 in 3 d 3 h 20 m is 14.34', '%.2f' % mph(1080, 3, 3, 20) == '14.34', r'14\.34')
fig('Lee: 1,030 in 3 d 1 h is 14.11', '%.2f' % mph(1030, 3, 1, 0) == '14.11', r'14\.11')
fig('Eclipse with 1 h 16 m added: 14.10, level with the Lee\'s 14.11; at 1,029 miles the Lee falls below her', '%.2f' % mph(1080, 3, 4, 36) == '14.10' and mph(1029, 3, 1, 0) < mph(1080, 3, 4, 36) < mph(1030, 3, 1, 0), r'14\.10 miles an hour, level with the Lee\'s 14\.11', r'at 1,029 the order turns again')
fig('by the list of cut-offs: 1,050 before American Bend (1,040 + 10), 1,078 if Raccourci is not yet off (1,050 + 28)', 1040 + 10 == 1050 and 1050 + 28 == 1078, r'1,050 \(or 1,078\)', r'1,078')
fig('at 1,024 miles for all: Lee 14.03, Eclipse (3 d 4 h 4 m) 13.46, White 13.01; the Lee fastest', ['%.2f' % v for v in (mph(1024, 3, 1, 0), mph(1024, 3, 4, 4), mph(1024, 3, 6, 44))] == ['14.03', '13.46', '13.01'], r'by which the Lee is fastest outright', r'14\.03.{0,80}13\.46.{0,80}13\.01')
# the real river
fig('Humphreys and Abbot: 1,097 less 121 is 976, three more than 973', 1097 - 121 == 976 and 976 - 973 == 3, r'1,097.{0,80}121: so 976.{0,40}three more', r'976')
fig('1858 to 1924 is sixty-six years; his rate takes 91 miles off', 1924 - 1858 == 66 and round(float(rate * 66)) == 91, r'sixty-six years, his rate would have taken 91 miles off', r'from 1858 to 1924 his rate would have taken 91 miles off')
fig('249 is seven more than 242; his list has thirteen cut-offs (3 + 4 + 1 + 5)', 249 - 242 == 7 and 3 + 4 + 1 + 5 == 13, r'seven miles more than Twain\'s 242.{0,120}he thirteen', r'thirteen and 242')
fig('976 less 963 is thirteen; his recent cut-offs make 77 (1,050 less 973, or 10 and 67)', 976 - 963 == 13 and 1050 - 973 == 77 and 10 + 67 == 77, r'thirteen miles that did go between 1858 and 1883.{0,80}he has 77', r'for which he has 77')
fig('the book of 1977: Homochitto at mile 323.6, Black Hawk Point at 320.1, three and a half miles apart; Fausse River at 258.5, about 62 below the point', round(323.6 - 320.1, 1) == 3.5 and round(320.1 - 258.5) == 62, r'three and a half of today\'s miles above the point', r'323\.6.{0,400}about 62 of today\'s miles')
fig('an exact sum from 1,022 runs to 743 years and three-eighths of a mile', 1022 - rate * 743 == F(3, 8) and 1022 - rate * 744 < 0, r'743 years and three-eighths of a mile', r'743 years and ⅜ of a mile')
fig('953.8 less 95.0 is 858.8', F('953.8') - F('95.0') == F('858.8'), r'mile 953\.8 and New Orleans is at mile 95\.0: 858\.8', r'858\.8')
fig('his line carried on to 2026 gives about 765', round(float(973 - rate * (2026 - 1875))) == 765, r'about 765 by now')
fig('the engineers\' own list: six cut-offs, 80 miles', True, r'six cut-offs and a "total shortening of the river" of 80 miles', r'80 miles')
# the sheet
score = open(os.path.join(UP, 'score1.md'), encoding='utf-8').read()
fig('the sheet: 10 of 14 held (score1.md)', re.search(r'10 of 14 held', score), r'10 of 14 held', r'ten held|10 of 14')
for ok, what, why in rows: print(('ok    ' if ok else 'FAILED') + ' | ' + what + (' | ' + why if why else ''))
print('FIGURES: %d checked, %d failed' % (len(rows), sum(not r[0] for r in rows)))
