"""Reader of the words, round sec49: print each occurrence of a phrase in a file with context (line breaks taken out).
usage: ctxw.py FILE WIDTH_BEFORE WIDTH_AFTER PHRASE [PHRASE ...]     (case-sensitive; -i as first arg for insensitive)"""
import sys, re, io, os
a = sys.argv[1:]
ins = False
if a[0] == '-i': ins = True; a = a[1:]
path, wb, wa = os.path.expanduser(a[0]), int(a[1]), int(a[2])
s = io.open(path, encoding='utf-8').read()
flat = re.sub(r'\s+', ' ', s)
hay = flat.lower() if ins else flat
for ph in a[3:]:
    p = re.sub(r'\s+', ' ', ph); q = p.lower() if ins else p
    n = hay.count(q); print('=== %r: %d time(s) in %s' % (ph, n, os.path.basename(path)))
    k = -1; shown = 0
    while True:
        k = hay.find(q, k + 1)
        if k < 0 or shown >= 12: break
        shown += 1
        print('  [%d] …%s…' % (k, flat[max(0, k - wb):k + len(p) + wa]))
