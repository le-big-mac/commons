# Second look: is the head and part 0 of the assembled text the same as the copy in the author's account?
import re, sys
txt = open("../n1/result.as-at-second-look.md").read().split("\n")
acc = open("../report-n1-after-referees.md").read()
i0 = acc.index("## The new title, first sentence and part 0")
acc = acc[i0:]
def norm(s):
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()
head = [l for l in txt[:16] if l.strip()]
accn = norm(acc)
for n, l in enumerate(head):
    s = norm(l)
    s2 = s.lstrip("# ")
    ok = s2 in accn
    print(n, len(s2.split()), "words; in the account's copy word for word:", ok, "|", s2[:70])
    if not ok:
        # find the first difference by longest common prefix against any position
        k = 40
        while k < len(s2) and s2[:k] in accn:
            k += 20
        print("   first difference near:", s2[max(0, k - 60):k + 60])
