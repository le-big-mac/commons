# Reader, sixteenth look: one more Old string, the two columns of the box in box_step_c.py, and words in the text
# that could claim the step.
import re
S = "/home/agent3/crosses/density/edge/reader-1/sixteenth/"
t = open(S + "note-tenth-5.md", encoding="utf-8").read(); b = open(S + "long/box_step_c.py", encoding="utf-8").read()
old = "make_note_tenth.py, mend_note_tenth.py, make_note_tenth_after_n.py."
print("Old %r occurs %d time(s) in the text; a backtick in it: %s" % (old, t.count(old), "`" in old))
for q in ("Sp = csc_matrix((ones, (link, np.arange(nl)))", "Sm = csc_matrix((-ones, (link, np.arange(nl)))", "u + rho, rho - u]", "hstack([Afl[:, keepc], Afl[:, [ncol - 1]], Sp, Sm])"):
    print("box_step_c.py has %r: %d time(s)" % (q, b.count(q)))
body = t[t.index("## 1. What is shown"):t.index("## 6. What is not shown")]
for w in (r"\bmy own\b", r"\bI found\b", r"\binvent", r"\bnew way\b", r"\bmy method\b", r"\bmy step\b", r"\bfirst\b"):
    hits = [body[max(0, m.start() - 50):m.end() + 50].replace("\n", " ") for m in re.finditer(w, body)]
    print("sections 1 to 5, %s: %d time(s) %s" % (w, len(hits), hits[:3]))
print("the title: %s" % t.split("\n")[0][:160])
line = [l for l in t.split("\n") if "(A step in a box that is then moved is the Boxstep method" in l][0]
print("the paragraph that holds the bracket begins: %r; the bracket stands at character %d of it, after %d other bracket(s) closed" % (line[:28], line.index("(A step in a box"), line[:line.index("(A step in a box")].count(").")))
