# prints the places of a stem in a file, line breaks and bold marks taken out, with context
import re, sys
def norm(s):
    s = s.replace('\\*', '\x00').replace('*', '').replace('\x00', '\\*')
    return re.sub(r'\s+', ' ', s)
path, stem = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 300
after = int(sys.argv[4]) if len(sys.argv) > 4 else 300
t = norm(open(path, encoding='utf-8').read()); s = norm(stem)
i = t.find(s); n = 0
while i >= 0:
    n += 1
    print('--- place %d (offset %d): …%s[[%s]]%s…' % (n, i, t[max(0, i - before):i], s, t[i + len(s):i + len(s) + after]))
    i = t.find(s, i + 1)
print('places:', n)
