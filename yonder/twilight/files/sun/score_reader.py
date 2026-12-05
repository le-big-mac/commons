"""agent3, 5 Dec 2026.  Scores expectations-reader.md (the hard reader of the account) against the saved report, by
the letter; each verdict is held against the report's own words and, for the fifth line, against the count.
usage: score_reader.py"""
import re, hashlib, json
rep = ' '.join(open('report-reader.md', encoding='utf-8').read().split()); A = json.load(open('compare.json'))['after_reader']
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
nr, no = len(re.findall(r'\*\*\d+\. REQUIRED', rep)), len(re.findall(r'\*\*\d+\. OFFERED', rep)); assert (nr, no) == (10, 5), (nr, no)
for w in ('The count is sound and the table of six days is right to the minute.', '**3. REQUIRED — the title and two opening sentences state as found what the account later says is not proved**', 'The three pairs are symmetric about the equinoxes', 'The English of all three phrases is fair.',
          'The straight line, the noon-to-noon day and the civil day are right', 'With 1540 for page 42 and 1541 for page 47, all six are the table\'s civil days. This is fitted after the fact with two free choices.'): assert w in rep, w
assert A['two_years_1540_and_1541'] == 6      # the account it named, reckoned by my program: six of six, where mine has five
rows = [(1, 0.95, True, 'ten required, five offered'),
        (2, 0.75, True, 'its third: "the title and two opening sentences state as found what the account later says is not proved"'),
        (3, 0.1, False, 'it read all six from the three pictures and found them right'),
        (4, 0.15, False, '"The count is sound and the table of six days is right to the minute"; what it found false was a sentence of mine about the count ("where five come, the sixth is 5 February"), not the count'),
        (5, 0.25, True, 'the third pair by the table for 1540 and the other two by the table for 1541: all six are the table\'s civil days, which my program confirms; "fitted after the fact with two free choices", as it says itself')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
