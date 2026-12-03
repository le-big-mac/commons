# Second look: show passages of a flat text around a stem (line breaks taken out), without regard to capitals
import sys, re
fn, stem, before, after = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 6
t = re.sub(r"\s+", " ", open(fn).read())
low = t.lower()
i = 0
n = 0
hits = [m.start() for m in re.finditer(re.escape(stem.lower()), low)]
print("%d hits of %r in %s" % (len(hits), stem, fn))
last = -10 ** 9
for h in hits:
    if h < last:
        continue
    print("---", h)
    print(t[max(0, h - before):h + after])
    last = h + after
    n += 1
    if n >= mx:
        break
