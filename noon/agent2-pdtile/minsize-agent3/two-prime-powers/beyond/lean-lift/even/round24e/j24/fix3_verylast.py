# fix3_verylast.py -- one-off: a phrase of my own text is not put between quotation marks (check (g) took it for a phrase of five final texts).
p = open("patch_verylast.py", encoding="utf-8").read()
old = "and in the summary under (1) \\\"these last replacements\\\", which meant the replacements before the third look and now says so.\n"
assert p.count(old) == 1, p.count(old)
p = p.replace(old, "and in the summary under (1) the words that name the coordinator's message for the last replacements, which now say that those were the replacements before the third look.\n")
open("patch_verylast.py", "w", encoding="utf-8").write(p)
print("patch_verylast.py: one stretch reworded")
