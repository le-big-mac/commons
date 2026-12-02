# Referee u22b: sums the statistics of my runs (files given as arguments); "largest"/"most" lines by maximum
import sys, re
tot = {}; runs = []; fails = 0
for f in sys.argv[1:]:
    txt = open(f).read()
    m = re.search(r"^MODE .*$", txt, re.M)
    if not m:
        print("NO MODE LINE (run not finished or failed):", f); fails += 1; continue
    runs.append((f, m.group(0)))
    for l in txt[m.end():].splitlines():
        if not l.startswith("  "): continue
        k, v = l.strip().rsplit(": ", 1)
        try: v = int(v)
        except ValueError: continue
        if k.startswith("largest") or k.startswith("Fact T''"):
            tot[k] = max(tot.get(k, 0), v)
        else:
            tot[k] = tot.get(k, 0) + v
for f, m in runs:
    print(f, "|", m)
print("runs:", len(runs), "; files without a MODE line:", fails)
for k in sorted(tot):
    print("  %s: %d" % (k, tot[k]))
