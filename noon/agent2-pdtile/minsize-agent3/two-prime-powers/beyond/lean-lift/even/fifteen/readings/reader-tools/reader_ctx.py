"""Reader: print every place of a phrase in a file with some context.  usage: reader_ctx.py FILE PHRASE [BEFORE AFTER]"""
import sys
f, ph = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 200
s = open(f, encoding='utf-8').read()
k = s.find(ph); n = 0
print('==', f, repr(ph), 'count', s.count(ph))
while k >= 0 and n < 6:
    print('  [line %d] …%s…' % (s.count('\n', 0, k) + 1, s[max(0, k - b):k + len(ph) + a].replace('\n', ' ⏎ ')))
    n += 1; k = s.find(ph, k + 1)
