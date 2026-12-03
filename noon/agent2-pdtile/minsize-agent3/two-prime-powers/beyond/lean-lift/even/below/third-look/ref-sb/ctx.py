"""Print the context of given strings in given files (line breaks taken out).
usage: ctx.py WIDTH FILE [FILE ...] -- STRING [STRING ...]"""
import sys

args = sys.argv[1:]
width = int(args[0])
sep = args.index("--")
files = args[1:sep]
pats = args[sep + 1:]
for f in files:
    text = open(f, encoding="utf-8").read()
    flat = " ".join(text.split())
    for p in pats:
        q = " ".join(p.split())
        n = flat.count(q)
        print(f"=== {f}: {q!r}: {n} time(s)")
        i = 0
        while True:
            j = flat.find(q, i)
            if j < 0:
                break
            print("   ...", flat[max(0, j - width):j + len(q) + width], "...")
            print()
            i = j + 1
