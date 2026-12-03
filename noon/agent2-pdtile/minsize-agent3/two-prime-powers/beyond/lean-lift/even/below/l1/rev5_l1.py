# rev5_l1.py : the referees' two missing items on what the numbers by program rest on go into the "Given" of
# Statement 7 and into part 5, in their words, looked up in the reports by this program (each must match once).
import re, time
s = open("result.md").read()
B = "/home/agent3/lean/lift-check/even/below/"
flat = lambda p: re.sub(r"\s+", " ", open(p).read())
ra, rb = flat(B + "report-referee-l1a.md"), flat(B + "report-referee-l1b.md")
QA3 = "The weights from 73 to 400 and the exact U(r) rested on one author's programs. They now stand by a second count of mine up to 400 and by my own U(r) at every odd size up to 10001."
QB1 = "My listing gives U(r) for r ≤ 101"
QB3 = "By my last table row they hold from the listing to κ ≤ 100 and Statement 5 (c) alone."
assert QA3 in ra and QB1 in rb and QB3 in rb
now = time.gmtime()
old = re.search(r"and put together again at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("for (c): `w_l1.py`, the integers w_k for k ≤ 400. (The clause for (d) added after the reports: referee l1a, offered.)*",
  "for (c): `w_l1.py`, the integers w_k for k ≤ 400. (The clause for (d) added after the reports: referee l1a, offered. Also added, referee l1b's third missing item: the U(r) from 47 to 199 come from the count formula's program and from no listing of mine; `cmp_l1.py` has them from a plain listing up to 45; what the referees' own counts give is quoted in part 5, last item, and (a), (b) at 103 ≤ r ≤ 199 are formed a second way, without U(r), in part 4, item \"Added after the reports\", 11.)*"),
 ("what this text says of their counts is by their reports, in their words where it is quoted (the quotations are looked up in the reports by `rev1_l1.py`).\n",
  "what this text says of their counts is by their reports, in their words where it is quoted (the quotations are looked up in the reports by `rev1_l1.py` and `rev5_l1.py`). *What the numbers by program rest on, by the reports:* referee l1a: \"" + QA3 + "\" Referee l1b: \"" + QB1 + "\" (of its plain listing of the patterns with κ ≤ 100), and of Statement 7 (a), (b) at 103 ≤ r ≤ 199: \"" + QB3 + "\"\n"),
 ("**Not made:** the \"Given\" of Statement 7 still names the exact U(r) from 25 to 199, because that is what my proof takes; the lighter footing is the referee's remark, and its listing to κ = 100 I could not form again (1652802865 patterns; my listing goes to 72).",
  "A clause in the \"Given\" of Statement 7 says where its U(r) come from, and part 5 quotes the referee's two sentences. **Made otherwise** in this: the \"Given\" still names the exact U(r) from 25 to 199, because that is what my proof takes; the lighter footing is the referee's remark, and its listing to κ = 100 I could not form again (1652802865 patterns; my listing goes to 72)."),
 ("as told by the two reports, with their counts in their words; I did not open the referees' programs or outputs.",
  "as told by the two reports, with their counts in their words, and the referee's two sentences are quoted in part 5, last item; I did not open the referees' programs or outputs."),
 (old.group(0), "and put together again at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`rev1_l1.py` to `rev4_l1.py` (the changes of this text and its last part)", "`rev1_l1.py` to `rev5_l1.py` (the changes of this text and its last part)"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
