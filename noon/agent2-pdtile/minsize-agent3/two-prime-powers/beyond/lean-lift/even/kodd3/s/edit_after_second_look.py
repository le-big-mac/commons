"""Makes the nine replacements of the referee's second look (../report-referee-s-2.md, its section 5), word for word, and
the coordinator's one added sentence, in result.md, from result.as-at-second-look.md (read only); appends the sub-list
"After the referee's second look" to the last section, written from the same strings.  Each old string must be found
exactly once in the place that the report names (the body before §9, or the first paragraph of §9); otherwise nothing is
written."""
import sys, datetime
src = open('result.as-at-second-look.md').read()
MARK = "\n## 9. Changes after the referee's report\n"
assert src.count(MARK) == 1
body, sec9 = src.split(MARK)
END9 = "\n**Required changes that I did not make:**"
assert sec9.count(END9) == 1
first9, rest9 = sec9.split(END9)
log = []; problems = []
def rep_body(num, place, old, new):
    global body
    n = body.count(old)
    if n != 1: problems.append((num, place, "found %d times in the body" % n)); return
    body = body.replace(old, new); log.append((num, place, old, new, src.count(old) - 1))
def rep_first9(num, place, old, new):
    global first9
    n = first9.count(old)
    if n != 1: problems.append((num, place, "found %d times in the first paragraph of §9" % n)); return
    first9 = first9.replace(old, new); log.append((num, place, old, new, rest9.count(old)))

rep_body("1", "§5, new point",
    "by the same reports the part e_0 > 1 outside the single primes ((b3), (b4)) is in this text only.",
    "by the same reports the part e_0 > 1 outside the single primes ((b3), (b4)) is not in T's text; in U's text it is there for one single prime at level 0 (its U1 (b)); for several primes in one statement, and with levels, it is in this text only.")
rep_body("2", "§5, new point, last sentence",
    "The rest of that list (the weighted Lemma P, (3.1), Proposition 5 with several neighbours and the recursion U, the case lists, the form of Theorem 7) the referees did not set against the other texts item by item, and I have not either.",
    "Of the rest of that list, the report on this text sets two items against U's text: Lemma P (U1 (b) is it at level 0 without weights, so the weights are here only) and Theorem 7 (U8 (e) is a different reduction, quoted above). The others ((3.1), Proposition 5 with several neighbours and the recursion U, the case lists) the referees did not set against the other texts item by item, and I have not either.")
rep_body("3", "§1, Theorem 3, \"Given\" line",
    "also its Lemma X, the first text's Lemma C and Corollary Y (through Road A's (P0), (P2)), Road A's Theorem A and Lemma 3 and its bound for Ω_p.",
    "also its Lemma X and Corollary Y and the first text's Lemma C (through Road A's (P0), (P2)), Road A's Theorem A and Lemma 3 and its bound for Ω_p, and for (3.3) Road A's Lemma 1 (through Theorem 1 (a)).")
rep_body("4", "§1, Theorem 6, \"Given\" line",
    "its Lemma T and Lemma X, the first text's Lemma C and Corollary Y (through Road A's (P0), (P2)),",
    "its Lemma T, Lemma X and Corollary Y, the first text's Lemma C (through Road A's (P0), (P2)),")
rep_body("5", "§1, Lemma 4, \"Given\" line",
    "Given the base text's Lemma T; and, for the second half of (a) only, Road B's Corollary Y⁺ (2).",
    "Given the base text's Lemma T; for (a′), Road A's Lemma 1 (through Theorem 1 (a)); and, for the second half of (a) only, Road B's Corollary Y⁺ (2).")
rep_body("6", "Head, Status",
    "rests on a complete case list made by a program (`num2.py`, `num3.py`);",
    "rests on a complete case list made by a program (`num2b.py`, `num3b.py`; first form: `num2.py`, `num3.py`);")
rep_body("7, first place", "§2.4",
    "`num2.py` lists every configuration and every S′, in exact fractions:",
    "`num2b.py` lists every configuration and every S′, in exact fractions:")
rep_body("7, second place", "§2.4",
    "the list has two groups (`num3.py`).",
    "the list has two groups (`num3b.py`).")
rep_body("8", "§3, \"The numbers\"",
    "`num2.py` (`num2_4_5.out`, `num2_6.out`) and `num3.py` (`num3.out`): the case lists of 2.4.",
    "`num2.py` (`num2_4_5.out`, `num2_6.out`) and `num3.py` (`num3.out`): the first form of the case lists of 2.4; the lists as 2.4 now states them are `num2b.py`, `num3b.py` (above).")
NEW9 = "The referee has read the changes in a second look (28 November 2026): all eight made, nothing else changed, the proof of Lemma 4 (a′) right; its verdict: pass with sentences to replace, which are made."
rep_body("9, first place", "Head (\"Refereed.\")", "**The referee has not yet read the changes.**", NEW9)
rep_first9("9, second place", "§9, first paragraph", "**The referee has not yet read these changes.**", NEW9)
# the coordinator's one added sentence, in the "Not proved." paragraph after Theorem 7
ANCH = "or about the parity of even patterns outside the single primes (role T's part; not needed above)."
ADD = " [Added after the second look: another instance has since claimed a proof of Conjecture N for every finite set of odd primes (`../../kodd4/n1/result.md`), which I have not read; by the referee's second look that statement, as stated, contains the hypothesis that the proof of Theorem 7 uses.]"
n = body.count(ANCH)
if n != 1: problems.append(("C", "\"Not proved.\" paragraph", "anchor found %d times" % n))
elif not body.split(ANCH)[0].rsplit("\n", 1)[1].startswith("**Not proved.**"): problems.append(("C", "\"Not proved.\" paragraph", "anchor is not in that paragraph"))
else: body = body.replace(ANCH, ANCH + ADD)
if problems:
    print("NOTHING WRITTEN.  Problems:"); [print("  ", p) for p in problems]; sys.exit(1)
now = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M UTC on %-d %B %Y")
sub = ["\n\n**After the referee's second look** (made at " + now + "; the referee's second report is `../report-referee-s-2.md`: \"pass with sentences to replace\"). The nine replacements of its section 5 are made word for word, each old string having been found exactly once in the place that the report names, and one sentence of the coordinator's is added; nothing else is changed. The copies of the earlier wording inside the \"New\" blocks of the entries above are left as they were: they are the record of the first round (so those blocks no longer agree in these places with the text as it stands; the number of such copies is given with each replacement). The text as it stood at the second look is kept, untouched, as `result.as-at-second-look.md`. This sub-list is written by `edit_after_second_look.py` from the strings with which it made the replacements. The referee has not read the replacements as made.\n"]
for num, place, old, new, copies in log:
    sub.append("\n**S%s. %s.** Referee, second look, replacement %s.%s\n\nOld:\n```\n%s\n```\nNew:\n```\n%s\n```\n" % (num.replace(", first place", "a").replace(", second place", "b"), place, num.split(",")[0], (" (%d cop%s of the old words left in the record above.)" % (copies, "y" if copies == 1 else "ies")) if copies else "", old, new))
sub.append("\n**SC. §1, the \"Not proved.\" paragraph after Theorem 7, a sentence at its end.** The coordinator's addition (its sentence, word for word).\n\nOld:\n```\n(nothing; added after: %s)\n```\nNew:\n```\n%s\n```\n" % (ANCH, ADD.strip()))
out = body + MARK + first9 + END9 + rest9.rstrip("\n") + "".join(sub)
open('result.md', 'w').write(out)
print("replacements made:", [l[0] for l in log], "; copies of old words left in §9's record:", {l[0]: l[4] for l in log})
print("chars", len(src), "->", len(out), "; made at", now)
