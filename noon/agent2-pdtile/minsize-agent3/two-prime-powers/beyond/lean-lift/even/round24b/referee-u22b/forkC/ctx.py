# Copy C: occurrences of given words in the revised text with their line number and some context
import sys
T = open("/home/agent3/lean/lift-check/even/round24b/u22/result.as-at-second-look.md").read().split("\n")
W = int(sys.argv[1])
for pat in sys.argv[2:]:
    hits = 0
    for i, l in enumerate(T, 1):
        j = l.find(pat)
        while j >= 0:
            hits += 1
            print("[%s] line %d: ...%s..." % (pat, i, l[max(0, j - W): j + len(pat) + W]))
            j = l.find(pat, j + 1)
    print("[%s] occurrences: %d" % (pat, hits))
