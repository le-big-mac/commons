# Referee, second look: does each Old stretch stand exactly once in the text at the second look?  And: numbers of the old part 0 in the new.
import re
BASE = "/home/agent3/lean/lift-check/even/round21/t21/"
new = open(BASE + "result.as-at-second-look.md", encoding="utf-8").read()
old = open(BASE + "result.as-returned.md", encoding="utf-8").read()
olds = [
    "The least that the crude lemmas have to spare is 2424 (third case), then 2576 (the row (15,3,3)).",
    "These are upper bounds only, from the crude lemmas.",
    "O21 has a lemma that this text does not have (its Lemma C21: at that structure N_7(B) is exactly 10296 signings and |N′(D)| ≤ 876), and says itself that with Lemma B21 alone the number is 246038: **compatible, O21 stronger**.",
    "**In no statement that I compared did I find a conflict.**",
]
for s in olds:
    print(new.count(s), "time(s):", s[:90])
ol = old.split("\n")[4]
nl = "\n".join(new.split("\n")[4:7])
nums_old = set(re.findall(r"\d{3,}", ol))
nums_new = set(re.findall(r"\d{3,}", nl))
print("numbers of three or more digits in part 0 as returned that are not in the new part 0:", sorted(nums_old - nums_new))
allold = set(re.findall(r"\d{3,}", old))
allnew = set(re.findall(r"\d{3,}", new))
print("numbers of three or more digits anywhere in the text as returned that are nowhere in the new text:", sorted(allold - allnew))
for ph in ("246038 < 247170", "at most 247570", "92810", "9320"):
    print(repr(ph), "occurs", new.count(ph), "time(s) in the new text")
