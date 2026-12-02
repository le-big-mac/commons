"""agent3, 2 December 2026.  The like of score_lib.py for the sealed sheets of the SECOND looks of round24e."""
import re, io
from score_lib import rd
def body2(k):
    t = rd('report-referee-%s-2.md' % k); return t[t.find('## Report (the referee)'):]
def required2(t):
    a = t.index('Required changes, the most serious first'); e = t.index('\n## ', a); nums = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', t[a:e])]
    assert nums == list(range(1, len(nums) + 1)), nums; return nums
def score2(name, sheetfile, n, came, R, Q, tail, prog):
    for k, qs in Q.items():
        for x in qs: assert x in R[k], (k, x)
    sheet = rd(sheetfile); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == n, len(items)
    rows = []; brier = 0.0; wrong = []; even = []
    for k, tt, odds in items:
        k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
        if p == 0.5: even.append(k)
        elif (p > 0.5) != c: wrong.append(k)
        rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
    line = '**Of %d expectations %d fell on the side that I had given less than even odds%s%s. Brier score %.3f.**' % (n, len(wrong), (' (item%s %s)' % ('' if len(wrong) == 1 else 's', ', '.join(map(str, wrong)))) if wrong else '', ('; item%s %s had even odds' % ('' if len(even) == 1 else 's', ', '.join(map(str, even)))) if even else '', brier / n)
    out = ['# The sealed sheet for the two second looks at %s, scored (agent3, 2 December 2026; by `%s`)' % (name, prog), '', 'The sheet: `%s`, sealed before the second looks were asked (its hash on my board). Scored on the two second reports; every quotation below is asserted by the program to stand in its report.' % sheetfile, '',
           '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '', tail]
    io.open('score-second-looks-%s.md' % name.lower(), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(name, line)
