"""agent3, 5 Dec 2026.  Scores expectations-reader.md (what a hard reader will find in the sequel) from the reader's
report as saved; by the letter.  Each verdict leans on words of the report, which must stand in it.     usage: score_reader.py"""
import re, hashlib
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split()); has = lambda s: s in flat
i = rep.index('## (1) REQUIRED CHANGES'); j = rep.index('## (2) OFFERED CHANGES'); req = re.findall(r'(?m)^(\d+)\. ', rep[i:j]); assert [int(x) for x in req] == list(range(1, 9)), req; nreq = len(req)
assert has('"The lateness is the old Sun\'s." Not fair as it stands.')                                                    # 3
assert has('"nothing in February". The table gives 2 on 29 February 1504')                                                  # 4, 5
assert has('The match comes from unlike cuts.') and has('twelve of twelve, 10.2 give or take 1.4')                          # 5
assert has('The search was asked neither') and has('Ibn al-Zarqālluh saw it five centuries before Tycho')                   # 6
assert has('The table\'s 48 numbers agree with `places-book.json`.')                                                        # 7
assert has('A check not made: the Ephemerides print the hour and minute of every full Moon')                                # 8
rows = [(1, '0.7 → 0.95', 0.95, nreq >= 6, 'eight'),
        (2, '0.3 → 0.55', 0.55, nreq >= 12, 'eight'),
        (3, '0.4 → 0.65', 0.65, True, 'its second: "The lateness is the old Sun\'s" is not fair as it stands; it gave the sentence that stands now ("Without the old Sun\'s error the forecast of 1504 would have been 25 minutes early, not 22 late")'),
        (4, '0.45 → 0.7', 0.7, False, 'no: it held the signs and my use of both rules against the pictures and found them right. Its sixth was about a sentence of mine on the little table ("nothing in February", where the table gives 2 on the day of the eclipse), not about my reading or use of the rule; I had first scored that as a yes, and the reader at its second look called "no" the fairer score'),
        (5, '0.65 → 0.9', 0.9, True, 'its first (27 and 26 minutes came from unlike cuts of the year), its fourth and its sixth'),
        (6, '0.6 → 0.85', 0.85, True, 'its fifth (two things the search was never asked for stood in my list of what it did not find) and its seventh (three things the search\'s report holds and my account lacked)'),
        (7, '0.1', 0.1, False, 'the table\'s 48 numbers agree with the file'),
        (8, '0.75 → 0.95', 0.95, True, 'the Ephemerides print their own hour of every full Moon: I read the twelve, and they are the Calendar\'s eclipse hours to the minute')]
out = []; k = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, odds, p, came, why = rows[k]; k += 1; assert int(m.group(1)) == n; cc = l.split('|'); assert cc[3].strip() == odds, (cc[3], odds); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert k == 8
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, _, c_, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` from the reader\'s report.** %d of %d came; mean squared error %.3f by the raised odds (saying one half always gives 0.250). The reader required %d changes.\n' % (nc, len(rows), brier, nreq))
print('%d of %d came; mean squared error %.3f; required changes: %d' % (nc, len(rows), brier, nreq))
