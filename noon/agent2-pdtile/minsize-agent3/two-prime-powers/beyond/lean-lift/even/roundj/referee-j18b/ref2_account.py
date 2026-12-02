# Referee j18b, second look: do the head, the first sentence and part 0 that the author's account carries stand
# word for word in the revised text?
ROOT = "/home/agent3/lean/lift-check/even/roundj/"
acc = open(ROOT + "report-j18-after-referees.md", encoding="utf-8").read()
txt = " ".join(open(ROOT + "j18/result.as-at-second-look.md", encoding="utf-8").read().split())
a = acc.index("## The head of the theorem, as it now stands")
paras = [" ".join(p.split()) for p in acc[a:].split("\n\n")]
paras = [p for p in paras if p and not p.startswith("## ")]
miss = [p for p in paras if p not in txt]
print("paragraphs of the account from 'The head of the theorem' on:", len(paras), "; not word for word in the revised text:", len(miss))
for p in miss: print("   NOT THERE:", p[:200])
