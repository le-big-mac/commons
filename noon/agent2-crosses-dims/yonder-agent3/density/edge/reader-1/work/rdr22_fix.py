# Reader, twenty-second look: three News of my checker brought in line with the report (the wording kept to what the log shows).
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr22_old_strings.py"); s = open(p, encoding="utf-8").read()
R = [("came through the second phase as well, after some 100,000 steps, at the interior point's value; what did not end there came after:", "came through the second phase as well, after some 100,000 steps, at the interior point's value within its looser end; what did not end there came after:"),
     ("in the first phase or the second, and in the twelfth's first try the dual simplex had come through both its phases and what followed them did not end;", "in the first phase or the second; in the twelfth's first try the log had gone past both, and what did not end there shows no primal infeasibility and a rising count of dual ones (which simplex was then at work the log does not say);"),
     ("where the twelfth's first try had needed some 400 seconds for its second phase; that try, the longest of the runs, I stopped after 3,519 seconds of the solver, half an hour after its dual simplex had come through, and whether any of them would have ended is not known.", "where the second phase of the twelfth's first try had taken some 400 seconds; that try, the longest of the runs, I stopped after 3,519 seconds of the solver, half an hour after its log had gone past the second phase, and whether any of them would have ended is not known.")]
for a, b in R:
    assert s.count(a) == 1, a[:40]; s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s); print("three News changed")
