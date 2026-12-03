# Second look: every place of the revised text where a decimal number stands after a sign or word of bound.
import re
T = open('/home/agent3/lean/lift-check/even/below/l1/result.as-at-second-look.md').read()
num = r'\d+\.\d+(?:…)?(?:·10\^\(−\d+\))?'
pat = re.compile(r'(≤|<|≥|>|at most|at least|below|above|less than|more than|allows|bound(?:ed)? by|within)\s+(?:about\s+)?(' + num + ')')
seen = {}
for m in pat.finditer(T):
    key = (m.group(1), m.group(2))
    line = T.count('\n', 0, m.start()) + 1
    if key not in seen:
        a = max(0, m.start() - 70); b = min(len(T), m.end() + 25)
        seen[key] = [line, T[a:b].replace('\n', ' '), 1]
    else:
        seen[key][2] += 1
print(f"{len(seen)} different (word, number) pairs")
for (rel, n), (line, ctx, cnt) in sorted(seen.items(), key=lambda kv: kv[1][0]):
    print(f"L{line} x{cnt} [{rel} {n}] …{ctx}…")
