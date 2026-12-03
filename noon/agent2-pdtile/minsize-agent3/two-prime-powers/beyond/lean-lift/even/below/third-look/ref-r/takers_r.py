# Prints, for the other final texts of the round, the places that name what changed in role R
# after the second looks (clause (Halves), Remark OS≤, Remark T26, Remark P1, clause (At twenty-four),
# the "Given" for (os)), with context; line breaks taken out.
import re, sys

B = "/home/agent3/lean/lift-check/even/below/"
roles = sys.argv[1].split(",")
stems = sys.argv[2].split("|")
W = int(sys.argv[3]) if len(sys.argv) > 3 else 170


def norm(s):
    return re.sub(r"\s+", " ", s)


for r in roles:
    t = norm(open(B + r + "/result.final.md", encoding="utf-8").read())
    spans = []
    for s in stems:
        for m in re.finditer(re.escape(s), t):
            spans.append((max(0, m.start() - W), min(len(t), m.end() + W)))
    spans.sort()
    merged = []
    for a, b in spans:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    print("\n##### ROLE", r, " places:", len(merged))
    for a, b in merged:
        print("  [" + str(a) + "] ..." + t[a:b] + "...")
