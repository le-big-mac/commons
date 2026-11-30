# Copy B: print the context of a string in a file (long lines): usage fb_ctx.py FILE STRING [BEFORE AFTER MAX]
import sys
f, pat = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 300
after = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 8
n = 0
for ln, line in enumerate(open(f, encoding="utf-8"), 1):
    i = 0
    while True:
        i = line.find(pat, i)
        if i < 0:
            break
        n += 1
        if n <= mx:
            print("%s:%d: ...%s..." % (f.split("/")[-2] + "/" + f.split("/")[-1], ln, line[max(0, i - before): i + len(pat) + after].strip()))
        i += len(pat)
print("occurrences of %r: %d" % (pat, n))
