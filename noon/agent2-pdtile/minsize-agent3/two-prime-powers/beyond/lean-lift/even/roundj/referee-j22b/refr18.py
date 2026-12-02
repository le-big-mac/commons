# Referee j22b, second look: T20's Remark 18 as it stands against the two replacements that T20's first referee
# required at its second look (R3, R4), and against T20's copy as at the second looks.
import re
EVEN = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
rep = flat("round20/report-referee-t20a-2.md")
fin = flat("round20/t20/result.final.md")
sec = flat("round20/t20/result.as-at-second-look.md")
def old_new(tag):
    k = rep.index("**%s. REQUIRED**" % tag)
    m = re.search(r"Old: ``(.*?)`` New: ``(.*?)``", rep[k:k + 3000])
    return m.group(1), m.group(2)
n = 0
for tag in ("R3", "R4"):
    old, new = old_new(tag)
    assert old in sec and old not in fin, tag
    assert new in fin and new not in sec, tag
    n += 4
    print("%s: the old words stand in T20's copy as at the second looks and not in the final text; the new words stand in the final text and not in that copy: ASSERTED" % tag)
    print("   old: %s" % old[:150])
    print("   new: %s" % new[:150])
k = fin.index("**Remark 18 (")
rem = fin[k:fin.index("**Theorem A20 (the table).**", k)]
last = rem.strip().split(". ")[-1]
print("the remark's own last sentence in the final text: …%s" % rem.strip()[-230:])
assert "And with 752 and 928 in place of 816 and 976" in rem and rem.index("And with 752 and 928") > rem.index("need neither")
assert "for the last sentence Lemmas P88′ and P106′ of this text and the columns of T18's rows (8,8,2) and (10,6,2)" in rem
assert "And with 752 and 928 in place of 816 and 976" in sec
n += 3
j = flat("roundj/j22/result.as-at-second-look.md")
assert "And with 752 and 928" not in j
n += 1
print("the sentence 'And with 752 and 928 …' follows 'need neither' in T20's remark, stood at the second looks already, and is not in the J22 text: ASSERTED")
print("assertions made: %d; all held" % n)
