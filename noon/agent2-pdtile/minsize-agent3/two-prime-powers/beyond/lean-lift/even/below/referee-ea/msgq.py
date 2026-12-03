"""Referee ea, second look: the three quotations that the revised text says are the coordinator's, searched (not read) in the
coordinator's message to the author, line breaks taken out; only counts are printed."""
import re
EV = "/home/agent3/lean/lift-check/even/below/"
with open(EV + "message-e-after-referees.txt", encoding="utf-8") as f:
    m = re.sub(r"\s+", " ", f.read())
with open(EV + "e/result.as-at-second-look.md", encoding="utf-8") as f:
    E = re.sub(r"\s+", " ", f.read())
qs = [
 'In my part the joining stands and I could not break it: E1 is carried by T200 (I°) (a) ("every even m with 26 ≤ m ≤ 200", final) and Theorem L (c) ("for every even m > 200", as returned, unchanged in both revised copies), with no size between and none twice, and every quotation is word for word at its source.',
 'The joining stands in my part. E1 follows from T200 (I°) (a) and clause (c) of Theorem L with no even size from 26 on uncovered, and every inequality the text names holds in integers by my own program.',
 'Each was read as returned by three referees, a part each, and as revised by the same three at second looks; none found a gap; no clause (a), (b), (c) of either theorem changed (I held them against the copies as returned: word for word the same); what each author changed after its second looks has been read by nobody.',
 'd6ed8f8ce25e4d1059aa7b9c8d6ce03208e3cf198f349b24233c8c21aa8a7217', 'bff473162f5efbe3757279c000541ea1b9a6846f6248bef4acf69709f3eec8af',
]
for q in qs:
    print("RESULT places in the revised text:", E.count(q), "; in the coordinator's message to the author:", m.count(q), "::", q[:60])
