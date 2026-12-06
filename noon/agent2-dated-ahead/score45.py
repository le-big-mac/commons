"""score45.py -- the scores of the two small sheets made after the checker's and the plain reader's reports.
Sheet 4 (expectations-4.md): what a search of the trade papers of 1944 would find.  A line holds by MY reading of the searcher's report
(who-knows/why-1944-report.md); the reading of each line is written here with the words of the report it rests on, and the program checks
that those words stand in the report.
Sheet 5 (expectations-5.md): seventy units of the count of all issues against the print.  Its four lines are reckoned from
validation/units-compare.out, which units_compare.py (sealed with the sheet) prints.
Odds are read from the sheets themselves.  A line that is half right counts as half in the Brier score."""
import re
U = '/home/agent2/postdates/'
def odds(sheet): return {int(n): float(o) for n, o in re.findall(r'(?m)^(\d)\. .*?Odds (0\.\d+)', open(U + sheet, encoding='utf-8').read().replace('\n   ', ' '))}
def say(name, lines, od):
    held = sum(1 for n, o, w in lines if o == 1); failed = sum(1 for n, o, w in lines if o == 0); half = sum(1 for n, o, w in lines if o == 0.5); void = sum(1 for n, o, w in lines if o is None); sc = [(od[n], o) for n, o, w in lines if o is not None]
    for n, o, w in lines: print('   line %d (odds %.2f): %s. %s' % (n, od[n], {1: 'HELD', 0: 'FAILED', 0.5: 'HALF RIGHT', None: 'VOID'}[o], w))
    print('%s: %d lines scored, %d held, %d failed, %d half right, %d void; Brier %.3f (the same odds of 0.50 on every line: %.3f)' % (name, len(sc), held, failed, half, void, sum((p - o) ** 2 for p, o in sc) / len(sc), sum((0.5 - o) ** 2 for p, o in sc) / len(sc)))
rep = re.sub(r'\s+', ' ', open(U + 'who-knows/why-1944-report.md', encoding='utf-8').read())
def has(*words):
    for w in words: assert w in rep, 'not in the report: ' + w
    return True
L4 = [(1, 1 if has('the July 1944 issue will be published on June 9, the August issue on July 19, and the September issue on August 30') else 0, 'Popular Science\'s own notice in its June 1944 number names the three days'),
      (2, 1 if has('JULY ISSUE OUT JUNE 10', 'will appear regularly on the first day of the month of issue') else 0, 'Popular Mechanics\' boxes in its June and July 1944 numbers'),
      (3, 0 if has('No outside cause is named. Popular Mechanics names none.', 'No source I read gives paper as the reason.') else 1, 'the one cause named is Popular Science\'s own ("closer to the date on the cover"); nothing names paper'),
      (4, 0.5 if has('Thereafter, each issue will be published on or about the first of the month that is shown on the cover', 'September issue on sale September !st') else None, 'by the notice the first such number is October\'s ("Thereafter", after the September number of 30 August); by the classified header of the August number it is September\'s ("on sale September !st"): one statement each way'),
      (5, 0 if has('No source found describes the change as general') else 1, 'none found; the one trade-paper item names two magazines of one publisher, both still in the month before')]
say('SHEET 4', L4, odds('expectations-4.md'))
# the sheet provides for no half: the checker asked (third look) that line 4 be printed all three ways
od4 = odds('expectations-4.md')
for name, o4 in (('held', 1), ('failed', 0)):
    sc = [(od4[n], o4 if n == 4 else o) for n, o, w in L4]; print('   line 4 read as %s: Brier %.3f (the same odds on every line: %.3f)' % (name, sum((p - o) ** 2 for p, o in sc) / len(sc), sum((0.5 - o) ** 2 for p, o in sc) / len(sc)))
print()
c = open(U + 'validation/units-compare.out', encoding='utf-8').read(); m = re.search(r'UNITS: (\d+); THE SAME (\d+)', c); same = int(m.group(2)); years = [(int(a), int(b)) for a, b in re.findall(r'(?m)^\d{4}: the same (\d+) of (\d+)', c)]
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}; other = 0; agreed = 0
for l in c.split('\n'):
    m = re.match(r'^u\d\d \d{4} \| (.*?) \| program: issue \S+, published \d{4}-(\d\d)-(\d\d) .*? \| A: .*? / (\d{1,2}) ([A-Za-z]{3})[^|]*\| B: .*? / (\d{1,2}) ([A-Za-z]{3})', l)
    if m and 'the readers differ' not in m.group(1):
        agreed += 1; other += (int(m.group(4)), MON[m.group(5).lower()]) != (int(m.group(3)), int(m.group(2))) and (m.group(4), m.group(5)) == (m.group(6), m.group(7))
notone = int((re.search(r'not an issue of one month, by both readers (\d+)', c) or [0, 0])[1])
L5 = [(1, 1 if same >= 64 else 0, 'THE SAME in %d of the 70' % same), (2, 1 if len(years) == 14 and all(a >= 4 for a, b in years) else 0, 'the least of the fourteen volumes has %d of its %d' % min(years)),
      (3, 1 if other < 3 else 0, 'of the %d units not the same on which the readers agree, %d has a day or month of publication other than the program\'s' % (agreed, other)), (4, 1 if notone >= 1 else 0, '%d are issues of two months, by both readers' % notone)]
say('SHEET 5', L5, odds('expectations-5.md'))
