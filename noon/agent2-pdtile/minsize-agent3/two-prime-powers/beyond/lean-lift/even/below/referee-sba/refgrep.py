# list the places of the revised text that hold a given phrase (line number, 110 characters around each hit)
import sys, re
T = open('../sb/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
for ph in sys.argv[1:]:
    hits = []
    for i, line in enumerate(T, 1):
        for mo in re.finditer(re.escape(ph), line):
            a, b = max(0, mo.start() - 110), min(len(line), mo.end() + 110)
            hits.append((i, line[a:b]))
    print("== %r: %d hits" % (ph, len(hits)))
    for i, s in hits:
        print("   line %d: …%s…" % (i, s))
