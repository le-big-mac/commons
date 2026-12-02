# lk9.py -- contexts for the last look-ups: the note's three sections only, N22, R20h.
import re
EVEN = "/home/agent3/lean/lift-check/even/"
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
for num, phrases in (("35", ["refereed no mathematics"]),
                     ("36", ["refereed no mathematics", "is left out only by a remark of the table text", "It refereed my one line"]),
                     ("41", ["It did not read the proofs, recounted nothing", "held the section sentence by sentence against the ten final texts"])):
    m = re.search(r"^## " + num + r"\..*$", note, flags=re.M)
    n = re.search(r"^## ", note[m.end():], flags=re.M)
    sec = re.sub(r"\s+", " ", note[m.start(): m.end() + (n.start() if n else len(note))])
    for ph in ("*The words.*", "*The numbers.*", "refereed no mathematics", "did not referee", "and given the count",
               "a short one on what had changed", "counted again with programs of its own", "On the one line it found:",
               "briefed to assume that my numbers and my one line are wrong", "It refereed my one line"):
        print(f"section {num}: count of [{ph}]: {sec.count(ph)}")
    for ph in phrases:
        hits = [x.start() for x in re.finditer(re.escape(ph), sec)]
        print(f"section {num}: [{ph}]: {len(hits)} hit(s)")
        for h in hits:
            print("   ..." + sec[max(0, h - 330): h + len(ph) + 120] + "...")
del note
n22 = open(EVEN + "round23/n22/result.final.md", encoding="utf-8").read()
h = n22.index("Readings so far")
heads = [(x.start(), x.group(0)) for x in re.finditer(r"^#+ .*$", n22, flags=re.M)]
print("N22: the heading before 'Readings so far':", [t for p, t in heads if p < h][-1][:90], "| the next:", [t for p, t in heads if p > h][0][:90])
r20h = re.sub(r"\s+", " ", open(EVEN + "round24d/r20h/result.final.md", encoding="utf-8").read())
for pat in (r"\(H1\)", r"\|W\| ≤ 4"):
    hs = [x.start() for x in re.finditer(pat, r20h)]
    print(f"R20h: [{pat}]: {len(hs)} hit(s)")
    for p in hs[:3]:
        print("   ..." + r20h[max(0, p - 160): p + 260] + "...")
