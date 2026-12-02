# Does one of the four final texts state the value?  And small look-ups for part 5 (role J18).
import re
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md"}
for k, p in F.items():
    t = " ".join(open(ROOT + p, encoding="utf-8").read().split())
    hits = [m.start() for m in re.finditer(r"β\(18\)", t)]
    print(k, ": 'β(18)' %d times; '14401/65536' %d times" % (len(hits), t.count("14401/65536")))
    for h in hits:
        print("     …" + t[max(0, h - 70):h + 75] + "…")
print("RESULT claims: printed")
