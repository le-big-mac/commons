"""Role R8: part0.md from part0.tpl: the numbers of multisets from met.md and met2.md, the largest sums of the climbs from
their outputs, the times from started.txt, from the text as returned, from started-after-referees.txt and from the clock."""
import re, datetime
m = open('met.md').read(); m2 = open('met2.md').read(); t = open('part0.tpl').read(); ret = open('result.as-returned.md').read()
n18 = re.search(r'through `check18`: \*\*(\d+)\*\*', m).group(1)
a, b = re.search(r'through `check14`: (\d+) as their X ∪ Y and (\d+) built', m).groups()
p = re.search(r'Remark P86′: (\d+) pairs of classes', m).group(1)
e = re.search(r'gone through completely; (\d+) multisets of fourteen elements', m).group(1)
complete = re.search(r'(\d+) structures of 7 with seven occupied classes \(all partitions of fourteen into seven parts\), (\d+) of them gone through completely', m).groups()
assert complete == ('15', '15'), complete
a18 = re.search(r'S1, S2, R1 to R4 \(after every assertion of `test864.py`\): \*\*(\d+)\*\*', m2).group(1)
def climbmax(names):
    best = 0
    for f in names:
        best = max(best, int(re.search(r"largest met: (\d+) \(", open(f).read()).group(1)))
    return str(best)
c1, c2, c3 = climbmax(['c-102222.out', 'c2-102222.out']), climbmax(['c-66222.out', 'c2-66222.out', 'c3-66222.out']), climbmax(['c-84222.out', 'c2-84222.out', 'c3-84222.out'])
start = open('started.txt').read().strip(); start2 = open('started-after-referees.txt').read().strip()
end1 = re.search(r'Written between (\d\d:\d\d) UTC \(the time stamp of my first file\) and (\d\d:\d\d) UTC on 30 November 2026', ret).groups()
assert end1[0] == start[11:16], (end1, start)
now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M')
for k, v in (('XXX18', n18), ('XXX14', str(int(a) + int(b))), ('XXXP', p), ('XXXORB', e), ('XXXA18', a18), ('XXXC1', c1), ('XXXC2', c2), ('XXXC3', c3),
             ('XXXSTART2', start2[11:16]), ('XXXEND2', now), ('XXXSTART', end1[0]), ('XXXEND', end1[1])):
    assert t.count(k) == 1, (k, t.count(k)); t = t.replace(k, v)
open('part0.md', 'w').write(t); print(n18, int(a) + int(b), p, e, a18, c1, c2, c3, start2, now, end1)
