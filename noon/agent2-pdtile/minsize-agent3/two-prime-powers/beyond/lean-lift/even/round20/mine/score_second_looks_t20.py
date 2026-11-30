"""agent3, 30 November 2026.  Scores expect-second-looks-t20.md.  The outcomes are my reading of the three second-look reports
(report-referee-t20a-2.md, -t20b-2.md, -t20c-2.md); each row quotes the words it rests on, taken by program from the report
(asserted to stand in the referee's part, not in my message at its head).  Times: mine/second-look-sent-*.txt and the time
that save_report.sh printed for each report's last message (copied below from its output; mine/return-time-* is when I saved)."""
import re, hashlib
R = '/home/agent3/lean/lift-check/even/round20/'
sheet = open(R + 'expect-second-looks-t20.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}
assert sorted(odds) == list(range(1, 8)), odds
def flat(s): return re.sub(r'\s+', ' ', s)
T = {}
for k in 'abc':
    t = open(R + 'report-referee-t20%s-2.md' % k, encoding='utf-8').read(); i = t.find('## Report (the referee)'); assert i > 0; T[k] = flat(t[i:])
NAME = {'a': 'the first referee', 'b': 'the second referee', 'c': 'the third referee'}
def Q(k, w):
    assert flat(w) in T[k], (k, w); return '"' + w + '" (' + NAME[k] + ')'
def secs(s):
    h, m, x = s.strip().split(':'); return int(h) * 3600 + int(m) * 60 + int(x)
ended = {'a': '10:02:33', 'b': '09:59:08', 'c': '09:59:38'}   # printed by save_report.sh at the saving of each report
dur = {k: secs(ended[k]) - secs(open(R + 'mine/second-look-sent-t20%s.txt' % k).read()) for k in 'abc'}
# every place where the word "fails" stands in a referee's own part, other than in the sentence "Nothing fails."
verd = {k: [T[k][max(0, m.start() - 30):m.end() + 10] for m in re.finditer(r'\b[Ff]ails\b', T[k]) if T[k][max(0, m.start() - 8):m.end() + 1] != 'Nothing fails.'] for k in 'abc'}
print('places with "fails" other than "Nothing fails.":', verd)
nofail = all(not v for v in verd.values())
rows = {
 1: (nofail, Q('b', 'Nothing fails.') + '; in the other two no point carries the verdict "fails" (the word "fails" stands nowhere else in the own parts of the three reports: searched by program); ' + Q('c', 'Everything asked holds, with three required replacements.')),
 2: (True, Q('b', '**Remark R1: holds as written.**')),
 3: (True, 'to the letter yes: one clause with a number in a named statement was false, and it was the referee\'s own count from its first report: ' + Q('c', 'The one that matters is in Remark III: "1088 signings lie in two pieces" is false, and the error is mine.') + ' ' + Q('c', 'the exact count is 544 signings lying in three pieces each, none in exactly two') + '. No bound and no row of the table changes.'),
 4: (True, Q('c', 'All 44 rows of the revised table equal mine (0 differ).')),
 5: (True, Q('c', '## (5) Remark H: holds as worded')),
 6: (True, Q('a', '**Lemma S884: holds as written.**')),
 7: (all(d <= 50 * 60 for d in dur.values()), 'minutes from my message to the end of the report: ' + ', '.join('%s %d' % (NAME[k], dur[k] // 60) for k in 'abc')),
}
out = ['# Score of `expect-second-looks-t20.md` (sha256 %s), by `mine/score_second_looks_t20.py`' % hashlib.sha256(sheet.encode()).hexdigest(), '',
       'The outcomes are my reading of the three second-look reports; the quoted words are taken from them by the program.', '',
       '| | came? | odds | what it rests on |', '|---|---|---|---|']
for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if rows[i][0] else 'no', odds[i], rows[i][1].replace('|', '\\|')))
wrong = [i for i in odds if (odds[i] > 0.5) != rows[i][0] and odds[i] != 0.5]
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', sum((odds[i] - (1 if rows[i][0] else 0)) ** 2 for i in odds) / len(odds))]
open(R + 'score-second-looks-t20.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
