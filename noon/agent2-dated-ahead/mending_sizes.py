"""mending_sizes.py -- how much each change of the parser after the seal of sheet 1 weighs (the checker's item 9), from the two sets of units: rows/
(the parser as sealed) and rows2/ (as mended).  A unit is known by its place in the machine's text.  For each year: units only the sealed
parser has (the mended one drops them: the last month of an issue of two or three months, and a few whose date it reads otherwise), with
their middle lead; units only the mended parser has (the forms added: 1925's dash, 1955's mixed form); units both have with another year
of issue; and the year's median lead by the sealed parser, by the mended one, and by the mended one with the dropped units put back."""
import statistics as st
U = '/home/agent2/postdates/'; Y = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]; tot = [0, 0, 0]; moved = []
print('year   only sealed (middle lead)   only mended   year changed |  median: sealed   mended   mended with the dropped put back')
for y in Y:
    rd = lambda d: {int(f[6]): f for f in (l.rstrip('\n').split('\t') for l in open(U + '%s/rows-%d.tsv' % (d, y)) if not l.startswith('#'))}
    a, b = rd('rows'), rd('rows2'); gone = [a[k] for k in a if k not in b]; new = [b[k] for k in b if k not in a]; yr = sum(1 for k in a if k in b and a[k][1] != b[k][1]); moved += [int(b[k][4]) - int(a[k][4]) for k in a if k in b and a[k][1] != b[k][1] and a[k][4] != b[k][4]]; tot[0] += len(gone); tot[1] += len(new); tot[2] += yr
    med = lambda rows: st.median(int(f[4]) for f in rows)
    print('%d   %6d (%s)            %6d       %6d      |          %5.1f    %5.1f    %5.1f' % (y, len(gone), ('%5.1f' % med(gone)) if gone else '    -', len(new), yr, med(a.values()), med(b.values()), med(list(b.values()) + gone)))
print('in all: %d units only the sealed parser has; %d only the mended one; %d with another year of issue' % tuple(tot))
print('of the units with another year of issue, %d have another lead as well: by %s' % (len(moved), ', '.join('%+d day (%d units)' % (d, moved.count(d)) for d in sorted(set(moved))) or 'none'))
