"""Reading aid: sentence-level differences between the text as returned and the text at the second look,
for the paragraphs (lines) that changed but are not wholly new. Prints only removed / added sentences."""
import sys, re, difflib
old = open("/home/agent3/lean/lift-check/even/below/r/result.as-returned.md", encoding="utf-8").read().split("\n")
new = open("/home/agent3/lean/lift-check/even/below/r/result.as-at-second-look.md", encoding="utf-8").read().split("\n")
def sents(s):
    return [x for x in re.split(r"(?<=[.;:)])\s+", s) if x]
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
skip_new_whole = len(sys.argv) > 1 and sys.argv[1] == "changed-only"
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    if tag == "insert":
        for j in range(j1, j2):
            if new[j].strip():
                print("NEW LINE %d (whole, %d words): %s…" % (j + 1, len(new[j].split()), new[j][:140]))
        continue
    if tag == "delete":
        for i in range(i1, i2):
            if old[i].strip():
                print("REMOVED LINE (old %d): %s…" % (i + 1, old[i][:200]))
        continue
    # replace: pair the lines by best match
    olds = [l for l in old[i1:i2] if l.strip()]
    news = [(j + 1, new[j]) for j in range(j1, j2) if new[j].strip()]
    for jn, nl in news:
        best = max(olds, key=lambda o: difflib.SequenceMatcher(None, o[:400], nl[:400], autojunk=False).ratio()) if olds else ""
        r = difflib.SequenceMatcher(None, best[:400], nl[:400], autojunk=False).ratio() if best else 0
        if r < 0.5:
            print("NEW LINE %d (whole, %d words): %s…" % (jn, len(nl.split()), nl[:140]))
            continue
        so, sn = sents(best), sents(nl)
        s2 = difflib.SequenceMatcher(None, so, sn, autojunk=False)
        print("CHANGED LINE %d:" % jn)
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t == "equal": continue
            if a2 > a1: print("   - " + " ".join(so[a1:a2]))
            if b2 > b1: print("   + " + " ".join(sn[b1:b2]))
        print()
