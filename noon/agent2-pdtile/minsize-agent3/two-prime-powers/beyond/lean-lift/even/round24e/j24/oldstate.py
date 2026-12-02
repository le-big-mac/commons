# oldstate.py -- the phrases of the old state that the second reports name (and those of my own changes):
# every hit that remains in result.md, with its place, so that each can be read.  Reads only.
import re
txt = open("result.md", encoding="utf-8").read().split("\n")
phrases = ["like this one", "weakest", "One form", "all that it takes", "quoted in (11) to (14)", "not from statements",
           "Every number is some text's", "found it to stand", "its three parts so", "made in one line", "written out in no",
           "nor refereed as one", "would stand without", "move its rows", "no refereed text", "none does", "(iii) does",
           "second form", "stand in no", "its second sentence", "by R1266, its first", "number only |", "read by nobody else",
           "What I add and change now", "the two reports name", "taken by R1266, R1086 and R888"]
for ph in phrases:
    hits = [(i + 1, ln) for i, ln in enumerate(txt) if ph in ln]
    print(f"[{ph}]: {len(hits)} line(s)")
    for i, ln in hits:
        for m in re.finditer(re.escape(ph), ln):
            print(f"    line {i}: ...{ln[max(0, m.start() - 110):m.end() + 70]}...")
