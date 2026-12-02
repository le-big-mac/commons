# The row (18) (role J18, after the reports: referee j18b's change 7): the box's multiset reduced modulo 35,
# counted by count18.py's counter; T18's Lemma N18 gives 544 for the row, and its statement says where 544 is attained.
import json, re
from count18 import count, first_split, all_signings
q = json.load(open("quotes.json"))
box = json.load(open("counted.json"))[0]; assert "brief's box" in box["name"]
B = sorted(b % 35 for b in box["B"])
tot, s0, out, per = count(B, 35, all_signings(18))
fs, j = first_split(B, 35)
h = q["N18-head"]["block"]
mo = re.search(r"\*\*\|N′\(B\)\| ≤ (\d+)\*\*, and (\d+) is attained \(by the brief's multiset, whose N′ has 512 \+ 32 signings, and by built multisets on Z_35: part 3\)", h); assert mo
n544 = int(mo.group(1)); assert n544 == int(mo.group(2))
print("the box's multiset reduced modulo 35:", B)
print("on Z_35: first split (from the definition): %s; bad signings: %d; of sum 0: %d; outside sum 0: %d; bad at d: %s" % (fs, tot, s0, out, {d: c for d, c in per.items() if c}))
assert fs == (18,) and out == n544 and tot == s0 + n544
print("T18's Lemma N18 (cut): |N′(B)| ≤ %d, “and %d is attained (by the brief's multiset, whose N′ has 512 + 32 signings, and by built multisets on Z_35: part 3)”; T18's row (18) is %d, that is %d + %d = %d; so the largest count of the row (18) is exactly %d of 262144" % (n544, n544, n544, s0, n544, s0 + n544, tot))
print("RESULT row18: the row (18) has the exact largest count", tot)
