"""One-off: sa's text among the texts that a fragment may be checked against; one wording put right."""
p = "build_e.py"; s = open(p, encoding="utf-8").read()
old = 'BRIEF="below/brief-below-e.md")'
new = 'BRIEF="below/brief-below-e.md", SA="below/sa/result.final.md")'
assert s.count(old) == 1; open(p, "w", encoding="utf-8").write(s.replace(old, new))
p = "text_e.src.md"; s = open(p, encoding="utf-8").read()
old = '(the one place of the inequality is in a sentence on what the planner aims at, by my look at it)'
new = '(the one place of the inequality is in its list of what is not proved: "{{f:T:SA|β(m) < 1/√m for any m}}")'
assert s.count(old) == 1; s = s.replace(old, new)
old = '`patch1.py` to `patch4.py` (edits'
new = '`patch1.py` to `patch5.py` (edits'
assert s.count(old) == 1; s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT patch5 done")
