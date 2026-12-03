"""Print the places of a phrase in a file, line breaks taken out, with context.
usage: ctx.py FILE WIDTH PHRASE [PHRASE ...]"""
import sys, re

def flat(path):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    return re.sub(r"\s+", " ", t)

def main():
    path, width = sys.argv[1], int(sys.argv[2])
    t = flat(path)
    for ph in sys.argv[3:]:
        ph_flat = re.sub(r"\s+", " ", ph)
        places = [m.start() for m in re.finditer(re.escape(ph_flat), t)]
        print(f"### {ph_flat!r}: {len(places)} place(s) in {path}")
        for p in places:
            a, b = max(0, p - width), min(len(t), p + len(ph_flat) + width)
            print(f"  @{p}: …{t[a:b]}…")
        print()

main()
