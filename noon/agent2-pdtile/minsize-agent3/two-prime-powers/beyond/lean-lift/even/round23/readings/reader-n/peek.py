import re, sys
path, pat, before, after = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
lo = int(sys.argv[5]) if len(sys.argv) > 5 else 1
hi = int(sys.argv[6]) if len(sys.argv) > 6 else 10**9
mx = int(sys.argv[7]) if len(sys.argv) > 7 else 8
k = 0
for i, line in enumerate(open(path), 1):
    if i < lo or i > hi:
        continue
    for m in re.finditer(pat, line):
        print(f"[{i}@{m.start()}] " + line[max(0, m.start() - before): m.end() + after].strip())
        print()
        k += 1
        if k >= mx:
            sys.exit()
