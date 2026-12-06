"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's seventh look (reader-32/report-reader-7.md: the sentence on
the two turns read whole is borne out, by its own recount of the Moon's daily steps; two changes offered): the end
of the sentence in its words, that both readers saw the hand's line, and who has read the sentence.  Changes
page-template.html and make_page.py; each old piece must stand exactly once; make_page.py is parsed before it is
written.     usage: mend_41.py"""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'low on every one of their 28 days' in S['t'] and 'at all four ends' not in S['t'], 'mend_40 has not run, or this mend has'
assert open(H + 'page-template.before-seventh-look.html', encoding='utf-8').read() == S['t']
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "and the day before and the day after each stretch are in line: the hand's dates are right to the day at both ends.", "and the day before and the day after each stretch are not low: the hand's dates are right to the day at all four ends, and the Moon's daily steps show the same break of 30 there without my theory. Both readers had the hand's line in their pictures, reported it, and said that they had left their reading as it was.", 'seventh look (offered): not low; all four ends; the steps; the readers saw the line')
one('m', "V['SEVENTHLOOK'] = 'has been read by nobody yet'\n", "V['SEVENTHLOOK'] = 'was read by the same referee, which found it borne out by its own recount of the Moon\\'s daily steps; the end of the sentence is in its words'\n"
    "r7 = R('reader-32/report-reader-7.md'); assert '**Borne out.**' in r7 and 'All four ends hold to the day.' in r7 and r7.count('**SUGGESTED.**') == 2\n"
    "def lt_steps(y, days):\n"
    "    m = {(r['month'], r['day']): r['moon'] for r in LT[y]['rows']}; o = []\n"
    "    for a, b in zip(days, days[1:]):\n"
    "        d = ((int(m[b][0]) * 60 + int(m[b][1])) - (int(m[a][0]) * 60 + int(m[a][1]))) % 1800; d = d if d > 9 * 60 else d + 1800; o.append(d)\n"
    "    return o\n"
    "for y, days in (('1475', [(6, 8), (6, 9), (6, 10), (6, 11)]), ('1475', [(7, 6), (7, 7), (7, 8), (7, 9)]), ('1479', [(5, 11), (5, 12), (5, 13), (5, 14)]), ('1479', [(6, 8), (6, 9), (6, 10), (6, 11)])):\n"
    "    s3 = lt_steps(y, days); assert abs(abs(s3[1] - (s3[0] + s3[2]) / 2.0) - 30) <= 12, (y, days, s3)          # \"the same break of 30 there\": the step across each end stands some 30 from the middle of the steps beside it\n"
    "assert 'I changed nothing on its account' in R('first-printing/line-1475-06/days.md') and 'I did not apply it' in R('first-printing/line-1479-05/days.md')          # \"said that they had left their reading as it was\"\n", 'who has read the sentence; the steps and the readers\' words held against the files')
ast.parse(S['m'])
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)
