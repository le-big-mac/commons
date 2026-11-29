import sys, re
# usage: w2-ctx.py FILE PATTERN [before] [after] [start-marker] [end-marker]
f, pat = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
s = open(f, encoding='utf-8').read()
if len(sys.argv) > 5:
    i = s.index(sys.argv[5]); j = s.index(sys.argv[6], i + 1) if len(sys.argv) > 6 else len(s); s = s[i:j]
n = 0
for m in re.finditer(pat, s):
    n += 1
    print('@%d: …%s…\n' % (m.start(), s[max(0, m.start() - b):m.end() + a].replace('\n', ' ⏎ ')))
print(n, 'matches')
