# every passage of the new text given in quotation marks in the paragraphs that speak of the referee: is it in the referee's report?
import re
R = open("/home/agent3/lean/lift-check/even/kodd3/report-referee-u.md").read()
def norm(s):
    s = s.replace("**", "")
    s = re.sub(r"(?m)^\s*-\s+", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()
RN = norm(R)
T = open("/home/agent3/lean/lift-check/even/kodd3/u/result.md").read().split("\n")
for ln in [5, 44] + list(range(142, 154)) + list(range(168, 177)):
    P = T[ln - 1]
    q = [i for i, c in enumerate(P) if c == '"']
    k = 0; matched = []; unmatched = []
    while k < len(q):
        best = None
        for m in range(len(q) - 1, k, -1):
            seg = norm(P[q[k] + 1:q[m]])
            if len(seg) >= 1 and seg in RN: best = m; break
        if best is None:
            nxt = q[k + 1] if k + 1 < len(q) else len(P)
            unmatched.append(P[q[k] + 1:nxt]); k += 1
        else:
            matched.append(P[q[k] + 1:q[best]]); k = best + 1
    print("line %d: %d quotation marks; matched passages: %d (chars %d); not found as an opening:" % (ln, len(q), len(matched), sum(map(len, matched))))
    for u in unmatched: print("     ?? " + u[:230])
