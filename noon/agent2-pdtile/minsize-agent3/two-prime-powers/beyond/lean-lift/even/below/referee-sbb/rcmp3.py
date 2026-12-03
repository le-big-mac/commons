# compares my table (rtab-10-100.out) with the author's sbnum-100.out (part 2), with the table of the text and with the table of the account
import re, sys
mine = {}
for line in open('rtab-10-100.out'):
    f = [x.strip() for x in line.split('|')]
    if len(f) > 6 and f[0].isdigit():
        mine[int(f[0])] = (f[1], f[2], f[3], f[4], f[5], f[6], f[7])
def rows(path, start=None):
    out = {}
    on = start is None
    for line in open(path):
        if start is not None and start in line:
            on = True
        if not on:
            continue
        f = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(f) >= 8 and f[0].isdigit():
            m = int(f[0])
            if m not in out:
                out[m] = f
    return out
auth = rows('../sb/sbnum-100.out', 'part 2')
text = rows('../sb/result.as-at-second-look.md', '**(D) The table')
print('rows: mine', len(mine), 'author output', len(auth), 'text', len(text))
def yn(x):
    return {'True': 'yes', 'False': 'no'}.get(x, x)
nd = 0
for m in range(10, 101, 2):
    a = auth[m]
    mm = mine[m]
    got = (a[1], a[2], a[3], a[4], a[5], yn(a[6]), yn(a[7]))
    if got != mm:
        nd += 1
        print('DIFFERENCE with the author output at m =', m, 'mine', mm, 'author', got)
print('even m from 10 to 100 compared with sbnum-100.out (tau, tau/c_m, tau*, tau*/c_m, even number, the two yes/no): differences', nd)
nd = 0
for m in range(26, 101, 2):
    a = text[m]
    mm = mine[m]
    got = (a[1], a[2], a[3], a[4], a[5], a[6], a[7])
    if got != mm:
        nd += 1
        print('DIFFERENCE with the text table at m =', m, 'mine', mm, 'text', got)
    # the text's columns of the search
    if a[8] != '-':
        q = int(a[5]) / int(a[8])
        if '%.3f' % q != a[9]:
            print('quotient differs at', m, q, a[9])
        assert int(a[5]) >= int(a[8])
print('even m from 26 to 100 compared with the table of the text: differences', nd)
