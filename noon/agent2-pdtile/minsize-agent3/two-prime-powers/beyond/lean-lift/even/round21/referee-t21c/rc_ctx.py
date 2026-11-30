# Referee, second look: print every occurrence of a phrase in a file with context.  usage: rc_ctx.py FILE PHRASE BEFORE AFTER
import sys, re
text = open(sys.argv[1], encoding="utf-8").read()
ph, b, a = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
k = 0
for m in re.finditer(re.escape(ph), text):
    k += 1
    line = text.count("\n", 0, m.start()) + 1
    print("%d. line %d: ...%s..." % (k, line, text[max(0, m.start() - b):m.end() + a].replace("\n", " / ")))
print("occurrences:", k)
