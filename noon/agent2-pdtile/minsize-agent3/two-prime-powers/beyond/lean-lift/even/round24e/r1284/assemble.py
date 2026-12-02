"""R1284: puts result.md together from parts/*.md and the outputs of the runs, so that no count of part 3 is typed.
usage: assemble.py"""
import glob, re, os

def read(p): return open(p).read()

# ---- the merged table of the pair tests
rows = {}; heads = []
files = sorted(glob.glob('pairs-*.out'))
total_pairs = 0; total_withN = 0
for f in files:
    lines = read(f).splitlines()
    assert os.path.getsize(f[:-4] + '.err') == 0, f
    m = re.match(r"family (\S+), seed (\d+): (\d+) pairs \(X, Y\) counted exactly, no assertion failed; (\d+) of them with N'\(X\) not empty; largest \|W\(Y\)\| met: (\d+); largest \|Pi\| met: (\d+) at (.*?); largest with N'\(X\) empty: (\d+)", lines[0])
    assert m, (f, lines[0][:200])
    heads.append((f, m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6)), int(m.group(8))))
    total_pairs += int(m.group(3)); total_withN += int(m.group(4))
    for ln in lines[2:]:
        if ' | ' not in ln: continue
        case, nx, cnt, big, bound, met, where = [x.strip() for x in ln.split(' | ', 6)]
        key = (case, nx)
        r = rows.setdefault(key, [0, -1, None, None])
        r[0] += int(cnt)
        if int(big) > r[1]: r[1] = int(big); r[2] = int(bound); r[3] = where
tab = ["| family | seed | pairs of classes counted | of them with N′(X) ≠ ∅ | largest \\|W(Y)\\| met | largest \\|Π\\| met | largest with N′(X) = ∅ |", "|---|---|---|---|---|---|---|"]
for f, fam, seed, cnt, wn, w, big, big0 in heads:
    tab.append('| %s | %d | %d | %d | %d | %d | %d |' % (fam, seed, cnt, wn, w, big, big0))
tab.append('| all | | %d | %d | %d | %d | %d |' % (total_pairs, total_withN, max(h[5] for h in heads), max(h[6] for h in heads), max(h[7] for h in heads)))
tab2 = ["| case of Lemma A128 | N′(X) | pairs of classes counted | largest \\|Π\\| met | the number of the case for that pair | met? |", "|---|---|---|---|---|---|"]
metlist = []
for key in sorted(rows):
    r = rows[key]
    met = 'MET' if r[1] == r[2] else 'below'
    tab2.append('| %s | %s | %d | %d | %d | %s |' % (key[0].replace("C3'", "C3′"), key[1].replace("N'(X) ", ''), r[0], r[1], r[2], met))
    if met == 'MET' and r[1] > 0: metlist.append(r[1])
pairs_block = '\n'.join(tab) + '\n\n' + '\n'.join(tab2)
maxpi_random = max(h[6] for h in heads)

def block(path, cut=None):
    if not os.path.exists(path): return '(no file %s)' % path
    assert os.path.getsize(path[:-4] + '.err') == 0, path
    s = read(path).rstrip('\n')
    if cut: s = '\n'.join(l if len(l) <= cut else l[:cut] + ' …' for l in s.splitlines())
    return '```\n' + s + '\n```'

p3 = read('parts/part3.tpl').rstrip('\n') + '\n\n' + read('parts/part3b.tpl').rstrip('\n') + '\n\n' + read('parts/part3c.tpl')
for name in re.findall(r'@@BLOCK:([^@]+)@@', p3):
    p3 = p3.replace('@@BLOCK:%s@@' % name, block(name))
p3 = p3.replace('@@PAIRSTABLES@@', pairs_block).replace('@@TOTALPAIRS@@', str(total_pairs)).replace('@@TOTALWITHN@@', str(total_withN)).replace('@@MAXPIRANDOM@@', str(maxpi_random))
p3 = p3.replace('@@METLIST@@', ', '.join(str(x) for x in sorted(set(metlist), reverse=True)))

# ---- numbers of the other outputs, looked up
import subprocess
rowfiles = sorted(glob.glob('row-*.out'))
rowcount = 0; maxsp = 0
for f in rowfiles:
    assert os.path.getsize(f[:-4] + '.err') == 0, f
    t = read(f)
    m = re.search(r'family \S+, seed \d+: (\d+) multisets of twenty-four elements', t); rowcount += int(m.group(1))
    m = re.search(r"largest S' met: (\d+)", t); maxsp = max(maxsp, int(m.group(1)))
known = read('row-known.out')
knownwt = re.search(r'Wt\(X u Z\) = (\d+)', known).group(1); knownpi = re.search(r'\|Pi\(X, Y\)\| = (\d+)', known).group(1)
l11 = read('lift-eleven.out').splitlines()[0]
assert 'Z_467775: 3187820 bad signings' in l11
spec11 = re.search(r'spec 467775:(\S+)', l11).group(1)
spec11 = '[' + ', '.join(x.split('*')[0] for x in spec11.split(',')) + ']'
assert all(x.endswith('*2') for x in re.search(r'spec 467775:(\S+)', l11).group(1).split(','))
t25b = read('lift-singles25b.out')
whole25b = re.search(r'X whole: total 3187812 in (\d+) lifts', t25b).group(1); split25b = re.search(r'X split: total 3186660 in (\d+) lifts', t25b).group(1)
assert len(re.findall(r'^[XY].*total', t25b, flags=re.M)) == 2
start = read('started.txt').strip()
end = subprocess.run(['date', '-u', '+%H:%M UTC'], capture_output=True, text=True).stdout.strip()
start = start.split(' ', 1)[1] if start.startswith('2026-12-02') else start

def wline(f):
    m = re.search(r'seed \d+: (\d+) multisets, (\d+) cuts, no assertion failed', read(f)); assert m, f
    assert os.path.getsize(f[:-4] + '.err') == 0, f
    return '%s multisets in %s cuts' % (m.group(1), m.group(2))

named = read('named.out')
assert named.count('|Pi| = ') == 6 and 'no assertion failed' in named
for tag, val in (('(a)', 10988), ('(b)', 10896), ('(c)', 10896), ('(d)', 10960), ('(e)', 11008), ('(k)', 10896)):
    assert re.search(r'^%s.*\|Pi\| = %d;' % (re.escape(tag), val), named, flags=re.M), (tag, val)
assert 'EQUAL' in read('second.out') and read('second.out').count('EQUAL') == 4
assert 'are equal for the' in read('cross.out')
def rowmax(label):
    return max(int(x) for f in rowfiles for x in re.findall(r'largest %s met: (\d+)' % re.escape(label), read(f)))

# the numbers of the row tests that the text names, looked up
for label, val in (('S_X', 7200), ('S_Y', 6336), ('S_ZD', 256), ('Wt(X u Z)', 7616), ("N'(B)", 30920), ("S' + N'", 34592), ("S'", 7200), ('|Pi|', 10896), ('III°', 65376)):
    assert rowmax(label) == val, (label, rowmax(label), val)
assert re.search(r'largest S_Y met: 0 ', read('row-sx.out')) and re.search(r'largest S_X met: 832 ', read('row-sy.out'))
assert re.search(r'largest S_Y met: 6336 at \(45, \[0, 0, 0, 0, 0, 0, 5, 13, 19, 20, 31, 37\]\)', read('row-sy.out'))
w16 = read('weights-sixteen.out'); assert 'largest weight met: 7504' in w16 and 'largest weight met: 6336' in read('weights-twelve.out')
x75 = read('pairs-x75-31.out'); assert x75.startswith('family x75, seed 31: 34406 pairs')
assert max(int(l.split(' | ')[3]) for l in x75.splitlines() if l.startswith('C3 X=(7, 5)')) == 4200
assert max(int(l.split(' | ')[3]) for l in x75.splitlines() if l.startswith('C3 X=(7, 5) (iii)')) == 2400
assert max(r[1] for key, r in rows.items() if key[0].startswith('C3 X=(7, 5)')) == 4200
for fn, n1, n2 in (('lift-pairs25.out', 'Z_42525: 3187812 bad signings', 15), ('lift-singles25.out', 'Z_42525: 3187812 bad signings', 5), ('lift-seven49.out', 'Z_59535: 3186660 bad signings', 3), ('lift-eleven.out', 'Z_467775: 3187820 bad signings', 4)):
    assert read(fn).count(n1) == n2 == read(fn).count('bad signings; outside F_0'), fn
assert "N' 28544" in read('lift-pairs25.out') and "N' 28552" in read('lift-eleven.out') and 'Z_8505: 3186660 bad signings' in read('lift-base.out')
assert max(r[1] for key, r in rows.items() if key[0].startswith('C3 X=(8, 2, 2)')) == 10896
assert max(r[1] for key, r in rows.items() if key[0].startswith('C2')) == 10960
assert max(r[1] for key, r in rows.items() if key[1] == "N'(X) empty") == 10896 == max(h[7] for h in heads)
assert re.search(r'^\(k\).*case C3 X=\(6, 4, 2\) \(iii\) level >= j_Y, Y=\(4, 2, 2\), its bound 10896 \(MET\)', named, flags=re.M)
assert re.search(r'^\(a\).*case C3 X=\(8, 2, 2\) \(iii\) level >= j_Y, Y=\(4, 2, 2\), its bound 10988 \(MET\)', named, flags=re.M)
assert re.search(r'^\(e\).*case C2 Y=\(4, 2, 2\), its bound 11152 \(below\)', named, flags=re.M)
assert knownwt == '7504' and knownpi == '10896'
# ---- after the referees' reports: the numbers that the revision names, looked up in the new outputs
rstart = read('started-after-referees.txt').strip().split(' ', 1)[1]
def has(f, *subs):
    assert os.path.getsize(f[:-4] + '.err') == 0, f
    t = read(f)
    for sub in subs: assert sub in t, (f, sub)
has('forms-lead.out', 'Z_6891885 (160 divisors)', '|Pi| = 11152 = 7456 (type A) + 192 (B1) + 3504 (B2)', "|N'(X)| = 8, |W(Y)| = 24, j_X = 2, j_Y = 1")
n2 = read('named2.out'); assert n2.count('|Pi| = ') == 10 and 'no assertion failed' in n2 and os.path.getsize('named2.err') == 0
for tag, val, extra in (('(g1)', 10988, "(iii) level >= j_Y, Y=(4, 2, 2), its bound 10988 (MET); |N'(X)| = 0, |O*(X)| = 146"), ('(a2)', 10988, "(ii) level < j_Y, its bound 10988 (MET); |N'(X)| = 8"),
                        ('(a3)', 10988, "(ii) level < j_Y, its bound 10988 (MET); |N'(X)| = 0"), ('(g2)', 10896, "case C2 Y=(4, 2, 2), its bound 10896 (MET); |N'(X)| = 0"),
                        ('(h1)', 5544, 'case C2 Y=(4, 3, 1), its bound 5544 (MET)'), ('(h2)', 7392, 'case C2 Y=(6, 1, 1), its bound 7392 (MET)'), ('(h3)', 6032, "case C2 Y=(6, 2), its bound 6032 (MET); |N'(X)| = 0"),
                        ('(h8)', 4900, 'case C3 X=(7, 4, 1), its bound 4900 (MET)'), ('(h4)', 5544, 'its bound 8268 (below)'), ('(h5)', 5544, 'its bound 6128 (below)')):
    line = [l for l in n2.splitlines() if l.startswith(tag + ' ')]; assert len(line) == 1 and ('|Pi| = %d;' % val) in line[0] and extra in line[0], (tag, line)
has('forms-named.out', '16 named pairs: the two criteria give the same |Pi|', '|Pi| = 11008 = 7456 (type A) + 48 (B1) + 3504 (B2)', '|Pi| = 10960 = 7456 (type A) + 0 (B1) + 3504 (B2)')
has('added-row.out', "Z_1215: 3180452 bad signings", "E 382536, S' 7168 = 7168 + 0 + 0 (S_X, S_Y, S_ZD), III° 65928, N' 24024; S' in N' 3360", '6|Pi| = 65928', "S' 512 = 0 + 0 + 512 (S_X, S_Y, S_ZD)", 'no assertion failed')
al = read('added-lifts.out'); assert al.count('III° 65928 = 6 * 10988') == 2 and al.count('III° 65760 = 6 * 10960') == 3 and 'no assertion failed' in al and os.path.getsize('added-lifts.err') == 0
has('added-wy.out', 'W_Y = 3960 + 594 a for all 495 placings of Z')
for f in ('pairs75-x75-41.out', 'pairs75-top-42.out', 'pairs755-44.out'):
    has(f, 'no assertion failed')
    for l in read(f).splitlines():
        if l.startswith('C3 X=(7, 5)'): assert int(l.split(' | ')[2]) <= 4200 and int(l.split(' | ')[3]) in (5488, 10080, 8592, 8112, 6816, 6384, 6336, 6048), l
assert 'largest a_N met: 0 (allowed 56)' in read('pairs75-x75-41.out') and 'largest a_N met: 0 (allowed 56)' in read('pairs75-top-42.out')
m = re.search(r'(\d+) of them with a_N > 0; largest a_N met: (\d+) \(allowed 56\)', read('pairs755-44.out')); assert m and int(m.group(1)) > 0 and 0 < int(m.group(2)) <= 56
assert 14227 + 14409 + 11393 + 13545 == 53574 == sum(h[3] for h in heads if h[0] in ('pairs-top-2.out', 'pairs-top5-3.out', 'pairs-forced5-4.out', 'pairs-forced-5.out'))
for a, b in (('t_pairs.py', 'pairs-top-2.out'), ('t_pairs.py', 'pairs-forced-5.out'), ('t_weights.py', 'weights-twelve.out'), ('t_weights.py', 'weights-sixteen.out'),
             ('pieces1284.py', 'lift-base.out'), ('pieces1284.py', 'lift-singles25.out'), ('pieces1284.py', 'lift-eleven.out'), ('pieces1284.py', 'lift-seven49.out'), ('pieces1284.py', 'lift-pairs25.out')):
    assert os.path.getmtime(a) > os.path.getmtime(b), (a, b)
import time as _t
def hms(f): return _t.strftime('%H:%M:%S', _t.gmtime(os.path.getmtime(f)))
assert (hms('t_pairs.py'), hms('pairs-top-2.out'), hms('pairs-forced-5.out'), hms('t_weights.py'), hms('weights-twelve.out'), hms('weights-sixteen.out'), hms('pieces1284.py'), hms('t_row.py'), hms('lift-base.out'), hms('lift-singles25.out')) == \
       ('06:12:37', '05:49:44', '06:04:45', '06:12:37', '06:08:23', '06:12:23', '06:12:50', '06:12:50', '06:05:01', '06:06:22')
has('v5.out', "(4504500 triples (x, y, z)", "largest |S_X| = 7168, |S_Y| = 6336, |S_ZD| = 512, |S'| = 7168, |S' u N'| = 32512, min(|S_X|, |S_Y|) = 560", "|S' u N'| = 32512 at x = (0, 2, 2, 4, 4), y = (8, 0, 0, 0, 0), z = (4, 0, 0, 0, 0)", "20 structures on Z_15 (20 of them with a signing in S')", '(7168, 0, 0, 25344, 32512)')
# ---- after the second looks
m2 = re.search(r'revised after the two reports between (\d\d:\d\d UTC) and (\d\d:\d\d UTC)', read('result.as-at-second-look.md')); assert m2 and m2.group(1) == rstart
rend = m2.group(2); lstart = read('started-last.txt').strip().split(' ', 1)[1]
has('last.out', "|Pi| = 10944 = 7440 (type A) + 48 (B1) + 3456 (B2) by both criteria", "(Y modulo 5: [0, 0, 0, 0, 1, 0, 1, 1])", 'no assertion failed')
lo = read('last.out'); assert lo.count("3152356 bad signings; E 382536, S' 0, III° 65664 = 6 * 10944, N' 0") == 5 and lo.count('III° 65760 = 6 * 10960') == 5
assert "(7,5) (as returned): {" in read('hc.out') and 'after the second looks: (r1) 10944' in read('hc.out')
values = dict(METLIST=', '.join(str(x) for x in sorted(set(metlist), reverse=True)), TOTALPAIRS=total_pairs, MAXPIRANDOM=maxpi_random,
              ROWCOUNT=rowcount, MAXSP=maxsp, KNOWNWT=knownwt, KNOWNPI=knownpi, SPEC11=spec11, START=start, END=end, TOTALWITHN=total_withN, RSTART=rstart, REND=rend, LSTART=lstart, LEND=end,
              WHOLE25B=whole25b, SPLIT25B=split25b, NFAM=len(heads), W12=wline('weights-twelve.out'), W12B=wline('weights-twelve-built.out'),
              W16=wline('weights-sixteen.out'))
assert maxpi_random == 10960 and maxsp == 7200 and len(heads) == 9, (maxpi_random, maxsp, len(heads))


def fill(t):
    t = t.replace('@@REMARKL@@', read('parts/remarkL.md').rstrip('\n'))
    for k, v in values.items(): t = t.replace('@@%s@@' % k, str(v))
    left = re.findall(r'@@[A-Z0-9:._-]+@@', t)
    assert not left, left
    return t


text = ''
for part in ('part0.md', 'part1.md', 'added1.md', 'part2.md', 'added2.md'):
    text += read('parts/' + part).rstrip('\n') + '\n\n'
text += p3.rstrip('\n') + '\n\n'
for part in ('part4.md', 'part5.md', 'part6.md', 'part7.md', 'part8.md'):
    text += read('parts/' + part).rstrip('\n') + '\n\n'
text = fill(text)
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d lines; pairs of classes in the tables of the text as returned: %d; revision from %s to %s; last replacements from %s to %s' % (len(text), text.count('\n'), total_pairs, values['RSTART'], values['REND'], values['LSTART'], values['LEND']))
