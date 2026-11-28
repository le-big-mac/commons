"""quotechk.py -- the two paragraphs about the referee in result.md, cut at every double quote: each piece is printed with
whether it is a substring of the referee's report (bold marks removed).  The pieces that are quotations must say True."""
rep = open('../report-referee-n1.md').read().replace("**", "")
txt = open('result.md').read()
paras = [p for p in txt.split("\n\n") if p.startswith("**Status after the referee") or p.startswith("**What the referee's tests add")]
assert len(paras) == 2
for p in paras:
    for i, seg in enumerate(p.split('"')):
        if len(seg) > 3: print(seg in rep or seg.rstrip(".;") in rep, "|", seg[:70].replace("\n", " "), "..." if len(seg) > 70 else "")
