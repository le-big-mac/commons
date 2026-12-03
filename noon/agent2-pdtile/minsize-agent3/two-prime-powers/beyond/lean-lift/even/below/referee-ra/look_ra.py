"""Reading aid: print the surroundings of a stem in a file, with the line breaks taken out.
usage: look_ra.py FILE BEFORE AFTER STEM [STEM ...]"""
import sys, re
path, before, after = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
stems = sys.argv[4:]
text = open(path, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", text)
for stem in stems:
    st = re.sub(r"\s+", " ", stem)
    pos = [m.start() for m in re.finditer(re.escape(st), flat)]
    print("### stem %r: %d places in %s" % (st, len(pos), path.split("/even/")[-1]))
    for p in pos:
        print("  @%d: …%s…" % (p, flat[max(0, p - before):p + len(st) + after]))
        print()
