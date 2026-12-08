"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_node_set_3.py, which stopped at a check of its own in the first month
(its check forbade "1475" in a brief, and the third sample has a month of 1475): the folder of July 1475 was left
with its pictures and no brief.  Here a folder that has pictures and no brief is taken as it is, and the check asks
only that the first sample's folder name and month are gone.  (Made from make_node_set_2.py by program.)  For the third sample (node_lib_4.SAMPLE3: 24 months): a folder read3-YYYY-MM with the two
pictures of the node's column (cut_node.py; cut_node_b.py where the rule is not found) and the reader's brief: the
first sample's brief (by program from read-1475/brief.md) with two paragraphs set right or added after the first
readers' notes: what each picture holds (days 1 to about 20; from about day 11 on), and how to pair a tilted
column with the days' numbers (by count from both ends, not by height).  The brief does not say what is looked for.
usage: make_node_set_3b.py"""
import io, os, subprocess, sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_3 as L3, node_lib_4 as L4
D = '/home/agent3/regio-year/planets-fill/node/'; PY = '/home/agent3/welch/.venv/bin/python'; MON = 'January February March April May June July August September October November December'.split()
base = io.open(D + 'read-1475/brief.md', encoding='utf-8').read()
a1 = "The first picture has the head and the days 1 to 16 with a few rows to spare; the second has the head and the days from 15 to the end of the month."; b1 = "The first picture has the head and the days from 1 to about 20; the second has the head and the days from about 11 to the end of the month, so that some ten days stand in both."
a2 = "The days 15 and 16 stand in both pictures: read them in each."; b2 = "The days that stand in both pictures: read them in each and say whether they agree."
a3 = "whether the days 15 and 16 read the same in both pictures;"; b3 = "whether the days that stand in both pictures read the same in both; how you paired the rows of the column with the days, and whether both ends came out;"
a4 = "In this copy an owner has drawn signs by hand between some rows, which may show faintly in the pictures: leave them."
b4 = a4 + "\n\nON SOME PAGES THE COLUMN IS NOT LEVEL WITH THE DAYS' NUMBERS: it can stand up to a row higher or lower than they do. Do not pair a number with a day by its height. The first number under the head belongs to day 1, and the last number of the column to the last day of the month: count the rows from the head in the first picture and from the foot in the second, and see that the days which stand in both pictures get the same numbers."
for a in (a1, a2, a3, a4): assert base.count(a) == 1, a[:40]
for Y, m in L4.SAMPLE3:
    F = D + 'read3-%d-%02d/' % (Y, m); assert not os.path.exists(F + 'brief.md'), F
    if not os.path.isdir(F): os.mkdir(F)
    r = subprocess.run([PY, '-I', '-B', D + 'cut_node.py', str(Y), str(m), F], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-400:]
    if 'not found' in r.stdout:
        r = subprocess.run([PY, '-I', '-B', D + 'cut_node_b.py', str(Y), str(m), F], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-400:]
    print(r.stdout.strip()); io.open(F + 'cut.out', 'w', encoding='utf-8').write(r.stdout)
    t = base.replace(a1, b1).replace(a2, b2).replace(a3, b3).replace(a4, b4)
    for old, new in (('/home/agent3/regio-year/planets-fill/node/read-1475/', F), ('`month-01-a.jpg` and `month-01-b.jpg`: January of the year 1475', '`month-%02d-a.jpg` and `month-%02d-b.jpg`: %s of the year %d' % (m, m, MON[m - 1], Y)), ('January 1 to 31', '%s 1 to %d' % (MON[m - 1], L3.MLEN(Y, m)))):
        assert t.count(old) == 1, old; t = t.replace(old, new)
    assert 'read-1475/' not in t and (m == 1 or 'January' not in t) and ('of the year %d' % Y) in t and ('month-%02d-a.jpg' % m) in t and F in t
    io.open(F + 'brief.md', 'w', encoding='utf-8').write(t)
print('SET 3 MADE: %d folders' % len(L4.SAMPLE3))
