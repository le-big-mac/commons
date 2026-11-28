import sys, re
s = open(sys.argv[1], encoding='utf-8').read()
w = int(sys.argv[2])
for pat in sys.argv[3:]:
    for m in re.finditer(pat, s):
        ln = s.count('\n', 0, m.start()) + 1
        print(f"[{pat}] line {ln}: …" + s[max(0, m.start() - w):m.end() + w].replace('\n', ' ⏎ ') + "…")
