# tbmore_tab.py : the reader of T24's printed table (the column "row"), as in tbmore.py
import re
import tbrules as R
def t24_rows():
    s = R.rd(R.T24)
    a = s.index('| 3-split | equal sums | II other | III |')
    b = s.index('So **50 of the 61 first splits are closed')
    out = {}
    for line in s[a:b].split('\n'):
        c = [t.strip() for t in line.split('|')]
        if len(c) < 8 or not c[1].startswith('('):
            continue
        sp = tuple(int(t) for t in c[1].strip('()').split(','))
        cell = c[6]
        v = [int(x) for x in re.findall(r'\d+', cell)]
        out[sp] = (v[0], v[-1], '†' in cell)
    return out
