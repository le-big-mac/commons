# tbgiven.py FILE [STEM ...] : every statement head of FILE that carries a "Given" (a line that begins with ** or a list mark and
# has "*Given"), with its name, the "Given" segment and the stems of values for eighteen or more elements found in it.
# With STEMs: only the heads whose name contains one of them, printed whole (the Given segment whole).
import sys, re
path = sys.argv[1]
want = sys.argv[2:]
s = open(path, encoding='utf-8').read().split('\n')
VAL = ['β(18)', 'β(19)', 'β(20)', 'β(21)', 'β(22)', 'β(23)', 'β(24)', 'b(18)', 'b(19)', 'b(20)', 'b(21)', 'b(22)', 'b(23)', 'b(24)',
       'O(18)', 'O(19)', 'O(20)', 'O(21)', 'O(22)', 'O(23)', '8984', '57604', '34434', '219190', '131498', '836930', '501954', '3206110',
       '65526', '248462', '947100', '14401/65536', '109595/524288', 'Theorem A18', 'Theorem A20', 'Theorem A22', 'Theorem A24',
       'Theorem 1', 'Theorem M', 'Corollary B', 'as the brief gives', 'joined', 'Theorem R', 'Theorem O']
n = 0
for i, l in enumerate(s, 1):
    if '*Given' not in l:
        continue
    m = re.match(r'^(?:[-*>\s]*)\*\*(.{0,160}?)\*\*', l)
    name = m.group(1) if m else l[:80]
    a = l.index('*Given')
    # the Given segment: to the first ".*" or ")*" that closes the italic, after a
    z = re.search(r'[.)]\*(?:\s|$)', l[a + 1:])
    seg = l[a:a + 1 + z.end()] if z else l[a:a + 1500]
    hits = [v for v in VAL if v in seg]
    if want and not any(w in name for w in want):
        continue
    n += 1
    if want:
        print('[line %d] %s\n   %s\n   STEMS: %s\n' % (i, name, seg, hits))
    else:
        print('[line %d] %s | %d chars | STEMS: %s' % (i, name[:90], len(seg), hits))
print('heads with a "Given":', n)
