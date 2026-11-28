"""Every passage between curly quotation marks in the parts of result.md added after the referee's report must be found
in one of the two referees' reports (bold marks and table bars' spacing as in the reports; ** removed on both sides)."""
import re
new = open('result.md').read(); old = open('result.as-returned.md').read()
reps = [open('../report-referee-s.md').read(), open('../report-referee-t.md').read()]
norm = lambda s: s.replace('**', '').replace('\\"', '"')
reps = [norm(r) for r in reps]
body = new.split("\n## 9. Changes after the referee's report")[0]
qs = re.findall(r"“([^”]+)”", body); bad = 0
for q in qs:
    if q == "Changes after the referee's report": continue
    hit = [i for i, r in enumerate(reps) if norm(q) in r]
    if not hit: bad += 1; print("NOT FOUND:", q[:120])
print("quoted passages:", len(qs), "; not found in a report:", bad)
