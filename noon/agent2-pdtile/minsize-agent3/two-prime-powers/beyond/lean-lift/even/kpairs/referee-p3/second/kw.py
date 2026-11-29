import sys
t = open(sys.argv[1], encoding="utf-8").read()
lines = t.split("\n")
for w in sys.argv[2:]:
    print("## [%s]" % w)
    for i, l in enumerate(lines, 1):
        k = l.find(w)
        while k >= 0:
            print("   line %d: ...%s..." % (i, l[max(0, k - 130):k + len(w) + 170]))
            k = l.find(w, k + 1)
