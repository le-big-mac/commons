"""Z20b: puts result.md together from part01.md, part2.md, part37.md; copies lines of the outputs into the marks
@@LINES:file|file:pattern@@, the two tables of rows3.out into @@TABLE_Z2@@ and @@TABLE_Z3@@, and a table by row formed
from the lines '3-split ...' of the five outputs of t_z23.py into @@DIGEST@@.  No number is typed here."""
import re
text = open('part01.md').read() + open('part2.md').read() + open('part37.md').read()
a = text.index('## (0) In short'); b = text.index('## (1) What is claimed')
text = text[:a] + open('part0_new.md').read().rstrip('\n') + '\n\n' + text[b:]
text = text.rstrip('\n') + '\n' + open('part8.md').read()
def lines(m):
    files, pat = m.group(1).split('|'), m.group(2)
    out = []
    for f in files:
        got = [ln.rstrip() for ln in open(f) if re.search(pat, ln)]
        assert got, (f, pat)
        out += ['%s: %s' % (f, ln) if len(files) > 1 else ln for ln in got]
    return '```\n' + '\n'.join(out) + '\n```'
text = re.sub(r'@@LINES:([^:@]+):([^@]*)@@', lines, text)
rows = open('rows3.out').read()
t2 = rows[rows.index('TABLE_Z2') + 9:rows.index('TABLE_Z3')].strip()
t3 = rows[rows.index('TABLE_Z3') + 9:rows.index('END')].strip()
text = text.replace('@@TABLE_Z2@@', t2).replace('@@TABLE_Z3@@', t3)
agg = {}
for f in ('t_z23-fixed.out', 't_z23-rand-1.out', 't_z23-fam-1.out', 't_z23-famE-1.out', 't_z23-famE-2.out'):
    for ln in open(f):
        m = re.match(r'\s+3-split \((\d+), (\d+), (\d+)\), sizes modulo 5 \(([\d, ]+)\): multisets (\d+), largest \|Z\| (\d+), largest \|Y_E\| (\d+), largest \|Y_new\| (\d+)', ln)
        if not m: continue
        row = tuple(int(m.group(k)) for k in (1, 2, 3)); a = agg.setdefault(row, [0, 0, 0, 0, set()])
        a[0] += int(m.group(5)); a[1] = max(a[1], int(m.group(6))); a[2] = max(a[2], int(m.group(7))); a[3] = max(a[3], int(m.group(8)))
        a[4].add('(' + m.group(4).replace(' ', '') + ')')
dig = ['| 3-split | multisets | sizes modulo 5 met | largest \\|Y_E\\| | largest \\|Y_new\\| | largest \\|Z\\| |', '|---|---|---|---|---|---|']
for row in sorted(agg, reverse=True):
    a = agg[row]
    dig.append('| (%d,%d,%d) | %d | %s | %d | %d | %d |' % (row + (a[0], ' '.join(sorted(a[4], reverse=True)), a[2], a[3], a[1])))
text = text.replace('@@DIGEST@@', '\n'.join(dig))
assert '@@' not in text, text[text.index('@@') - 50:text.index('@@') + 80]
open('result.md', 'w').write(text)
print('result.md written:', len(text), 'characters,', text.count('\n'), 'lines')
