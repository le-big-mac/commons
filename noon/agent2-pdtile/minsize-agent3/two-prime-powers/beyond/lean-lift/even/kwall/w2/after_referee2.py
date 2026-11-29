"""After the referee's report, second script: three corrections of wording in what after_referee.py added
(the summary sentence of section 9, the list of files, the time stamp of the head). Each old string exactly once."""
import datetime
s = open("result.md").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
now = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M")
rep("**No statement, constant or proof step is changed**, except: the hypothesis of Proposition 1 (change 1; as returned its (iii) was false for odd n_1), the three numbers of statement 8 that are now rounded up (change 7), and the sentence on d = 105 with what follows from it for (h3) and for my guess (change 5).",
    "**No statement, constant or proof step is changed**, except: the hypothesis of Proposition 1 with the clause \"since n_1 and n_2 are even\" in its proof (change 1; as returned its (iii) was false for odd n_1), the \"Given\" lists of Theorems 2 and 3 (change 4), the three numbers of statement 8 that are now rounded up (change 7), the sentence on d = 105 with what follows from it for (h3) and for my guess (change 5), and the last line of the proof of Theorem 2 (C), which now has the referee's wording of the same step.")
assert s.count("`after_referee.py` (it made the changes of §9 and wrote that section), `closed-after-referee.txt`,") == 2   # in §8 and in §9's copy of it: both replaced, so that §9 still shows the text as it stands
s = s.replace("`after_referee.py` (it made the changes of §9 and wrote that section), `closed-after-referee.txt`,",
    "`after_referee.py` (it made the changes of §9 and wrote that section), `check_quotes.py` (it looks up in the report, in e1's final text and in the first text every passage that this file gives as their words; all found), `after_referee2.py` (three corrections of wording in what the first had added), `closed-after-referee.txt`,")
rep("(added 28 November 2026, 23:34 UTC).**", "(added 28 November 2026, 23:34 UTC; wording corrected until " + now + " UTC).**")
open("result.md", "w").write(s)
print("done", now)
