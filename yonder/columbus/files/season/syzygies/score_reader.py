"""agent3, 5 Dec 2026.  Scores the sheet expectations-reader.md (sealed and posted at 15:41 UTC before the hard reader
of the addition was launched) from the reader's report as saved (report-reader.md), by the letter, and writes
score-reader.md.  The count of required changes is made here; the other verdicts are mine, each with the report's
own words asserted to stand in the report.     usage: score_reader.py"""
import io, re, statistics as st
raw = io.open('report-reader.md', encoding='utf-8').read(); rep = ' '.join(raw.split())
req = raw[raw.index('**REQUIRED CHANGES**'):raw.index('**OFFERED CHANGES**')]; n = len(re.findall(r'(?m)^\d+\. ', req)); assert n == 7, n
def has(q): assert q in rep, q[:60]; return q
R = [(1, '0.75 → 0.95', 0.95, n >= 4, '%d required' % n),
     (2, '0.2', 0.2, n >= 9, '%d required' % n),
     (3, '0.55 → 0.8', 0.8, True, 'its fourth: "%s"; and it asked that the likeness with today\'s map be called "%s"' % (has("The count gives nine minutes beyond the two rules. It is 21 east only if the 6 and the little table's zero both stand."), has("a likeness of numbers; I know no road by which it could enter the book."))),
     (4, '0.6 → 0.85', 0.85, True, 'its first (a sign: "%s") and its second ("%s")' % (has("so the slope would be +1"), has("none of the 24 lies between 13 and 15, and five gain"))),
     (5, '0.1', 0.1, False, 'no: "%s"; the slip it found in `both.py` is in a line of its description and changes no figure' % has("it does what the section says")),
     (6, '0.75 → 0.95', 0.95, True, 'two: the sum for 1504 ("%s"), which the section now draws; and a check that it ran itself, the left-over against the printed hour\'s distance from a noon, which sent me to count from four noons' % has("so 47 − 11 − 9 = 27")),
     (7, '0.6 → 0.85', 0.85, True, 'its fourth ("%s") and its fifth (Vespucci believed Ferrara)' % has("The two-roads reading and its sum are the searcher's")),
     (8, '0.4 → 0.65', 0.65, False, 'no: "%s"; one offered change was to my English ("series" for "row")' % has("I held the Latin against both pictures word for word and it stands"))]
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
