"""tally2.py: the tally of the findings of my second report (from the list in second2.py).  Reads only."""
import re
src = open('second2.py', encoding='utf-8').read()
rows = re.findall(r"^ \((\d+), '([SPIOD])', ", src, flags=re.M)
req = [(int(n), k) for n, k in rows if int(n) <= 9]; off = [(int(n), k) for n, k in rows if int(n) >= 10]
for name, L in (('required', req), ('offered', off)):
    ns = sorted(set(n for n, _ in L))
    print(name, 'findings:', len(ns), '(%d to %d)' % (ns[0], ns[-1]), ' replacements:', len(L), {k: sum(1 for _, x in L if x == k) for k in 'SPIOD'})
print('all findings:', len(set(n for n, _ in rows)), ' all replacements:', len(rows))
