# wd.py -- reads the word-level diff (git --word-diff=porcelain) of the text as returned against the text at the second look
# and prints every place where words of the text as returned were removed or replaced: new line number, the words before,
# what was removed, what stands in its place (cut to a length).  usage: wd.py FILE [MINLINE MAXLINE]
import sys, re
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
newline = 0; ctx = ''; rem = ''; add = ''; out = []
def flush():
    global rem, add, ctx
    if rem or add:
        out.append((newline, ctx[-70:], rem, add))
    if rem or add: ctx = (ctx + ' ' + add)[-200:]
    rem = ''; add = ''
for ln in lines:
    if ln.startswith('@@'):
        flush()
        m = re.match(r'@@ -(\d+)(?:,\d+)? \+(\d+)', ln); newline = int(m.group(2)); ctx = ''
    elif ln.startswith('---') or ln.startswith('+++') or ln.startswith('diff ') or ln.startswith('index '):
        continue
    elif ln.startswith(' '):
        flush(); ctx = (ctx + ' ' + ln[1:])[-200:]
    elif ln.startswith('-'):
        rem += (' ' if rem else '') + ln[1:]
    elif ln.startswith('+'):
        add += (' ' if add else '') + ln[1:]
    elif ln.startswith('~'):
        flush(); newline += 1; ctx = ''
flush()
nrem = 0
for (nl, c, r, a) in out:
    if lo <= nl <= hi and r:
        nrem += 1
        print('L%d | ...%s | REMOVED: [%s] | NOW: [%s]%s' % (nl, c, r[:260], a[:260], ' (+%d more characters)' % (len(a) - 260) if len(a) > 260 else ''))
print('places with removed words between the lines', lo, 'and', hi, ':', nrem)
