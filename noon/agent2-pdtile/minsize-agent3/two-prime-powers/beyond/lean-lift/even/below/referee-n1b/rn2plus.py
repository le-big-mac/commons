# Second look: write the added lines of the diff (with the line numbers of the new text) into a file of my own, for reading
import re
out = []
new = 0
for line in open("../n1/result.changes-after-referees.diff"):
    line = line.rstrip("\n")
    m = re.match(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
    if m:
        new = int(m.group(1)) - 1
        continue
    if line.startswith("+++") or line.startswith("---"):
        continue
    if line.startswith("+"):
        new += 1
        out.append("[%d] %s" % (new, line[1:]))
    elif line.startswith("-"):
        pass
    else:
        new += 1
open("rn2-added-lines.txt", "w").write("\n\n".join(out) + "\n")
print(len(out), "added lines;", sum(len(x.split()) for x in out), "words")
print([int(x[1:x.index("]")]) for x in out])
