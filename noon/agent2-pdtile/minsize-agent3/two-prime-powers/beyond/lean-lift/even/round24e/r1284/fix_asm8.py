"""R1284, after the referees' reports: assemble.py puts the new parts in, looks the times of the revision up, checks the
numbers that the revision names against the new outputs, and no longer writes final-message.md (that file is the
message as returned and stays as it is)."""
s = open('assemble.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep("p3 = read('parts/part3.tpl')", "p3 = read('parts/part3.tpl').rstrip('\\n') + '\\n\\n' + read('parts/part3b.tpl')")
rep("for part in ('part0.md', 'part1.md', 'part2.md'):", "for part in ('part0.md', 'part1.md', 'added1.md', 'part2.md', 'added2.md'):")
rep("for part in ('part4.md', 'part5.md', 'part6.md', 'part7.md'):", "for part in ('part4.md', 'part5.md', 'part6.md', 'part7.md', 'part8.md'):")
i = s.index("short = ''\n"); s = s[:i] + '''print('result.md written: %d characters, %d lines; pairs of classes in the tables of the text as returned: %d; revision from %s to %s' % (len(text), text.count('\\n'), total_pairs, values['RSTART'], values['REND']))
'''
rep("START=start, END=end, TOTALWITHN=total_withN,", "START=start, END=end, TOTALWITHN=total_withN, RSTART=rstart, REND=end,")
rep("values = dict(METLIST=", '''# ---- after the referees' reports: the numbers that the revision names, looked up in the new outputs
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
m = re.search(r'(\\d+) of them with a_N > 0; largest a_N met: (\\d+) \\(allowed 56\\)', read('pairs755-44.out')); assert m and int(m.group(1)) > 0 and 0 < int(m.group(2)) <= 56
assert 14227 + 14409 + 11393 + 13545 == 53574 == sum(h[3] for h in heads if h[0] in ('pairs-top-2.out', 'pairs-top5-3.out', 'pairs-forced5-4.out', 'pairs-forced-5.out'))
for a, b in (('t_pairs.py', 'pairs-top-2.out'), ('t_pairs.py', 'pairs-forced-5.out'), ('t_weights.py', 'weights-twelve.out'), ('t_weights.py', 'weights-sixteen.out'),
             ('pieces1284.py', 'lift-base.out'), ('pieces1284.py', 'lift-singles25.out'), ('pieces1284.py', 'lift-eleven.out'), ('pieces1284.py', 'lift-seven49.out'), ('pieces1284.py', 'lift-pairs25.out')):
    assert os.path.getmtime(a) > os.path.getmtime(b), (a, b)
import time as _t
def hms(f): return _t.strftime('%H:%M:%S', _t.gmtime(os.path.getmtime(f)))
assert (hms('t_pairs.py'), hms('pairs-top-2.out'), hms('pairs-forced-5.out'), hms('t_weights.py'), hms('weights-twelve.out'), hms('weights-sixteen.out'), hms('pieces1284.py'), hms('t_row.py'), hms('lift-base.out'), hms('lift-singles25.out')) == \\
       ('06:12:37', '05:49:44', '06:04:45', '06:12:37', '06:08:23', '06:12:23', '06:12:50', '06:12:50', '06:05:01', '06:06:22')
values = dict(METLIST=''')
open('assemble.py', 'w').write(s)
