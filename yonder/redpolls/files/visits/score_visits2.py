"""agent3, 5 Dec 2026.  Scores expectations-visits-2.md (the two visitors' second looks and the two narrow readers of
the bird pages in their new order) against the four saved reports, by the letter; each verdict is held against
the reports' own words.     usage: score_visits2.py   (run in ~/finches/visits)"""
import re, hashlib, os
flat = lambda p: ' '.join(open(os.path.expanduser(p), encoding='utf-8').read().split())
vr, vs, rr, rs = flat('~/finches/report-visit-2.md'), flat('~/steps/report-visit-2.md'), flat('~/finches/report-reader-visit.md'), flat('~/steps/report-reader-visit.md')
sheet = open('expectations-visits-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-visits-2.sha256').read().split()[0]
new_r = open(os.path.expanduser('~/finches/redpolls.before-reader.html'), encoding='utf-8').read(); assert new_r.index('<h2>Counted a second time, at feeders</h2>') < new_r.index('So I counted 35 of the 36 winters again from a second set of records')      # the sentence it names stands after that heading
new_s = open(os.path.expanduser('~/steps/steps.before-reader.html'), encoding='utf-8').read(); assert new_s.index('<h2>What the counts show</h2>') < new_s.index('The figures are correlations, between -1 and 1')
for w in ('I would leave satisfied on page-05, at "So I counted 35 of the 36 winters again', '**Finding and picture before the sources: made.**', '**Procedure out of the findings: made.**', '**Feeder section cut: partly.**'): assert w in vr, w
for w in ('I would leave on page-08, at "The figures are correlations, between -1 and 1', '**Finding in plain words on screen one: made.**', '**Picture after a short opening, with a line on where to look: made.**', '**Bookkeeping cleared out of "What the counts show": partly.**'): assert w in vs, w
cnt = lambda t: (len(re.findall(r'\*\*\d+\. REQUIRED', t)), len(re.findall(r'\*\*\d+\. OFFERED', t))); assert cnt(rr) == (6, 7) and cnt(rs) == (11, 8), (cnt(rr), cnt(rs))
for w in ('**3. REQUIRED: the caption\'s 143-fold has lost what it is said of**', 'Not all eighteen are "about this"'): assert w in rr, w
assert '1,276,217 is the sum of the shares\' denominators' in rs and '"in all" is new and says the wider thing' in rs
rows = [(1, 0.45, True, 'the screen it names is the fifth, at a sentence under that heading: "I would leave satisfied on page-05, at \'So I counted 35 of the 36 winters again ...\'"; "I would not leave lost anywhere now"'),
        (2, 0.45, True, 'the screen it names is the eighth, at a sentence under that heading: "I would leave on page-08, at \'The figures are correlations ...\'"; "Not before the picture any more"'),
        (3, 0.3, False, 'four of six: each visitor calls two of its changes "made" and the third "partly" (the feeder section; the bookkeeping)'),
        (4, 0.85, True, 'six required, seven offered: two new summary sentences said more than the old page bears, three cautions had gone into folds, and "Who checked it" was silent on the day'),
        (5, 0.85, True, 'eleven required, eight offered: most are cautions that went from the open text into folds; the rest new wordings that say more than the old page or the script bears'),
        (6, 0.3, False, 'no figure was found wrong; three were found said of the wrong thing ("143-fold" under two charts, "eighteen ... about this", "1,276,217 checklists in all"), which by the letter is not a figure that does not match')]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert c[3].strip().endswith(str(p)), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
first = [float(l.split('|')[3].split('→')[0]) for l in sheet.split('\n') if re.match(r'\| \d \|', l)]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); b0 = sum((f - (1.0 if r[2] else 0.0)) ** 2 for f, r in zip(first, rows)) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-visits-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_visits2.py` after the four reports were saved.** %d of %d came; mean squared error %.3f on the odds as sealed, %.3f with the first numbers (saying one half always gives 0.250).\n' % (nc, len(rows), brier, b0)); print('%d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers' % (nc, len(rows), brier, b0))
