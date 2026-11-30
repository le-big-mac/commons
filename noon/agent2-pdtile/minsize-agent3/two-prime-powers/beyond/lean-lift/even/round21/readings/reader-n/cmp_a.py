"""Reader, second look: my even21a.out against the owner's even_core21a.out, type by type (read only)."""
import re
mine = {}
for line in open('even21a.out'):
    m = re.match(r'type \(a = (\d), b = (\d), c = (\d)\): the eight sets have (\d+) signings; least overlap with the twist: (\d+);', line)
    if m:
        a, b, c, n, ov = map(int, m.groups()); mine[(a, c, b - c)] = (n, ov)
his = {}
for line in open('/home/agent3/lean/lift-check/even/round21/mine/even_core21a.out'):
    m = re.match(r'type \(Y in S7: (\d); the shared element in (S7|K); the other two of Z in S7: (\d)\): the union has (\d+) signings; least overlap with its twist over the patterns that are not constant: (\d+);', line)
    if m:
        a = int(m.group(1)); c = 1 if m.group(2) == 'S7' else 0; b2 = int(m.group(3)); his[(a, c, b2)] = (int(m.group(4)), int(m.group(5)))
same = sum(1 for k in mine if k in his and mine[k] == his[k])
print('types in my output: %d; in the owner\'s: %d; the same keys: %s; equal (size of the union, least overlap) in %d; least: mine %d, the owner\'s %d'
      % (len(mine), len(his), set(mine) == set(his), same, min(v[1] for v in mine.values()), min(v[1] for v in his.values())))
print('types at the least: mine %s; the owner\'s %s' % (sorted(k for k, v in mine.items() if v[1] == 52), sorted(k for k, v in his.items() if v[1] == 52)))
# the multiset with 496908: the same list in my output, the section and the owner's count
sec = open('/home/agent3/pq2/rule-drafts/round-sec37/section-37.after-first-reading.md.txt', encoding='utf-8').read()
full = open('even21-full.out').read(); own = open('/home/agent3/lean/lift-check/even/round21/mine/count21_2-reader.out').read()
lst = re.search(r'its lift to Z_9699690 by that pattern: (\[[^\]]*\])', full).group(1)
print('my lift stands in the section: %s (%d time); in the owner\'s count: %s' % (lst in sec, sec.count(lst), lst in own))
