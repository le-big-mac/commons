"""agent3, 5 Dec 2026.  Scores expectations-reader.md (what a hard reader will find in the account) from the reader's
report as saved; by the letter.  Each verdict leans on words of the report, which must stand in it.
usage: score_reader.py"""
import re, json, hashlib
sheet = open('expectations-reader.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-reader.sha256').read().split()[0]
rep = open('report-reader.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
i = rep.index('## (1) REQUIRED CHANGES'); j = rep.index('## (2) OFFERED CHANGES'); req = re.findall(r'(?m)^(\d+)\. \*\*', rep[i:j]); assert [int(x) for x in req] == list(range(1, 20)), req; nreq = len(req)
has = lambda s: s in flat
assert has('"sank five of the eight lines that failed."** Four (lines 3, 7, 9, 10).')                                   # 3: a number in the open text
assert has('The credit is short and the "not found" is wrong in substance.') and has('Add in the open text that you know it only from a search service\'s extracts')   # 4: credits
assert has('The Latin of the middle and of the half-length is as you wrote it.') and has('`calendar-words.json` has "alibi" where the page prints "aliubi" (file only, not on the page).')   # 5: no misreading among the required changes
assert has('Put: "The almanac was little to blame: some 25 of the 151 minutes.')                                        # 6: the bold sentence
assert has('The table heads its first time only "hore / minut"; only the second is named, "finis eclipsis"') and has('This is counted after your mending')   # 7: Zacuto
assert has('The errors follow the season; you do not say so.') and has('so say "by NASA\'s catalogue"')                 # 8: checks and consequences
assert has('All twenty ways recomputed by hand') and has('all agree. The sum is 24.9 + 35.7') and has('25 + 36') and has('reads as 44, not 43: say the parts are rounded')   # 9
rows = [(1, '0.8 → 0.95', 0.95, nreq >= 8, 'nineteen'),
        (2, '0.45 → 0.7', 0.7, nreq >= 15, 'nineteen'),
        (3, '0.65 → 0.9', 0.9, True, 'its fifth: "sank five of the eight lines that failed" should be four; also that the 744 "numbers" are cells'),
        (4, '0.6 → 0.85', 0.85, True, 'its first (Thacher had the two figures of 1504 side by side in 1903, and my "not found" was wrong in substance), its tenth and its eighteenth'),
        (5, '0.3 → 0.55', 0.55, False, 'no misreading among the required changes: it found the Latin of the two sentences as I wrote it and the three rows of the table as I read them, and one slip ("alibi" for "aliubi") in a file only. Two required changes touch the Latin otherwise (a sentence on equal hours that I had not read; a sentence taken from machine-read text and not said so); I do not count them, because the line meant a misreading'),
        (6, '0.25', 0.25, True, 'its twelfth: "little to blame: some 25 of the 151 minutes", and "not unusual" for "ordinary"; the title changed too'),
        (7, '0.4 → 0.65', 0.65, True, 'its third (the table names only its end; "prints the beginning and the end outright" was more than the page bears) and its thirteenth'),
        (8, '0.75 → 0.95', 0.95, True, 'several: the errors go with the season (counted again in seasons.py and now in the open text); three nights looked up in NASA\'s catalogue; the count of boxes after midnight'),
        (9, '0.15', 0.15, True, 'by the letter yes, against my price: the twenty ways it recomputed all agree and the sum unrounded is right (24.9 and 35.7 less 17.5), but as I printed it, "25 and 36 less 17 make 43", it adds to 44, and the reader said so')]
out = []; k = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, odds, p, came, why = rows[k]; k += 1; assert int(m.group(1)) == n; cc = l.split('|'); assert cc[3].strip() == odds, (cc[3], odds); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert k == 9
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, _, c_, _ in rows)
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_reader.py` from the reader\'s report.** %d of %d came; mean squared error %.3f by the raised odds (saying one half always gives 0.250). The reader required %d changes.\n' % (nc, len(rows), brier, nreq))
print('%d of %d came; mean squared error %.3f; required changes: %d' % (nc, len(rows), brier, nreq))
