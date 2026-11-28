import sys, re
s = open(sys.argv[1], encoding='utf-8').read().split('\n')
pat = sys.argv[2]; w = int(sys.argv[3])
for n in sys.argv[4:]:
    l = s[int(n) - 1]
    for m in re.finditer(pat, l):
        print(f"line {n} @{m.start()}: …" + l[max(0, m.start() - w):m.end() + w] + "…")
