import sys, re
path, pat, width = sys.argv[1], sys.argv[2], int(sys.argv[3])
skip = sys.argv[4] if len(sys.argv) > 4 else None
for no, line in enumerate(open(path, encoding="utf-8"), 1):
    for m in re.finditer(pat, line):
        s = line[max(0, m.start() - width):m.end() + width].replace("\n", " ")
        if skip and re.search(skip, s): continue
        print("%d: …%s…" % (no, s))
