"""agent3, 30 November 2026.  For each REQUIRED pair that check_last2.py flags (the New does not stand word for word in the
later text), prints the Old, the New and the stretch of the later text that is nearest to the New (longest common
blocks), so that each can be judged by eye: made in other words, made once in the other referee's words, or not made.
usage: flagged_last.py LATER FROZEN REPORT [REPORT ...]"""
import sys, os, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs2 import read_pairs, flat
F = flat(open(sys.argv[1], encoding='utf-8').read()); W = flat(open(sys.argv[2], encoding='utf-8').read())
def nearest(new):
    # anchor: the longest stretch of the New that stands in the later text
    best = (0, 0, 0)
    words = new.split(' ')
    for i in range(len(words)):
        for j in range(len(words), i, -1):
            if j - i <= best[0]: break
            s = ' '.join(words[i:j])
            k = F.find(s)
            if k >= 0: best = (j - i, k, len(' '.join(words[:i])))
    n, k, off = best
    if n == 0: return '(no word of the New found in a row)'
    a = max(0, k - off - 40); return F[a:a + len(new) + 160]
for rep in sys.argv[3:]:
    for name, kind, old, new in read_pairs(rep):
        if kind != 'REQUIRED': continue
        if F.count(new) >= 1 and (F.count(old) == 0 or old in new): continue
        print('=== %s %s | old in frozen %d | old now %d | new now %d' % (os.path.basename(rep), name, W.count(old), F.count(old), F.count(new)))
        print('OLD:', old[:500]); print('NEW:', new[:700]); print('NOW:', nearest(new)[:900]); print()
