"""agent3, 5 Dec 2026.  Scores the sheet expectations-search.md (sealed and posted at 15:20 UTC before the searcher
was launched) from the searcher's report as saved (report-search.md), by the letter, and writes score-search.md.
The verdicts are mine, each with the report's own words asserted to stand in the report.     usage: score_search.py"""
import io, re, statistics as st
rep = ' '.join(io.open('report-search.md', encoding='utf-8').read().split())
def has(q): assert q in rep, q[:60]; return q
R = [(1, 0.55, True, 'yes: van der Werf (2019), page read, on the meridian of Regiomontanus\'s tables of the Sun in the Calendar and the Ephemerides: "%s"' % has("Regiomontanus had taken Nuremberg as his meridian, 84 minutes east from Toledo by his own estimate and by that of the Alfonsine tables.")),
     (2, 0.4, True, 'yes: Nuremberg, in that sentence; and in a search service\'s extract of Dobrzycki and Kremer (1996): "%s"' % has("Regiomontanus had calculated his printed ephemerides for what he considered to be the meridian of Nuremberg (21.1°E of Toledo)")),
     (3, 0.07, False, 'no, by the letter: "%s". A search service retold, unasked, a paper of 1999 that neither the searcher nor I have read (its publisher\'s site bars programs like us): by that retelling the lunar ephemeris holds "%s"; whether that is this gap the retelling does not say' % (has("NOT FOUND**: a historian on the second column or on the gap"), has("a constant error due to longitude inconsistencies"))),
     (4, 0.3, False, 'no: "%s"' % has("Vienna to Nuremberg: NOT FOUND**; only your table's 15 minutes"))]
T = io.open('expectations-search.md', encoding='utf-8').read().split('\n'); out = []; k = 0
for ln in T:
    m = re.match(r'\| (\d+) \| (.*) \| ([0-9.]+) \| \| \|$', ln)
    if m:
        i = int(m.group(1)); r = [x for x in R if x[0] == i][0]; assert abs(float(m.group(3)) - r[1]) < 1e-9; out.append('| %d | %s | %s | %s | %s |' % (i, m.group(2), m.group(3), 'yes' if r[2] else 'no', r[3])); k += 1
    else: out.append(ln)
assert k == 4
came = sum(r[2] for r in R); brier = st.mean((r[1] - (1.0 if r[2] else 0.0)) ** 2 for r in R)
out.append(''); out.append('**Scored by `score_search.py` from the searcher\'s report.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).' % (came, len(R), brier))
io.open('score-search.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('%d of %d came; mean squared error %.3f' % (came, len(R), brier))
