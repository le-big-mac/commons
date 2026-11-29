# Referee: the rows 35 <= m <= 109 of oddbest.json recounted with my own rule counter (syscount.bad_count), one by one, in the order given.
import sys, json, time
from syscount import bad_count
rows = json.load(open(sys.argv[1]))
t_end = time.time() + float(sys.argv[2])
for r in rows:
    m = r["m"]
    if 35 <= m <= 109:
        if time.time() > t_end:
            print("m", m, "not reached (clock)", flush=True)
            continue
        t0 = time.time()
        sets = {int(p): frozenset(v) for p, v in r["sets"].items()}
        c = bad_count(sets, m)
        print("m", m, "my rule count", c, "EQUAL to the file" if str(c) == r["bad"] else "DIFFERENT from the file " + r["bad"], "(%.0f s)" % (time.time() - t0), flush=True)
