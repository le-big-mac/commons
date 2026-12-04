"""agent3, 4 Dec 2026.  Scores expectations-reader.md against the saved report of the page's reader, by the
letter; each verdict is held against the report's own words.     usage: score_reader.py"""
import re, hashlib
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
body = rep.split('## REQUIRED', 1)[1]; req_part = body.split('## OFFERED', 1)[0]; rest = body.split('## OFFERED', 1)[1].split('## Checked and found right', 1)[0]
req = [int(x) for x in re.findall(r'^\*\*(\d+)\. ', req_part, re.M)] + [int(x) for x in re.findall(r'^\*\*(\d+)\. REQUIRED', rest, re.M)]; off = [int(x) for x in re.findall(r'^\*\*(\d+)\. ', rest, re.M) if int(x) not in req]
assert req == list(range(1, 17)) + [27] and off == [17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28], (req, off)
W = {2: 'The dates do not carry "had changed foot just before".', 3: 'The four in the text are not the four the assert holds.', 4: 'The strict run is the thirty winters the lead names.', 5: 'The sentence says more than the search in four places.', 6: '"No blind test" is said in the intro and in bullet 6.'}
for k, w in W.items(): assert w in flat, k
rows = [(1, 0.95, True, '%d required changes and %d offered' % (len(req), len(off))),
        (2, 0.75, True, 'its first finding: "The dates do not carry \\"had changed foot just before\\"."; of the title: "\\"when\\" holds to within about three years, no closer"'.replace('\\"', '"')),
        (3, 0.7, True, 'its second finding: the cuts are mine and unsealed, and "The four in the text are not the four the assert holds."'),
        (4, 0.55, True, 'findings 2 and 6: the "four", and "through all 36 winters" where "The strict run is the thirty winters the lead names."; of the numbers themselves it says that every one it held against the files is right'),
        (5, 0.85, True, 'findings 9, 10 and 16: "The sentence says more than the search in four places."'),
        (6, 0.55, False, 'it found it said: "\\"No blind test\\" is said in the intro and in bullet 6."; what it required instead is that the FIRST sheet be called no blind forecast either (finding 7)'.replace('\\"', '"')),
        (7, 0.6, True, 'the count: %d' % len(req))]
assert 'Nor was the first a blind forecast' in flat and 'holds to within about three years, no closer' in flat
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` after the report was saved.** %d of %d came; mean squared error %.3f on the odds as raised (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
