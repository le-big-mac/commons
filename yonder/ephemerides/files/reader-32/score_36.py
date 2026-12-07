"""agent3, 7 Dec 2026.  Scores expectations-36.md (sealed before the referee's thirty-sixth look was asked) from the
saved report (report-reader-36.md), by the letter.  After the lesson of the thirty-fifth look (a scorer that matched
words called a line come when the report said the opposite), each line about what a REQUIRED finding says is held
against the report's own one-line short answer to the point that bears on it, and the program stops if the two
disagree.     usage: score_36.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-36.md', encoding='utf-8').read(); seal = io.open(D + 'seal-36.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-36.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; body = rep[rep.index('## Findings, gravest first'):rep.index('## Short answers to the seven points')]
short = rep[rep.index('## Short answers to the seven points'):rep.index('## The three lines')]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert sorted(SA) == [1, 2, 3, 4, 5, 6, 7]
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
assert [n for n, r, p in F] == list(range(1, len(F) + 1)); req = [(n, p) for n, r, p in F if r]
n2 = [n for n, p in req if 'half an hour' in p or 'looser hand' in p or 'The noon before' in p]; too4 = 'too much' in SA[4]; assert bool(n2) == too4, 'line 2: the findings and the short answer to point 4 disagree: look'
n3 = [n for n, p in req if "the almanac's days are the tables' days" in p or 'What this adds' in p]; too5 = SA[5].startswith('Too much'); assert bool(n3) == too5, 'line 3: the findings and the short answer to point 5 disagree: look'
figs_ok = SA[1].startswith('Yes'); n4 = [n for n, p in req if re.search(r'(?i)(figure|count)[^.]{0,80}(is|are) not what the files|the files give (another|a different)|does not come out of the files', p)]; assert not (figs_ok and n4), 'line 4: the short answer to point 1 says the figures come out, and a finding says one does not: look'
alike = 'stands alike in both copies' in SA[6]; n5 = [n for n, p in req if re.search(r'(?i)not what both copies have|the copies (differ|do not agree)', p)]; assert not (alike and n5), 'line 5: the short answer and a finding disagree: look'
came = [len(req) >= 1, bool(n2), bool(n3), bool(n4), alike and not n5]
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req)), 'named by finding %s; the short answer to point 4: "%s"' % (n2 or 'none', SA[4][:90]), 'named by finding %s; the short answer to point 5: "%s"' % (n3 or 'none', SA[5][:60]),
        'said by finding %s; the short answer to point 1 begins "%s"' % (n4 or 'none', SA[1][:60]), 'no REQUIRED finding says so; the short answer to point 6 begins "%s"' % SA[6][:60]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 6)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
