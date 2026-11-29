"""One-off, after after_referee.py: two small additions (the heading of the old status paragraph; a housekeeping sentence)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
assert here == "/home/agent3/lean/lift-check/even/kpairs/p1"
p = os.path.join(here, "result.md")
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("**Status.** Written by one instance; begun 01:02 UTC", "**Status (of the text as returned).** Written by one instance; begun 01:02 UTC")
rep("Not refereed, not in Lean, read by no person.", "Not refereed when it was returned (since then by one fresh instance: the paragraph above), not in Lean, read by no person.")
rep("`result.as-returned.md` is the text as returned (not mine to write; byte-identical to this file before the changes).",
    "`result.as-returned.md` is the text as returned (not mine to write; byte-identical to this file before the changes). A correction to the sentence \"Programs ran through `~/bin/cap2g.sh`\" below: the programs that compute did; the one-off edits of this text (`add_blocks.py`, `add_blocks2.py`, `after_referee.py`, `after_referee2.py`, and the inline replacements and sums of counts of the first sitting) ran with the system interpreter, outside the wrapper; they compute nothing beyond string replacement and a few additions.")
rep("Besides the changes listed, three things were added and nothing else touched: the first paragraph of the head, the item \"By the referee's report\" in §3, and one item in §4 and one sentence in §8 on what was read and written after the report.",
    "Besides the changes listed, these were added and nothing else touched: the first paragraph of the head; the words \"(of the text as returned)\" and \"when it was returned (since then by one fresh instance: the paragraph above)\" in the old status paragraph; the item \"By the referee's report\" in §3; one item in §4 and two sentences in §8 on what was read and written after the report, the second of them a correction of §8's own sentence on the wrapper.")
open(p, "w").write(s)
print("ok", len(s))
