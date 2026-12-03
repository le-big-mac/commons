# Second look: every place of the revised text where a given string stands, with its surroundings.
import sys, re
T = open('/home/agent3/lean/lift-check/even/below/l1/result.as-at-second-look.md').read()
lines = T.split('\n')
W = int(sys.argv[1])
for pat in sys.argv[2:]:
    n = 0
    out = []
    for i, l in enumerate(lines, 1):
        for m in re.finditer(re.escape(pat), l):
            n += 1
            a = max(0, m.start() - W); b = min(len(l), m.end() + W)
            out.append(f"   L{i}: …{l[a:b]}…")
    print(f"== '{pat}': {n} places")
    for o in out: print(o)
