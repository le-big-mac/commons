"""R10104, the last replacements after the second looks: two pieces that assemble.py puts into the text.
part6(n24): the sentence of N24's part 6 on what its numbers rest on, quoted from N24's text (line breaks taken out).
rcount(totR): on how many pairs the steps (R1) to (R3) of Statement 1R are asserted, from the outputs tp-*R-16.out."""
import glob, re


def lines(f): return open(f).read().rstrip('\n').split('\n')


def part6(n24):
    flat = n24.replace('\n', ' ')
    m = re.search(r"first Proposition P24 \(i\), \(ii\) with Fact P24 \(the numbers 28552 and 27096 rest on them;[^.]*27616 and 26984 rest on it too\)", flat)
    assert m and '1536 and 2048 since the reports, by Proposition T24' in flat
    return m.group(0)


def rcount(totR):
    riii = 0; rall = 0; by = {'(4, 3, 3)': 0, '(4, 4, 2)': 0, '(7, 3)': 0}
    for f in sorted(glob.glob('tp-*R-16.out')):
        for l in [x for x in lines(f)[2:-1] if ' | ' in x]:
            c = [x.strip() for x in l.split(' | ')]
            rall += int(c[2])
            if '(iii)' in c[0]:
                riii += int(c[2])
                for k in by:
                    if 'V=%s' % k in c[0]: by[k] += int(c[2])
    assert rall == totR, (rall, totR)
    return 'on the %d pairs of sub-case (iii) among the %d (%d, %d, %d for the three first splits (4,3,3), (4,4,2), (7,3) of (R2)), and on four of the referee\'s six pairs (r1, r2, r4, r8); on the others only the number of the case and 11076' % (
        riii, rall, by['(4, 3, 3)'], by['(4, 4, 2)'], by['(7, 3)'])
