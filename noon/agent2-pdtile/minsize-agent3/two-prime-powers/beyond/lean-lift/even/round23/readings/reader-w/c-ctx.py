import re, sys
# usage: c-ctx.py FILE PATTERN [before after]  -- prints normalised context of each regex hit
t = re.sub(r'\s+', ' ', open(sys.argv[1], encoding='utf-8').read())
b = int(sys.argv[3]) if len(sys.argv) > 3 else 300
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
n = 0
for m in re.finditer(sys.argv[2], t):
    n += 1
    if n > 6: break
    print('...' + t[max(0, m.start() - b): m.end() + a] + '...\n')
print('hits:', len(re.findall(sys.argv[2], t)))
