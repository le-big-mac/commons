"""One-off: the referee's replacements 1 to 6 of its second look, word for word, in result.md (this folder only), and the
sub-list "After the referee's second look" at the end of section 9.  usage: after_second_look.py HH:MM  (the time by `date`)"""
import sys, os
now = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
assert here == "/home/agent3/lean/lift-check/even/kpairs/p1"
p = os.path.join(here, "result.md")
s = open(p).read()
mark = "\n## 9. Changes after the referee's report"
assert s.count(mark) == 1
body, sec9 = s.split(mark)
sec9 = mark + sec9
log = []
def in_body(num, place, whose, old, new, note=None):
    global body
    assert body.count(old) == 1, (num, place, body.count(old), old[:60])
    body = body.replace(old, new)
    log.append((num, place, whose, old, new, note))
def in_sec9(num, place, whose, old, new):
    global sec9
    assert sec9.count(old) == 1, (num, place, sec9.count(old), old[:60])
    sec9 = sec9.replace(old, new)
    log.append((num, place, whose, old, new, None))

NEW1 = "The referee has read the changes at a second look: all nine are in and right, nothing else is changed (by its own difference of the two files, and by undoing the 28 listed replacements), and it asked for seven replacements in sentences about the results and about its report, two of them corrections of its own first report."
in_body(1, "the head paragraph \"Status after the referee's report\"", "mine (true when written, stale now)", "**The referee has not yet read the changes.**", NEW1)
in_sec9(1, "§9, first paragraph", "mine (true when written, stale now)", "The referee has not read the changes.", NEW1)
in_body(2, "the head paragraph \"Status after the referee's report\"", "mine (it omitted the split of the work among the referee's copies)",
        "by its report it worked with two copies of itself, and the report says which did what",
        "by its report it worked with two copies of itself: \"Main copy: Lemma X, Theorem 1, Lemma Y, Theorem 2, read line by line with programs of my own. Copy A: Corollary 3 (ii) and Corollary 4. Copy B: Corollaries 2, 3 (i), 5 and the credits. Of the copies' findings I checked four at their sources myself … The rest of their parts I carry on their reports.\"")
in_body(3, "§3, the item \"By the referee's report\", \"Theorems 1 and 2 by exact counts\", after \"(804,055 computed)\"", "mine (a caution of the referee's was dropped); the sentence added is the referee's, with the full stop that its report has before it",
        "(804,055 computed)\":", "(804,055 computed). Most of the small ones are trivial for K_same; they test K_other and Ψ.\":")
in_body(3, "§3, the same item, the near-equality rows", "mine (a caution of the referee's was dropped: the skipped counts)",
        "81 on Z_25, 240 on Z_125, 24 on Z_49, 3 on Z_121.", "81 on Z_25, 240 on Z_125 (489 skipped as too large), 24 on Z_49 (12 skipped), 3 on Z_121 (6 skipped).")
in_body(4, "§3, the item \"By the referee's report\", \"The tables and sums\"", "mine (wider than what the referee said)",
        "every number of mine recomputed and found to agree \"apart from the remark on 23/3840\" (change 9) and the one number of change 1",
        "the numbers of my tables and sums that its section 3 lists as recomputed agree, \"apart from the remark on 23/3840\" (change 9), the one number of change 1 and the three numbers of change 8 that were printed rounded")
in_body(5, "§5, the item \"About Lemma Y\"", "mine, telling the standing as the referee's first report told it; the replacement corrects that standing, which is out of date since the referee read the source's proof itself at its second look",
        "That reading has this standing: the referee's main copy did not check it (\"Copy B's reading that Lemma Y is known: I did not check it; Lemma L3 (b) behind it was not read by either of us\"), and I did not read the lemmas it rests on nor its definition of a live level.",
        "That reading has this standing. Lemma Y follows from the proof of Theorem P (a), not from its statement: the statement bounds the union of the levels, the proof bounds each live level and adds. At its second look the referee's main copy read that proof and checked the step for the other levels: if no class modulo q^(i−1) has all its q subclasses occupied, flatness at level i forces every subclass sum to be 0, which an odd size excludes. The bound 2^(−l(q−1)) for the l-th live level is taken there from Lemma L3 (b), which neither the referee nor I have read; I did not read the lemmas it rests on nor its definition of a live level.")
in_body(5, "§1, statement 6 (Lemma Y), its bracket", "mine; the replacement repairs an omission of the referee's first report (by its second look, its copy B had named the bracket and the first report did not pass it on)",
        "(By its proof, Theorem P (a) of `quarter/one` has this number for the levels it calls live; see §5.)",
        "(By its proof, Theorem P (a) of `quarter/one` has this number for the levels it calls live, and for an odd size the other levels have share 0; see §5 for the standing of this.)")
in_body(6, "§3, the item \"By the referee's report\", \"Theorems 1 and 2 by exact counts\", a quoted sentence", "the referee's own, quoted from its first report (loose: 33041/32768 is not 0.999756·κ_5); corrected by it at its second look",
        "Largest K_same met: 33041/32768 (the chain of depth 3 for 5, 0.999756·κ_5).", "Largest K_same met: 33041/32768 (the chain of depth 3 for 5; K_same − 1 = 273/32768 = 0.999756·κ_5).")
# the mark that this quoted sentence is no longer the first report's wording
old = "Largest K_same met: 33041/32768 (the chain of depth 3 for 5; K_same − 1 = 273/32768 = 0.999756·κ_5).\" \"The equality cases"
new = "Largest K_same met: 33041/32768 (the chain of depth 3 for 5; K_same − 1 = 273/32768 = 0.999756·κ_5).\" (this sentence as the referee corrected it at its second look; its first report had \"(the chain of depth 3 for 5, 0.999756·κ_5)\") \"The equality cases"
assert body.count(old) == 1
body = body.replace(old, new)
log.append((6, "§3, after that quoted sentence (a mark added, not a replacement of the referee's)", "mine", "", "(this sentence as the referee corrected it at its second look; its first report had \"(the chain of depth 3 for 5, 0.999756·κ_5)\")", None))

sub = ["", "### After the referee's second look (29 November 2026, %s UTC by `date`)" % now, "",
       "The second look is `../report-referee-p1-2.md` (the same referee; by that report it \"ran from 02:46 to 02:52 UTC by `date`\" on the state of this file with sha256 beginning `0e6f1f691900a6ac`, kept as `result.as-at-second-look.md`). Its verdict, in its words: \"pass with sentences to replace. All nine required changes are in and right, in my words where I gave words. No statement, constant or proof step is changed beyond them. The replacements below are in sentences about the results and about my report; two of them correct my own first report.\" Its replacements 1 to 6 are made word for word in the places it names, by `after_second_look.py` (run through `~/bin/cap2g.sh`) at %s UTC; nothing else is changed. The referee has not read them as made." % now,
       ""]
for num, place, whose, old, new, note in log:
    if old:
        sub.append("- **(%d)** *Place:* %s. *Whose sentence:* %s. *Old:* \"%s\" *New:* \"%s\"" % (num, place, whose, old, new))
    else:
        sub.append("- **(%d)** *Place:* %s. *Whose:* %s. *Added:* \"%s\"" % (num, place, whose, new))
sub.append("- **(7)** The referee's seventh replacement does not touch this text: it corrects two sentences of its own first report about files that a failed first start of its had left in the folder above its own (eight files holding only an error message; no computation ran there), which this text does not carry.")
sub.append("")
sub.append("(%d entries for the replacements 1 to 6: %s; the last of them is the mark asked for with replacement 6.)" % (len(log), ", ".join("%d for %d" % (sum(1 for l in log if l[0] == n), n) for n in range(1, 7))))
out = body + sec9.rstrip("\n") + "\n" + "\n".join(sub) + "\n"
open(p, "w").write(out)
print("written", p, len(out), "characters;", len(log), "entries")
