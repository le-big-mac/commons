import sys, re
# findw.py FILE STEM [WIDTH]: every occurrence of STEM (line breaks taken out) with WIDTH characters around it
p = sys.argv[1]; stem = sys.argv[2]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 200
lines = open(p, encoding='utf-8').read().split('\n')
for i, l in enumerate(lines, 1):
    for mm in re.finditer(re.escape(stem), l):
        a = max(0, mm.start() - 60); b = min(len(l), mm.end() + w)
        print(f"{i}@{mm.start()}: {l[a:b]}")
