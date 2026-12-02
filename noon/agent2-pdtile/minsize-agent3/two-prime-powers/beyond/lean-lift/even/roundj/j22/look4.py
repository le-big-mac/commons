import re
EVEN = "/home/agent3/lean/lift-check/even/"
t = open(EVEN + "round23/n22/result.final.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(t):
    if re.match(r"\*\*\d+\. Lemma N22", l) or re.match(r"\*\*Lemma N22", l):
        print(i + 1, l[:2600])
        print()
print("first lines:")
for l in t[:8]:
    print("   ", l[:1800])
