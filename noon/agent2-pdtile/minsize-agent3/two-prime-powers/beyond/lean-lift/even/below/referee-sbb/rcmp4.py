# compares my table (rtab-10-100.out) with the table of the author's account (report-sb.md) and the short table of part 0 of the text
mine = {}
for line in open('rtab-10-100.out'):
    f = [x.strip() for x in line.split('|')]
    if len(f) > 6 and f[0].isdigit():
        mine[int(f[0])] = dict(tau=f[1], tauc=f[2], ts=f[3], tsc=f[4], even=f[5])
# the account: | m | tau* | tau*/c_m | even number | tau | tau/c_m |
on, nd, nrow = False, 0, 0
for line in open('../report-sb.md'):
    if line.startswith('## The table (D)'):
        on = True
    if line.startswith('## The tests'):
        on = False
    f = [x.strip() for x in line.strip().strip('|').split('|')]
    if on and len(f) == 6 and f[0].isdigit():
        m = int(f[0])
        nrow += 1
        got = dict(ts=f[1], tsc=f[2], even=f[3], tau=f[4], tauc=f[5])
        if got != mine[m]:
            nd += 1
            print('DIFFERENCE with the account at m =', m, got, mine[m])
print('rows of the table of the account: %d (even m from 26 to 100: %s); differences from my numbers: %d' % (nrow, nrow == 38, nd))
# part 0 of the text: three rows under the header | m | 26 | 28 | 32 | 34 | 40 | 56 | 60 | 100 |
lines = open('../sb/result.as-at-second-look.md').read().split('\n')
i = [j for j, l in enumerate(lines) if l.strip().startswith('| m | 26 | 28 | 32 | 34 | 40 | 56 | 60 | 100 |')]
assert len(i) == 1
ms = [26, 28, 32, 34, 40, 56, 60, 100]
nd = 0
for l, key in zip(lines[i[0] + 2:i[0] + 5], ('ts', 'tsc', 'tau')):
    f = [x.strip() for x in l.strip().strip('|').split('|')]
    for m, v in zip(ms, f[1:]):
        if mine[m][key] != v:
            nd += 1
            print('DIFFERENCE in the table of part 0:', f[0], m, v, mine[m][key])
print('the table of part 0 of the text (three rows, eight sizes): differences from my numbers: %d' % nd)
