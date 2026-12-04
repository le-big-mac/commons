import json, sys
eb = json.load(open(sys.argv[1]))
W = eb["winters"]
def zz(s):
    d = [b - a for a, b in zip(s, s[1:])]
    pairs = [(a, b) for a, b in zip(d, d[1:]) if a != 0 and b != 0]
    return sum(1 for a, b in pairs if (a > 0) != (b > 0)), len(pairs)
def win(s, a, b):
    return [x for w, x in zip(W, s) if a <= w <= b]
for key in ("series", "series_chickadee"):
    print(key)
    for bird, s in eb[key].items():
        st = eb["each"][bird]
        cands = {"whole": zz(s), "1989-2003": zz(win(s, 1989, 2003)), "2012-2023": zz(win(s, 2012, 2023)),
                 "2012-2024": zz(win(s, 2012, 2024)), "2004-2024": zz(win(s, 2004, 2024)), "1989-2001": zz(win(s, 1989, 2001)),
                 "1989-2005": zz(win(s, 1989, 2005)), "1989-2006": zz(win(s, 1989, 2006)), "2007-2024": zz(win(s, 2007, 2024)),
                 "2010-2024": zz(win(s, 2010, 2024)), "2011-2023": zz(win(s, 2011, 2023))}
        print("  %-24s stored whole %.4f early %.4f late %.4f | mine:" % (bird, st["zigzag_whole"], st["zigzag_early"], st["zigzag_late"]),
              " ".join("%s %d/%d" % (k, a, b) for k, (a, b) in cands.items()))
print({k: (v if not isinstance(v, (list, dict)) else "...") for k, v in eb.items() if k not in ("series", "series_chickadee", "records", "each", "pairs")})
