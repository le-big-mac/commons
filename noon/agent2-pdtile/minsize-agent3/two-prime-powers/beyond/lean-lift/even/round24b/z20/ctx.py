"""Z20 helper: prints every place of each given phrase in a file, with its line number and some context.
usage: ctx.py FILE WIDTH PHRASE..."""
import sys
t = open(sys.argv[1], encoding='utf-8').read(); w = int(sys.argv[2])
for pat in sys.argv[3:]:
    print('--- %r: %d' % (pat, t.count(pat)))
    i = t.find(pat)
    while i >= 0:
        ln = t.count('\n', 0, i) + 1
        print('  l.%d: …%s…' % (ln, t[max(0, i - w):i + len(pat) + w].replace('\n', ' ⏎ ')))
        i = t.find(pat, i + 1)
