import sys,re
path, pat, before, after = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
lo = int(sys.argv[5]) if len(sys.argv)>5 else 1
hi = int(sys.argv[6]) if len(sys.argv)>6 else 10**9
lines = open(path, encoding='utf-8').read().split('\n')
for i,l in enumerate(lines, 1):
    if i<lo or i>hi: continue
    for m in re.finditer(re.escape(pat), l):
        s = max(0, m.start()-before); e = min(len(l), m.end()+after)
        print(f"[line {i} col {m.start()}] ...{l[s:e]}...")
        print()
