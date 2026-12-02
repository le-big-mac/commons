# prints the surroundings of a phrase in a file: ctx.py FILE PHRASE [WIDTH]
import sys
f, ph = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 220
for no, line in enumerate(open(f, encoding='utf-8'), 1):
    low = line
    start = 0
    while True:
        k = low.find(ph, start)
        if k < 0:
            break
        print('%s:%d: …%s…' % (f.split('/')[-2] + '/' + f.split('/')[-1], no, line[max(0, k - w):k + len(ph) + w].replace('\n', ' ')))
        start = k + len(ph)
