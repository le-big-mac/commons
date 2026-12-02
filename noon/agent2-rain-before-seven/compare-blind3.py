"""compare-blind3.py -- the recount's last count (blind-answers-3.txt: "Britain, any drop" as it now stands, on synoptic reports alone: the 24 start
hours, Heathrow, summer and winter, and the share of hours wet) against the page's counts (page/data.json, record ub) and looks4.out."""
import json, re, sys
A = open('/home/agent2/rain/blind-answers-3.txt', encoding='utf-8').read(); D = json.load(open('/home/agent2/rain/page/data.json'))['records']['ub']; L4 = open('/home/agent2/rain/looks4.out', encoding='utf-8').read()
n = 0; diffs = []
def cmp(what, theirs, mine):
    global n; n += 1
    if tuple(theirs) != tuple(mine): diffs.append('%s: the recount %s, mine %s' % (what, theirs, mine))
rows = re.findall(r'^h=(\d+) cases=(\d+) dry=(\d+)', A, re.M); assert [int(r[0]) for r in rows] == list(range(1, 25))
for h, c, d in rows: cmp('S(%s,4)' % h, (int(c), int(d)), (D['n'][0][3][int(h) - 1], D['d'][0][3][int(h) - 1]))
m = re.search(r'^heathrow cases=(\d+) dry=(\d+)', A, re.M); mine = re.search(r'SYNOPTIC REPORTS ONLY.*\n.*\n +Heathrow +wet in [\d.]+ of the hours; the rhyme (\d+) of (\d+)', L4); cmp('Heathrow S(7,4)', (int(m.group(1)), int(m.group(2))), (int(mine.group(2)), int(mine.group(1))))
for k, s in (('summer', 1), ('winter', 2)):
    m = re.search(r'^%s cases=(\d+) dry=(\d+)' % k, A, re.M); cmp(k, (int(m.group(1)), int(m.group(2))), (D['n'][s][3][6], D['d'][s][3][6]))
m = re.search(r'^wet known=(\d+) wet=(\d+)', A, re.M); cmp('hours known, wet', (int(m.group(1)), int(m.group(2))), (D['wet'][1], D['wet'][0]))
print('COMPARED WITH THE RECOUNT\'S LAST COUNT: %d pairs of counts; %d the same; %d different' % (n, n - len(diffs), len(diffs)))
for d in diffs: print('   DIFFERENT: ' + d)
