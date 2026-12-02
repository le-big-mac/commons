# Role J20: print every place of a stem in a text (line breaks taken out), with its sentence-sized surroundings.
import sys, re
path, stem = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 260
t = " ".join(open(path, encoding="utf-8").read().split())
seen = set()
k = 0
for m in re.finditer(re.escape(stem), t):
    a, b = max(0, m.start() - w), min(len(t), m.end() + w)
    s = t[a:b]
    key = t[max(0, m.start() - 60):m.end() + 60]
    if key in seen:
        continue
    seen.add(key)
    k += 1
    print("[%d @%d] ...%s..." % (k, m.start(), s))
print("places of the stem %r: %d (different surroundings: %d)" % (stem, len(re.findall(re.escape(stem), t)), k))
