# Second look: for every changed line of the diff (as returned -> as at the second look), the numbers (digit strings) that
# stand in the old line and are missing, or fewer, in the new lines of the same hunk.
import re, sys
from collections import Counter

D = '/home/agent3/lean/lift-check/even/round21/t21/'
OLD = open(D + 'result.as-returned.md', encoding='utf-8').read().split('\n')
NEW = open(D + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
hunks = []
for line in open(D + 'result.changes-after-referees.diff', encoding='utf-8'):
    m = re.match(r'^(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$', line.strip())
    if m:
        o1 = int(m.group(1)); o2 = int(m.group(2) or o1)
        n1 = int(m.group(4)); n2 = int(m.group(5) or n1)
        hunks.append((o1, o2, m.group(3), n1, n2))
lost_total = 0
for o1, o2, kind, n1, n2 in hunks:
    if kind == 'a':
        continue
    old = Counter(re.findall(r'\d+', ' '.join(OLD[o1 - 1:o2])))
    new = Counter(re.findall(r'\d+', ' '.join(NEW[n1 - 1:n2]))) if kind == 'c' else Counter()
    lost = old - new
    print("old %d-%d %s new %d-%d: numbers of the old lines missing in the new: %s" % (o1, o2, kind, n1, n2, dict(lost) if lost else 'none'))
    lost_total += sum(lost.values())
# the unchanged lines: every old line outside the hunks stands in the new text
changed = set()
for o1, o2, kind, n1, n2 in hunks:
    if kind != 'a':
        changed |= set(range(o1, o2 + 1))
newset = set(NEW)
missing = [i for i in range(1, len(OLD) + 1) if i not in changed and OLD[i - 1] not in newset]
print("hunks: %d; old lines changed or deleted: %d; unchanged old lines not found verbatim in the new text: %s; numbers lost in all: %d" % (len(hunks), len(changed), missing, lost_total))
