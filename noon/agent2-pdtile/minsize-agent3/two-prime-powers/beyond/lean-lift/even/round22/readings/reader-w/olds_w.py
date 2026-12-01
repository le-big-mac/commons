# Reader's check: each Old stretch of the report stands exactly once in its source file; each quotation
# that the report's New texts take from the records stands in the file named.  Read only.
import re
SRC = "/home/agent3/pq2/rule-drafts/round-sec41/"
REC = "/home/agent3/lean/lift-check/even/round22/"
def load(p):
    return open(p, encoding="utf-8").read()
olds = [
 ("section-41.draft.md", "and only on a modulus that 93555 divides (its Remark R22‴, the third referee's)"),
 ("section-41.draft.md", "For a multiset that is one full group (6, 4, 4, 4, 4) at a level of 5 the text has 33728 = 4·8432 for W, 2048 for S and 8206 for N′(B): 87516 + 33728 + 2048 + 8206 = 131498, **and the record has each of the four numbers** (section 38's count by pieces, as my brief gave it), so this case has nothing to spare."),
 ("section-41.draft.md", "the record's case too takes one, through the text's lemma on twenty elements (\"R16a's Remark E20′, its first referee's, added after its reports\")."),
 ("section-41.draft.md", "Of the three other statements of the table I make no such claim either way."),
 ("section-41.draft.md", "; both are mended."),
 ("section-41.draft.md", "No referee found a gap, at either look, in any of the ten."),
 ("section-41.draft.md", "What they required at the first looks were credits, \"Given\" lines with the standing of what is given, and wordings;"),
 ("section-41.draft.md", "each referee read the changes in its part and, as new, what another referee had drawn;"),
 ("section-41.draft.md", "the roles are my brief's, after the plan."),
 ("pieces41.md", "the roles are my brief's, after the plan."),
 ("pieces41.md", "that the seven statements together give the value is one line, which the plan and my brief laid out and the table text states."),
 ("pieces41.md", "was laid out by the plan and the brief and is stated by the table text; it is not a finding of mine."),
 ("index-line41.txt", "was laid out by the plan and the brief and is stated by the table text."),
 ("section-41.draft.md", "at section 37's and section 36's sentences on twenty-two elements under \"What is not done\", at the bracket of section 17 that section 38 added, and at the three places where the sections on the picture say that twenty-two marks stay open."),
 ("section-41.draft.md", "each known only between a count and a bound, and of the 46 other first splits."),
 ("section-41.draft.md", "R886's names two such remarks (\"T14's Lemma N14 with its Remark N14′ and T16's Lemma N16 with its Remark N16′\"; by its Theorem R886⁺ the row closes on either remark alone, at 131312 or 131344, and not without both)"),
 ("section-41.draft.md", "and |Z(C)| ≤ 8432 with none of the remarks when C misses"),
 ("section-41.draft.md", "R1084: \"Lemma III1084; Lemma S1084; N22's Lemma N22 (|N′(B)| ≤ 8206).\" R1264: \"Lemma N22 in the form above; Lemmas A22 and B22.\""),
 ("pieces41.md", "A multiset with the largest count, 836930 of 4194304, lies in"),
 ("section-41.draft.md", "I gave 0.3 to 0.45 to each hard row and 0.05 to the whole"),
 ("owner-note41.txt", "and three to four and a half in ten for each hard case."),
 ("owner-note41.txt", "two for the hardest case (the one in which the worst marking lies)"),
 ("owner-note41.txt", "one settled the hardest case outright"),
 ("owner-note41.txt", "The other attempt at the hardest case reached it"),
 ("owner-note41.txt", "one clause of one lemma was false as worded and one condition in one theorem was not enough as worded (both mended)"),
 ("owner-note41.txt", "None found a hole."),
 ("section-41.draft.md", "on built and on searched multisets;"),
 ("pieces41.md", "and for m = 22 the exact value of section 41 has replaced them;"),
 ("pieces41.md", "and for twenty-two marks since section 41; no number of marks up to twenty-three stays open."),
 ("section-41.draft.md", "and its smaller numbers (120, 174, 458 to spare) take statements added after the reports."),
 ("section-41.draft.md", "131378 without a remark of a referee of section 35's text,"),
 ("section-41.draft.md", "and each given a statement of one of section 36's texts;"),
 ("section-41.draft.md", "R1066's Fact Q6, with the consequence that"),
 ("section-41.draft.md", "closes the row \"without T16's Remark N16′\" at 131420."),
 ("pieces41.md", "one section more under \"Where to read more\";"),
 ("section-41.draft.md", "832474 (the author's)"),
 ("section-41.draft.md", "my briefs, the 44 reports of the referees,"),
 ("pieces41.md", "none found a gap at either look."),
 ("index-line41.txt", "none found a gap;"),
 ("pieces41.md", "without finding a gap."),
]
for f, o in olds:
    n = load(SRC + f).count(o)
    print("%s  x%d  %s" % ("OK " if n == 1 else "BAD", n, (f + ": " + o)[:150]))
quotes = [
 ("r18a/result.final.md", "the theorem is not proved for a class of eighteen with these 3-splits"),
 ("r18a/result.final.md", "\"a multiple of 93555\" is the planner's guess"),
 ("t22/result.final.md", "\"ADDED AFTER THE REPORTS\" there"),
 ("report-referee-r18a3.md", "wrong as to Lemma W (2)"),
 ("report-referee-r1084b.md", "false as worded"),
 ("report-referee-r1084b.md", "no number hangs on it"),
 ("report-referee-r1264b.md", "wrong by the text's own numbers"),
 ("report-referee-r18a1.md", "says more than the proof shows"),
 ("report-referee-r18b1.md", "I found no gap that changes a statement or a number of my part"),
 ("report-referee-r18b1.md", "one line missing"),
 ("report-referee-u20a.md", "false arithmetic"),
 ("r886/result.final.md", "not, by this argument, without both"),
 ("w18/result.final.md", "added after T18's reports"),
 ("r1084/result.final.md", "Lemma T and (F1), for the cover and for |E|"),
 ("r1264/result.final.md", "Lemma T and (F1)"),
 ("r18a/result.final.md", "my counting was on built families"),
 ("t22/result.final.md", "it did not decide whether O_K is empty"),
 ("r1066/result.final.md", "Read by no second referee"),
 ("r1264/result.final.md", "but Remark H, which only the referee who drew it and I have read"),
 ("r18a/result.final.md", "by no referee as new"),
 ("t22/result.final.md", "The rows (22), (21,1), (19,2,1) are exact"),
 ("r18a/result.final.md", "87516 + 1154 + 33760 + 8206"),
 ("brief-twenty-two-COMMON.md", "have roles of their own"),
 ("report-brief-reader.md", "have roles of their own"),
]
for f, q in quotes:
    t = load(REC + f)
    k = t.find("## Report (the referee)")
    if f.startswith("report-referee") and k < 0:
        m = re.search(r"^# .*$", t, flags=re.M); k = m.start() if m else 0
    own = t[k:] if f.startswith("report-referee") else t
    print("%s  x%d  %s: %s" % ("OK " if own.count(q) >= 1 else "BAD", own.count(q), f, q[:90]))
