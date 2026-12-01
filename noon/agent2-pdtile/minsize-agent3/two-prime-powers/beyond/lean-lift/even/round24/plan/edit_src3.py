"""Plan for twenty-four elements: third list of replacements in plan24.src.md (each old text must stand exactly once).
usage: edit_src3.py"""
R = [
("- **The record met every bound**; at twenty-four the brief's record met none of the bounds that matter, since one of them (the class of twenty) is not what the pattern says.",
 "- **The record met each of its three bounds.** At twenty-four the brief's record meets N22's number for S (7714) and the number that I expect for N′ (30928), but not a bound for the class of twenty: 31776 is the tree's number and not a bound, since 31848 occurs under the same conditions."),
("(on a class of six they are (0,t,t,t,t), (−t,0,0,0,0), (−t,0,0,0,0); on a class of four 0 and 0)",
 "(on a class of six they are (0,t,t,t,t), (−t,0,0,0,0), (−t,0,0,0,0); on a class of four all three are 0)"),
("Programs (all in this folder, run through `cap2g.sh`, each a few seconds to half a minute):",
 "Programs (all in this folder, run through `cap2g.sh`, each a few seconds to half a minute, the walk four minutes; never more than three at a time):"),
("4614 (U20, as section 41 tells it); 8468 and W18's Lemma 10, Theorem 11.",
 "4614 (U20, as section 41 tells it); 8468 (W18, as section 41 tells it); W18's Lemma 10 and Theorem 11."),
("`maketables.py` with `edit_src.py` (this file from `plan24.src.md`).",
 "`maketables.py` (this file from `plan24.src.md`, which `edit_src.py`, `edit_src2.py`, `edit_src3.py` and `finish.py` changed after it was written)."),
("- Slip: one edit of `lib24.py`",
 "- Process: where two or three programs ran side by side, one command started them and ended when they had ended; no sleep, no loop.\n- Slip: one edit of `lib24.py`"),
]
s = open('plan24.src.md').read()
for old, new in R:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open('plan24.src.md', 'w').write(s)
print('%d replacements made' % len(R))
