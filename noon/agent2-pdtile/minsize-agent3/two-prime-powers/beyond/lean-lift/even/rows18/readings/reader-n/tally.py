# Reader's tally of the two family tests, by a command over the lines of the outputs.
import re, sys
for base, files in [("placements' base", ["fam18-0.out", "fam18-1.out"]), ("base of the search of T18's author", ["fam18b-0.out", "fam18b-1.out"])]:
    t, n, fails, seen = {}, 0, 0, set()
    for f in files:
        for l in open(f):
            mm = re.match(r"(\d+) U=.*: count (\d+), least overlap (\d+), guess (\d+), overlap with one copy of k odd (\d+)(.*)", l)
            if mm:
                assert mm.group(1) not in seen
                seen.add(mm.group(1))
                n += 1
                fails += ("FAILS" in mm.group(6)) or not (mm.group(3) == mm.group(4) == mm.group(5))
                key = (int(mm.group(2)), int(mm.group(3)))
                t[key] = t.get(key, 0) + 1
    print(f"{base}: {n} multisets; guess fails in {fails}; (count, least overlap): number of multisets: {sorted(t.items())}")
