# Second look: search the revised text (line breaks taken out, without regard to capitals) for phrases of the old state
import re
lines = open("../n1/result.as-at-second-look.md").read().split("\n")
stems = ["lighter footing", "without the transfer", "sb's terms", "sb's term", "sb-type", "37 600", "more than 200", "1.045", "0.001013",
         "as-at-second-look", "computed upper bound", "twelve decimals", "0.000278169464 and 0.000278169464", "(sb: 0.000278169464)",
         "rounded to the nearest", "exactly half", "half of the bound", "each hold a single", "44 and 40", "five cells", "up to five cells",
         "read by nobody", "from its output, not formed again", "copied from sa", "come from sa's program", "0.015890125422", "0.011350653078",
         "k = 2, …, 6", "salib.py", "no signing was counted", "neither"]
for st in stems:
    hits = []
    for i, l in enumerate(lines, 1):
        for mt in re.finditer(re.escape(st.lower()), l.lower()):
            a = max(0, mt.start() - 70)
            hits.append("   [line %d] …%s…" % (i, l[a:mt.end() + 90]))
    print("%r: %d" % (st, len(hits)))
    for h in hits[:7]:
        print(h)
