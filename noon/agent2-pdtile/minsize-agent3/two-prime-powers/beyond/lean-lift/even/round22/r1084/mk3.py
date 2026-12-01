"""R1084: put the tables of part 3 together from the outputs of the test runs (no number is typed)."""
import glob, re, sys


def pairs_runs():
    runs = []; stat = {}
    for f in sorted(glob.glob('t_pairs-*.out')):
        if 'try' in f: continue
        L = open(f).read().split('\n')
        if not L or not L[0].startswith('family'): continue
        m = re.match(r"family (\S+), seed (\d+): (\d+) pairs \(X, Y\) counted exactly, no assertion failed; (\d+) of them with N'\(X\) not empty; largest \|W\(Y\)\| met: (\d+); largest \|Pi\| met: (\d+)", L[0])
        secs = [x for x in L if re.match(r'^\d+ s$', x)]
        runs.append((f, m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6)), secs[-1] if secs else '?'))
        for row in L[2:]:
            p = row.split(' | ')
            if len(p) < 7: continue
            key = (p[0], p[1]); cnt, mx, bd = int(p[2]), int(p[3]), int(p[4])
            s = stat.setdefault(key, [0, -1, 0, ''])
            s[0] += cnt
            if mx > s[1]: s[1], s[2], s[3] = mx, bd, p[6]
    return runs, stat


if __name__ == '__main__':
    runs, stat = pairs_runs()
    print('| run (output file) | family | seed | pairs (X, Y) | with N′(X) ≠ ∅ | largest \\|W(Y)\\| met | largest \\|Π\\| met | time |')
    print('|---|---|---|---|---|---|---|---|')
    tot = 0; totN = 0
    for f, fam, seed, cnt, wn, mw, mp, secs in runs:
        print('| `%s` | %s | %d | %d | %d | %d | %d | %s |' % (f, fam, seed, cnt, wn, mw, mp, secs)); tot += cnt; totN += wn
    print()
    print('In all %d pairs (X, Y), %d of them with N′(X) ≠ ∅; no assertion failed in any run.' % (tot, totN))
    print()
    for state, title in (("N'(X) empty", 'N′(X) = ∅ (the bound is the number of the case)'), ("N'(X) not empty", 'N′(X) ≠ ∅ (the bound is the number of the case plus 24·|N′(X)|, in (C2) plus 32·|N′(X)|, for the multiset with the largest count)')):
        print('**%s**' % title); print()
        print('| case | pairs (X, Y) | largest \\|Π\\| met | its bound | met? | the pair with the largest count (n, X, Y) |')
        print('|---|---|---|---|---|---|')
        for key in sorted(stat):
            if key[1] != state: continue
            s = stat[key]
            print('| %s | %d | %d | %d | %s | %s |' % (key[0], s[0], s[1], s[2], '**met**' if s[1] == s[2] else 'below', s[3] if (s[1] == s[2] or s[1] >= 2900) else ''))
        print()
    mxN = max([s[1] for k, s in stat.items() if k[1] == "N'(X) not empty"] or [0])
    mx0 = max([s[1] for k, s in stat.items() if k[1] == "N'(X) empty"] or [0])
    print('LARGEST: with N′(X) = ∅: %d; with N′(X) ≠ ∅: %d' % (mx0, mxN))
