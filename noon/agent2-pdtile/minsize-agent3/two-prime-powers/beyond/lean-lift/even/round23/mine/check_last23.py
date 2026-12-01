"""agent3, 30 November 2026.  Round 23: an author's last replacements held against the six second-look reports.
Pairs by mine/pairs23.py, over ALL six reports, taking those whose Old stands once in this text as frozen for the second
looks (a replacement may come from a referee of another text).  Three parts, as round20/mine/check_last2.py,
flagged_last.py and removed_runs.py:
  1. for every pair: how often the Old stood in the frozen text, whether it still stands, whether the New stands;
  2. for every REQUIRED pair whose New does not stand word for word: Old, New and the nearest stretch of the later text;
  3. what the replacements REMOVED: every run of words of the frozen text that no longer stands (word-level diff), with
     whether it lies at a referee's Old.
usage: check_last23.py {t23|k23|o23|n22} [LATER]     (LATER defaults to X/result.md; run in round23/)"""
import re, sys, os, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs23 import pairs_of, flat
T = sys.argv[1]; later = sys.argv[2] if len(sys.argv) > 2 else '%s/result.md' % T
REFS = ['t23a', 't23b', 't23c', 'k23', 'o23', 'n22']
Wraw = open('%s/result.as-at-second-look.md' % T, encoding='utf-8').read(); Fraw = open(later, encoding='utf-8').read()
W, F = flat(Wraw), flat(Fraw)
print('text %s: frozen for the second looks %d words; later (%s) %d words' % (T, len(Wraw.split()), later, len(Fraw.split())))
items = []
for r in REFS:
    for i, p in enumerate(pairs_of(r)):
        if p['where'] == [T]: items.append((r, i + 1, p['kind'], p['old'], p['new']))
print('\n== 1. the pairs for this text: %d (%d REQUIRED, %d OFFERED)' % (len(items), sum(x[2] == 'REQUIRED' for x in items), sum(x[2] == 'OFFERED' for x in items)))
bad = []
for r, i, kind, old, new in items:
    ok = F.count(new) >= 1 and (F.count(old) == 0 or old in new)
    if kind == 'REQUIRED' and not ok: bad.append((r, i, kind, old, new))
    print('%-5s %2d %-8s | old in frozen: %d | old now: %d | new now: %d %s | %s' % (r, i, kind, W.count(old), F.count(old), F.count(new), '' if ok else ('  <-- NOT MADE AS GIVEN' if kind == 'REQUIRED' else '  (not taken word for word)'), old[:50]))
print('required replacements not made as given: %d' % len(bad))
def nearest(new):
    best = (0, 0, 0); words = new.split(' ')
    for i in range(len(words)):
        for j in range(len(words), i, -1):
            if j - i <= best[0]: break
            k = F.find(' '.join(words[i:j]))
            if k >= 0: best = (j - i, k, len(' '.join(words[:i])))
    n, k, off = best
    if n == 0: return '(no word of the New found in a row)'
    a = max(0, k - off - 40); return F[a:a + len(new) + 200]
print('\n== 2. the required replacements not made as given, each with the nearest stretch of the later text')
for r, i, kind, old, new in bad:
    print('--- %s %d | old now %d | new now %d' % (r, i, F.count(old), F.count(new))); print('OLD:', old[:600]); print('NEW:', new[:900]); print('NOW:', nearest(new)[:1200]); print()
print('== 3. what was removed (runs of words of the frozen text that no longer stand)')
a, b = Wraw.split(), Fraw.split(); olds = [x[3] for x in items]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False); n = inold = ins = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ('replace', 'insert'): ins += j2 - j1
    if tag in ('replace', 'delete'):
        run = ' '.join(a[i1:i2]); n += 1
        hit = any(run in o or o in ' '.join(a[max(0, i1 - 60):i2 + 60]) for o in olds); inold += hit
        print('%s removed (%d words): …%s [[%s]] %s…' % ('OLD   ' if hit else 'OTHER ', i2 - i1, ' '.join(a[max(0, i1 - 6):i1]), run[:300], ' '.join(a[i2:i2 + 5])))
print('removed runs: %d (%d at a referee\'s Old, %d other); words added: %d; words frozen %d, later %d' % (n, inold, n - inold, ins, len(a), len(b)))
