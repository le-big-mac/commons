# fin5_l1.py : the mark "read by nobody" on three lines added after the second looks; the time again (each once).
import re, time
s = open("result.md").read()
now = time.gmtime()
old = re.search(r"put together at (\d\d:\d\d) UTC on (\d{4}-\d\d-\d\d)\.", s)
reps = [
 ("take a count beyond the listing too.) I have read the reports, not those programs.",
  "take a count beyond the listing too. This bracket added after the second looks, referee l1b, offered; read by nobody.) I have read the reports, not those programs."),
 ("taken as classical; said since the second looks, where both referees name it).", "taken as classical; said since the second looks, where both referees name it; read by nobody)."),
 ("which the proof of the series uses (said since the second looks).", "which the proof of the series uses (said since the second looks; read by nobody)."),
 (old.group(0), "put together at %s UTC on %s." % (time.strftime("%H:%M", now), time.strftime("%Y-%m-%d", now))),
 ("`fin1_l1.py` to `fin4_l1.py` (the changes of this text)", "`fin1_l1.py` to `fin5_l1.py` (the changes of this text)"),
]
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps), time.strftime("%H:%M", now))
