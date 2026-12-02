# Second look: contexts of given words in the revised text (line number; the words around), read only.
import sys
lines = open('../r888/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
w = int(sys.argv[1])
for pat in sys.argv[2:]:
    print('###', pat)
    for i, ln in enumerate(lines, 1):
        s = 0
        while True:
            j = ln.find(pat, s)
            if j < 0:
                break
            print('  line %d: …%s…' % (i, ln[max(0, j - w):j + len(pat) + w]))
            s = j + len(pat)
