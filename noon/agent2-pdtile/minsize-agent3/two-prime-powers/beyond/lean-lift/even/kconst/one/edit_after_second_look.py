"""The replacements after the referee's second look (report-referee-one-2.md, Part I): two required, word for word;
the optional clause on Z_2835; and the out-of-date sentence "no referee has read them" brought up to date.
A copy of the text before this step is written first.  Each old string must occur exactly once."""
import hashlib, shutil
p = 'result.md'; keep = 'result.before-second-look-replacements.md'
shutil.copyfile(p, keep)
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
# required 1, word for word
rep("tested on 2,111,047 decorations of its own, with no failure",
    "tested on 2,111,047 decorations of its own, counted once in each of its 35 runs (the runs overlap; at least 1,922,897 are distinct), with no failure")
# required 2, word for word
rep("Lemma P′ for p ≥ 13 and for k ≥ 4 (no positive case)",
    "Lemma P′ for p ≥ 13 (no case at all), for p = 11 beyond three hand-built decorations with one cell, for p = 7 beyond one cell and two cases with two cells, and for k ≥ 4 (4,310 cases, none positive)")
# optional: the record on Z_2835
rep("""print: "nothing searched, no network; I cannot say whether Lemma R is known". The changes of §11 were
made after its report and no referee has read them.""",
    """print: "nothing searched, no network; I cannot say whether Lemma R is known"; the brief's record on Z_2835 was not
recomputed. The changes of §11 were made after its report. The referee read them at a second look
(`../report-referee-one-2.md`, Part I) and, by that report, passed the text as it then stood; it required two
replacements in this paragraph, both caused by sentences of its own first report (the count of its decorations
and the reach of its tests of Lemma P′), and offered the clause on Z_2835; they are made here word for word, and it
has not read them as made. (So the sentence "no referee has read the text since" at the head of §11 describes the
text before that second look.)""")
open(p, 'w').write(s)
print("before:", hashlib.sha256(open(keep, 'rb').read()).hexdigest())
print("after: ", hashlib.sha256(open(p, 'rb').read()).hexdigest())
