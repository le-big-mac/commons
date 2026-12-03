# fix5_l1.py : last changes of result.md: a remark on r0, (vi) in part 0, the counts of the look-up in part 9, the time.
import re, time
s = open("result.md").read()
head = open("numchk_l1.out").read().split("\n")[0]
m = re.match(r"numbers looked up: (\d+); not found: (\d+)", head)
missing = [l.split()[0] for l in open("numchk_l1.out").read().split("\n")[1:] if l.strip()]
expected = ["1.467", "54449", "0.2286", "0.8235", "0.8322", "0.8540", "0.8793", "0.9379", "1.0382", "1.8569", "2.3284",
            "0.190188500", "0.190318203", "0.19010911599666602645", "0.190109115996666026443364"]
assert missing == expected, missing
old_time = re.search(r"this text was put together at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
now = time.gmtime()
reps = [
 ("C(r0) does not rise with r0 and tends to A_100 + 4·10^(−6) < 0.793420; and\n",
  "C(r0) does not rise with r0 and tends to A_100 + 4·10^(−6) < 0.793420 (the proof uses of r0 only that 201 ≤ r0 ≤ r; it need not be whole); and\n"),
 ("  - *Statement 6 is given the integers w_k, k ≤ 100, and two sums over them, by program; see below.*",
  "  - (vi) for odd r ≥ 801 the share itself: u_400(r) ≤ U(r)/M(r) ≤ u_400(r) + 5.7·10^(−40)·√(r+2), u_400(r) the sum of the terms with κ⁺ ≤ 400.\n  - *Statement 6 is given the integers w_k, k ≤ 100 (in (vi): k ≤ 400), and two sums over them, by program; see below.*"),
 ("`numchk_l1.py` looked up 215 numbers of parts 0 to 8", "`numchk_l1.py` looked up %s numbers of parts 0 to 8" % m.group(1)),
 ("and in the planner's `ulimit.out`; 16 were not found (`numchk_l1.out`):", "and in the planner's `ulimit.out`; %s were not found (`numchk_l1.out`):" % m.group(2)),
 ("0.2286: the 0.228571 of `list_l1.out` rounded; 0.793420: a round number above the 0.793419326 of `w_l1.out`.\n",
  "0.2286: the 0.228571 of `list_l1.out` rounded.\n"),
 ("A number that is found is not thereby right: the look-up finds strings, and short ones (0.85, 0.822) stand in many places.",
  "A number that is found is not thereby right: the look-up finds strings, and short ones (0.85, 0.822) stand in many places; 0.793420, a round number above the 0.793419326 of `w_l1.out`, is found only as the beginning of a number of `far_l1.out`."),
 (old_time.group(0), "this text was put together at %s UTC on %s (a first time at %s; then Statement 6 (vi), the test of the far sizes and corrections of wording were added)." % (
     time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now), old_time.group(1))),
 ("`fix1_l1.py` to `fix4_l1.py`, `fill_l1.py`", "`fix1_l1.py` to `fix5_l1.py`, `fill_l1.py`"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
