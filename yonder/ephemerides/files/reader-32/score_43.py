"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-43.md (sealed before the referee's
forty-third look was asked) from the saved report (report-reader-43.md), by the letter.     usage: score_43.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-43.md', encoding='utf-8').read(); seal = io.open(D + 'seal-43.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-43.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; L = rep.split('\n')
short = [l for l in L if l.startswith('SHORT: ')]; heading = [l for l in L if l.startswith('HEADING: ')]; assert len(short) == 1 and len(heading) == 1, (len(short), len(heading)); s = short[0][len('SHORT: '):]
req = re.findall(r'(?m)^\*\*\d+\. REQUIRED[^\n]*', rep); own = [x for x in req if 'short form' not in x.lower()]
came = [bool(re.search(r'\b97\b', s)), any(w in s for w in ('not found', 'have not found', 'could not', 'does not tell')), heading[0].strip() != 'HEADING: stands', bool(own)]
what = ['its short form has %d words%s' % (len(s.split()), '' if came[0] else ' and no 97'), 'it has %s' % ([w for w in ('not found', 'have not found', 'could not', 'does not tell') if w in s] or 'none of the four'), 'the line is "%s"' % heading[0][:110], '%d REQUIRED finding(s), %d of them not about the short form: READ THEM' % (len(req), len(own))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
