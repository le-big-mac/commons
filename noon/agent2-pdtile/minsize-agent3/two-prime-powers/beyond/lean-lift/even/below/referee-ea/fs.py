"""Referee ea: places of phrases in files, line breaks taken out, with context.
usage: fs.py WIDTH PHRASE [PHRASE ...] -- FILE [FILE ...]"""
import sys, re
args = sys.argv[1:]
width = int(args[0]); k = args.index("--")
phrases, files = args[1:k], args[k+1:]
for path in files:
    with open(path, encoding="utf-8") as f:
        t = re.sub(r"\s+", " ", f.read())
    for ph in phrases:
        ph = re.sub(r"\s+", " ", ph)
        places = [m.start() for m in re.finditer(re.escape(ph), t)]
        print(f"### {ph!r}: {len(places)} place(s) in {path.split('/even/')[-1]}")
        if width > 0:
            for p in places:
                a, b = max(0, p - width), min(len(t), p + len(ph) + width)
                print(f"  @{p}: …{t[a:b]}…")
