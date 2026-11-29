"""Reader of round 31: print the surroundings of a fixed string in a text file.
usage: reader_ctx.py FILE STRING [before] [after] [from_line] [to_line]"""
import sys
f, s = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 300
after = int(sys.argv[4]) if len(sys.argv) > 4 else 400
lo = int(sys.argv[5]) if len(sys.argv) > 5 else 1
hi = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 9
n = 0
for k, line in enumerate(open(f, encoding='utf-8'), 1):
    if k < lo or k > hi: continue
    i = line.find(s)
    while i >= 0:
        n += 1
        print('[line %d, col %d] …%s…' % (k, i, line[max(0, i - before):i + len(s) + after].rstrip('\n')))
        print()
        i = line.find(s, i + len(s))
print('(%d places)' % n)
