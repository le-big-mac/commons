# places of stems in a file (line breaks taken out), with some words around the first places
import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read().replace('\n', ' ')
for s in sys.argv[2:]:
    n = t.count(s)
    print('"%s": %d places in %s' % (s, n, p.split('/')[-2] + '/' + p.split('/')[-1]))
    j = t.find(s); k = 0
    while j >= 0 and k < 4:
        print('    …%s…' % t[max(0, j - 160):j + len(s) + 200])
        j = t.find(s, j + 1); k += 1
