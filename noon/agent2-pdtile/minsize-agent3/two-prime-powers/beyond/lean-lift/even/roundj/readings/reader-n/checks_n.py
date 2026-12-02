"""Reader of the numbers, section 48: the small numbers, each formed again from its file.
(1) first splits; (2) fractions; (3) required changes counted from the twelve reports; (4) times and durations;
(5) word counts; (6) Brier scores from the score tables; (7) the numbers that T24's "Given" takes for 18, 20, 22."""
import re, math, os, glob
from fractions import Fraction as Fr
RJ = '/home/agent3/lean/lift-check/even/roundj/'
def load(p): return open(p, encoding='utf-8').read()

print('(1) partitions of m into at most three parts (the first splits):')
for m in (18, 20, 22, 24):
    P = [(a, b, c) for a in range(m, 0, -1) for b in range(a, -1, -1) for c in range(b, -1, -1) if a + b + c == m]
    by = {k: sum(1 for p in P if sum(1 for x in p if x) == k) for k in (1, 2, 3)}
    print('   m = %d: %d  (one part %d, two parts %d, three parts %d)' % (m, len(P), by[1], by[2], by[3]))

print('(2) fractions in lowest terms:')
for a, b, s in ((57604, 262144, '14401/65536'), (219190, 1048576, '109595/524288'), (836930, 4194304, '418465/2097152'), (3206110, 16777216, '1603055/8388608')):
    f = Fr(a, b); print('   %d/%d = %s  (section: %s) %s   b = 2^%d; sum 0: C = %d; outside: %d; share %.6f' % (a, b, f, s, 'OK' if str(f) == s else 'DIFFERENT', int(math.log2(b)), math.comb(int(math.log2(b)), int(math.log2(b)) // 2), a - math.comb(int(math.log2(b)), int(math.log2(b)) // 2), a / b))

print('(3) required changes, counted from the reports (numbered items under the heading "Required changes", up to the next heading or a line "Offered"; items that begin with "Offered" left out):')
tot = {}
for look, suffix in (('first', ''), ('second', '-2')):
    row = []
    for r in ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b'):
        t = load(RJ + 'report-referee-%s%s.md' % (r, suffix))
        t = t[t.index('## Report ('):]
        L = t.split('\n')
        k = [i for i, l in enumerate(L) if re.match(r'#+ *(\d+\. )?Required changes', l)]
        assert len(k) == 1, (r, suffix, k)
        n = 0; offered = 0; nums = []
        for l in L[k[0] + 1:]:
            if re.match(r'#+ ', l): break
            if re.match(r'\*{0,2}Offered[.:]?\*{0,2}\s*$', l.strip()) or re.match(r'\*\*Offered', l.strip()) and not re.match(r'\*\*Offered,', l.strip()): break
            mm = re.match(r'(\*\*)?R?(\d+)\. ', l)
            if mm:
                if re.match(r'(\*\*)?R?\d+\. \*\*Offered', l): offered += 1; continue
                n += 1; nums.append(int(mm.group(2)))
        assert nums == list(range(1, n + 1)), (r, suffix, nums)
        row.append(n)
        print('   %s look, %s: %d required (numbers %s to %s)%s' % (look, r, n, nums[0], nums[-1], '; %d more numbered items marked "Offered"' % offered if offered else ''))
    tot[look] = row; print('   %s looks: %s, sum %d' % (look, row, sum(row)))

print('(4) times (files *time*.txt) and durations in minutes:')
T = {os.path.basename(f): load(f).strip() for f in glob.glob(RJ + '*time*.txt')}
def mins(a, b):
    ah, am = map(int, a.split(':')); bh, bm = map(int, b.split(':')); return (bh * 60 + bm) - (ah * 60 + am)
a0 = T['launch-time-authors-j.txt']; r0 = T['launch-time-referees-j.txt']; s0 = T['sent-time-j-after-referees.txt']
print('   authors launched', a0, '; back after', [mins(a0, T['return-time-%s.txt' % r]) for r in ('j18', 'j20', 'j22')])
print('   referees launched', r0, '; back after', [mins(r0, T['return-time-referee-%s.txt' % r]) for r in ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b')])
print('   reports sent', s0, '; revisions back after', [mins(s0, T['return-time-%s-after-referees.txt' % r]) for r in ('j18', 'j20', 'j22')])
print('   second looks back after', [mins(T['second-looks-launch-time-%s.txt' % r[:3]], T['second-look-return-time-%s.txt' % r]) for r in ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b')])
print('   last replacements back after', [mins(T['sent-time-%s-last.txt' % r], T['return-time-%s-final.txt' % r]) for r in ('j18', 'j20', 'j22')])
print('   time files:', len(T))

print('(5) words (split on white space):')
for f in ('brief-j-COMMON.md',) + tuple('%s/result.%s.md' % (r, s) for s in ('as-returned', 'as-at-second-look', 'final') for r in ('j18', 'j20', 'j22')):
    print('   %-36s %d' % (f, len(load(RJ + f).split())))

print('(6) the three score tables: items on the side given less than even odds, and the Brier score:')
for s in ('authors', 'referees', 'second-looks'):
    t = load(RJ + 'score-%s-j.md' % s)
    rows = re.findall(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| (yes|no) \|', t)
    wrong = [int(i) for i, p, c in rows if (float(p) < 0.5) == (c == 'yes')]
    br = sum((float(p) - (1 if c == 'yes' else 0)) ** 2 for i, p, c in rows) / len(rows)
    print('   %-13s %d items; on the wrong side: %d %s; Brier %.4f; its own closing line: %s' % (s, len(rows), len(wrong), wrong, br, re.findall(r'\*\*Of \d+ expectations.*?\*\*', t)))
    if s == 'second-looks':
        alt = {i: (p, c) for i, p, c in rows}
        def brier(flip):
            return sum((float(p) - (1 if (c == 'yes') != (i in flip) else 0)) ** 2 for i, p, c in rows) / len(rows)
        def nwrong(flip):
            return sum(1 for i, p, c in rows if (float(p) < 0.5) == ((c == 'yes') != (i in flip)))
        for flip in (('2',), ('5',), ('2', '5')):
            print('       with item(s) %s read the other way: %d on the wrong side, Brier %.4f' % (','.join(flip), nwrong(flip), brier(flip)))

print('(7) what T24\'s "Given" takes for eighteen, twenty and twenty-two elements:')
t = load('/home/agent3/lean/lift-check/even/round24e/t24/result.final.md')
m = re.search(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', t); b = [int(x) for x in m.group(1).split(',')]
assert len(b) == 23
for r in (18, 20, 22):
    print('   b(%d) = %d; Z(%d) = %d; O(%d) = b − Z = %d' % (r, b[r - 1], r, math.comb(r, r // 2), r, b[r - 1] - math.comb(r, r // 2)))
print('   3206110 − C(24,12) =', 3206110 - math.comb(24, 12))
for q in ('b(r) = 2^r·β(r)', 'O(r) = b(r) − Z(r)', 'let O(r) be a number such that every multiset of r elements has at most O(r) bad signings outside its F_0',
          'β(18), β(20) as the briefs give them, "given those texts together"', 'β(22) by the ten texts of round22 as the brief of round24b gives it', 'n odd, B a multiset of twenty-four elements of Z_n'):
    print('   stands in T24 %d time(s): %s' % (t.count(q), q))
