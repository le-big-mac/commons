"""Referee: every multiset of twenty-two elements printed in the author's outputs named22.out, named22b.out, named22c.out,
named22d.out, test_row22-named.out, counted again with my counter (row22.analyse: all its assertions), and the author's
numbers (bad; III°; S'; N'; the share of S' and N') held against mine."""
import re, sys
import row22
D = '../r1264/'
tot = 0; diff = 0
rows = []
for f in ('named22.out', 'named22b.out', 'named22c.out', 'named22d.out', 'test_row22-named.out'):
    lines = open(D + f).read().split('\n')
    i = 0
    while i < len(lines):
        m = re.search(r'Z_(\d+)(?:, 22 elements)? \[([0-9, ]+)\]', lines[i])
        if m:
            n = int(m.group(1)); B = [int(x) for x in m.group(2).split(',')]
            theirs = None
            for j in range(i + 1, min(i + 14, len(lines))):
                a = re.search(r"bad (\d+), outside F_0 (\d+) = E (\d+) \+ III° (\d+) \+ S' (\d+) \+ N' (\d+) \(S' and N' share (\d+)\)", lines[j])
                if a:
                    theirs = dict(bad=int(a.group(1)), out=int(a.group(2)), III=int(a.group(4)), S=int(a.group(5)), N=int(a.group(6)), SN=int(a.group(7)))
                    break
                b = re.search(r"bad signings: (\d+) of", lines[j])
                if b:
                    theirs = dict(bad=int(b.group(1)))
                c = re.search(r"\|S'\| = (\d+), \|S\| = \|S' minus N'\| = (\d+), \|III minus F_0\| = (\d+), \|W\| = \|III minus \(F_0 u N'\)\| = (\d+), \|N'\| = (\d+)", lines[j])
                if c and theirs is not None:
                    theirs.update(S=int(c.group(1)), III=int(c.group(4)), N=int(c.group(5)), SN=int(c.group(1)) - int(c.group(2)))
                    break
            r = row22.analyse(B, n, verbose=False)
            tot += 1
            same = theirs is not None and all(r[k] == v for k, v in theirs.items())
            if not same:
                diff += 1
            m5 = sorted([sum(1 for x in B if x % 5 == c) for c in range(5)], reverse=True)
            rows.append((r['bad'], r['III'], r['S'], r['N'], r['SN']))
            print(f"{f}: Z_{n} mod 5 {m5}: mine bad {r['bad']} III° {r['III']} S' {r['S']} N' {r['N']} share {r['SN']} kinds {r['kinds']} W+ {r['Wplus']} |N'(A)| {r['NA']} |N'(A')| {r['NA1']} |N'(YuZ)| {r['NYZ']}; S'+N' {r['S'] + r['N']}; E+III°+S'+N' = {100980 + r['III'] + r['S'] + r['N']} against outside F_0 {r['out']};"
                  f" author's {theirs}: {'EQUAL' if same else 'DIFFERENT'}; violations {r['viol'] or 'none'}", flush=True)
        i += 1
print('multisets recounted:', tot, '; different from the author\'s numbers:', diff)
print('largest S\' + N\' among them:', max(a[2] + a[3] for a in rows), '; largest N\' among those with III° = 18672:', max([a[3] for a in rows if a[1] == 18672] or [0]),
      '; largest bad among those with III° = 18672:', max([a[0] for a in rows if a[1] == 18672] or [0]))
