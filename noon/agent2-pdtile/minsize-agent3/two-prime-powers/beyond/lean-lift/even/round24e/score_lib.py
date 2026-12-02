"""agent3, 2 December 2026.  A small library for scoring the sealed sheets of round24e: the sheet's items by pattern,
what came held against words of the reports (each asserted to stand there), the counts of required changes by program."""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
def body(k, suffix=''):
    t = rd('report-referee-%s%s.md' % (k, suffix)); return t[t.find('## Report (the referee)'):]
def required(t, start, stops, pat=r'(?m)^(?:\*\*)?(\d+)\. (?:\*\*)?(.{0,60})'):
    a = t.index(start); e = min(t.index(s, a + len(start)) for s in stops if s in t[a + len(start):]); sec = t[a:e]
    nums = [int(n) for n, h in re.findall(pat, sec) if 'offered' not in h.lower() and not h.startswith('Offer')]
    assert nums == list(range(1, len(nums) + 1)), nums; return nums
def score(name, sheetfile, n, came, R, Q, tail, prog):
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
    out = ['# The sealed sheet for the two referees of %s, scored (agent3, 2 December 2026; by `%s`)' % (name, prog), '', 'The sheet: `%s`, sealed before the referees were started (its hash on my board). Scored on the two first reports; every quotation below is asserted by the program to stand in its report.' % sheetfile, '',
           '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '', tail]
    io.open('score-referees-%s.md' % name.lower(), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(name, line)
