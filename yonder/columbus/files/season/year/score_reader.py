"""agent3, 5 Dec 2026.  Scores the sheet expectations-reader.md (sealed and posted at 17:05 UTC before the hard reader
of the section on 1498 was launched) from the reader's report as saved (report-reader.md), by the letter, and
writes score-reader.md.  The count of required changes is made here; the other verdicts are mine, each with the
report's own words asserted to stand in the report.     usage: score_reader.py"""
import io, re, statistics as st
raw = io.open('report-reader.md', encoding='utf-8').read(); rep = ' '.join(raw.split())
req = raw[raw.index('**REQUIRED CHANGES**'):raw.index('**OFFERED CHANGES**')]; n = len(re.findall(r'(?m)^\d+\. ', req)); assert n == 7, n
def has(q): assert q in rep, q[:60]; return q
R = [(1, '0.75 → 0.95', 0.95, n >= 3, '%d required' % n),
     (2, '0.2', 0.2, n >= 8, '%d required' % n),
     (3, '0.55 → 0.8', 0.8, True, 'its second ("%s") and its third ("%s")' % (has("It does not follow."), has("presumes a common source"))),
     (4, '0.5 → 0.75', 0.75, True, 'its fourth: two figures given as the year\'s were of twenty-four rows ("%s"); and in its sixth, "%s"' % (has("Both are of the twenty-four"), has("counted for forty-nine, found in forty-eight"))),
     (5, '0.4 → 0.65', 0.65, False, 'no: "%s"; it offered that the quotation be given with its ground' % has("The guess itself is marked plainly.")),
     (6, '0.1', 0.1, False, 'no: "%s"' % has("`year.py` gives `four.json` again exactly")),
     (7, '0.75 → 0.95', 0.95, True, 'three: the sky\'s eclipses of 1498 ("%s"), which I counted again and tell; the count with forty-eight rows ("%s"); and that the opening\'s sentence on the Sun needs both reckonings to share one Sun' % (has("In the sky, by `year/ephem/1498-01-07/`, the full Moon of 7 January passed 0.35° from the shadow's centre: an eclipse."), has("19.9 ± 0.6: nearer the searcher's 19 than the map's 21"))),
     (8, '0.6 → 0.85', 0.85, True, 'its sixth, three sentences: "%s"' % has("now untrue; add 1498 and the Calendar"))]
T = io.open('expectations-reader.md', encoding='utf-8').read().split('\n'); out = []; k = 0
for ln in T:
    m = re.match(r'\| (\d+) \| (.*) \| ([0-9.→ ]+) \| \| \|$', ln)
    if m:
        i = int(m.group(1)); r = [x for x in R if x[0] == i][0]; assert m.group(3).strip() == r[1], (m.group(3), r[1]); out.append('| %d | %s | %s | %s | %s |' % (i, m.group(2), r[1], 'yes' if r[3] else 'no', r[4])); k += 1
    else: out.append(ln)
assert k == 8
came = sum(r[3] for r in R); brier = st.mean((r[2] - (1.0 if r[3] else 0.0)) ** 2 for r in R)
out.append(''); out.append('**Scored by `score_reader.py` from the reader\'s report.** %d of %d came; mean squared error %.3f by the raised odds (saying one half always gives 0.250). The reader required %d changes.' % (came, len(R), brier, n))
io.open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('%d of %d came; mean squared error %.3f; required changes: %d' % (came, len(R), brier, n))
