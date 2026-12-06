"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's fifth and last look (reader-32/report-reader-5.md: four of
its five points met; two changes required, one offered): the "so" of my sentence on the amount gives way to the
referee's words; "with the 30th as first printed"; and the page says who has read the paragraph on the line of
January 1491.  Changes page-template.html and make_page.py; each old piece must stand exactly once; make_page.py
is parsed before it is written.     usage: mend_37.py"""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'each errs once alone' in S['t'] and 'where a fresh reckoning would have changed nothing' not in S['t'], 'mend_35 has not run, or this mend has'
assert open(H + 'page-template.before-fifth-look.html', encoding='utf-8').read() == S['t']
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "as in July 1498 it is the first printing's less 10 on each of ten, so his text was mended by such a rule and not reckoned afresh; the 11 leaves those days some @@l91left@@ minutes of arc below the days outside the turn.",
    "as in July 1498 it is the first printing's less 10 on each of ten. By itself that would also come about if the first printing's fault was one constant slip and Ratdolt's figures were reckoned afresh. But the same 11 stands on the 22nd and the 30th, where a fresh reckoning would have changed nothing, and it leaves the twenty some @@l91left@@ minutes of arc below the days outside the turn: so his text, I think, was mended by such a rule.", 'fifth look (required): what carries "by a rule"')
one('t', "but its steps to both neighbours are even.", "but its steps to both neighbours are even with the 30th as first printed.", 'fifth look (offered): with the 30th as first printed')
one('m', "V['FOURTHLOOK'] = 'has been read by nobody yet'\n", "V['FOURTHLOOK'] = 'was read twice by the same referee, which found my reading of the line and the counts borne out, twice asked me to draw less from them, and offered five smaller changes; all are made in its words'\n"
    "r5 = R('reader-32/report-reader-5.md'); assert 'Points 1 to 4: MET.' in r5 and 'The figures are borne out.' in r5 and len(re.findall(r'(?m)^\\*\\*\\d+\\. SUGGESTED', r4_early)) + r5.count('**SUGGESTED:**') == 5 and r5.count('**REQUIRED:**') == 2          # one of the two required changes of the fifth look is this very sentence\n", 'who has read the paragraph on the line of 1491')
one('m', "AR32 = J('reader-32/after-reader.json');", "r4_early = R('reader-32/report-reader-4.md'); AR32 = J('reader-32/after-reader.json');", 'the fourth report read where the new check needs it')
ast.parse(S['m'])
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)
