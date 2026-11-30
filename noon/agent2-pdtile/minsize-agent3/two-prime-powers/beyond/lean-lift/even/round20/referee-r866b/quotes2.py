# Are the words that the revised text gives as mine in my first report, word for word?  And some arithmetic for (v).
rep = open('../report-referee-r866b.md').read()
txt = open('../r866/result.as-at-second-look.md').read()
qs = ["I found no gap in my part: every statement holds as written, given what it takes, and every number I recomputed agrees. No multiset broke a bound, and none has more than 219190 bad signings.",
      "All of this is mine, written in this sitting, unrefereed",
      "at most 468, at (12,2,2,2,2). The next are 306, 288, 268, 266.",
      "I found the list by three vectors and the split by \"large\" unions in no other text",
      "c_ρ ≤ 2 and the count is at most 2P",
      "- *Both large*: 2178 is enough for every s except six. Three need N20 (b): (12,2,2,2,2) at most 1890, (10,4,2,2,2) at most 2106, (8,6,2,2,2) at most 2160. Three need N20 (c): (11,3,2,2,2) at most 2110, (9,5,2,2,2) at most 2144, (7,7,2,2,2) at most 2148.",
      "- *(4,4,4,4,4), not both large*: 2178 only.",
      "- *Last case*: |N′(B)| ≤ 2082 for every B that is not one full group (4,4,4,4,4) and has not both unions large. N20 gives this through (b)'s six numbers (at most 2048) and (c)'s 2076.",
      "- *If (c)'s number were c′*: the proof as written stands exactly for c′ ≤ 2082; case (c) alone would bear c′ ≤ 2110. Beyond that only part 6's sentence is proved.",
      "73532 multisets of fourteen and 9616 of twenty"]
for q in qs:
    print('in the text:', txt.count(q), '| in my report:', rep.count(q), '|', q[:70])
import re
print('"73532" and "9616" in my report:', rep.count('73532'), rep.count('9616'))
print('arithmetic:', 66 + 2178, 468 + 1840, 448 + 2048, 27232 + 4544 + 2496, 184756 + 27232 + 4544 + 2496, 27232 + 4544 + 468 + 1840, 27232 + 4544 + 448 + 1928, 27232 + 4544 + 452 + 1840, 184756 + 34068,
      27232 + 4544 + 468 + 2178, 27232 + 4544 + 448 + 2178, 27232 + 4544 + 2524, 27232 + 4544 + 66 + 2178)
