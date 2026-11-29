"""Makes the last changes in result.md after the referee's second look (../report-referee-n2-2.md), starting from
the version it read (result.as-at-second-look.md):
 (A) its seven replacements, taken Old -> New BY PROGRAM from the report itself, each Old asserted to occur once;
 (B) three sentences brought up to date (the head; item 1 of part 6; the last paragraph), with the times in the head;
 (C) the third text's lines read for replacement 1, added to "What I read for these credits";
 (D) one wording for the place of BB(1), BB(2) (the report's point that was not required).
usage: revise_after_second_look.py HH:MM"""
import io, re, sys
now = sys.argv[1]
s = io.open('result.as-at-second-look.md', encoding='utf-8').read()
report = io.open('../report-referee-n2-2.md', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)

# (A) the seven replacements, read from the report
items = re.findall(r'^(\d+)\. Line (\d+)\. Old: `([^`]*)` → New: `([^`]*)`', report, flags=re.M)
assert [int(i[0]) for i in items] == [1, 2, 3, 4, 5, 6, 7], items
for num, line, old, new in items:
    assert s.count(old) == 1, (num, s.count(old))
    where = s[:s.index(old)].count('\n') + 1
    print('replacement %s: Old occurs once, at line %d of the version read (the report says line %s)' % (num, where, line))
    s = s.replace(old, new)

# (D) one wording for the place of BB(1), BB(2): "its §1 and §3"
rep("and eight numbers, two of its §3 and six of its Theorem 6)", "and eight numbers, two of its §1 and §3 and six of its Theorem 6)")
rep("(BB(1), BB(2) in its §3 and §4; BB(3), …, BB(8) in the list of its Theorem 6)", "(BB(1), BB(2) in its §1 and §3; BB(3), …, BB(8) in the list of its Theorem 6)")

# (C) what was read for replacement 1
rep("and for G3 its lines 117 to 120, 249 to 252, 296 and 305.",
    "and for G3 its lines 117 to 120, 249 to 252, 296 and 305. After the referee's second look: the third text's lines 371 to 375 (case (c) of its proof of β(8), which is its lines 373 to 374, with the lines around it), for the second time.")

# (B) the three sentences, and the times in the head
rep("this revision, after a referee's report, at 08:28 UTC)",
    "the revision after the referee's first report at 08:28 UTC, kept as `result.as-at-second-look.md`; this last version, after its second look, at " + now + " UTC)")
rep("The whole text as returned has had one look so far by a referee who worked alone", "The whole text as returned has been read by a referee who worked alone")
rep("Its verdict, in its words: \"I found no error and no counterexample.", "Its verdict at that first look, in its words: \"I found no error and no counterexample.")
rep("Its five required changes are made in this version (listed there, with `result.changes-after-referee.diff`); the changes made after its report have been read by nobody yet.",
    """Its five required changes were then made (listed there, with `result.changes-after-referee.diff`), and the referee has read them at a second look (`../report-referee-n2-2.md`). Its verdict on the revision, in its words: "The revision is sound; I ask for seven small replacements, none of which touches a statement, a proof or a number." and "After replacements 1 to 7 the text may stand as it is." What the second look did not read, in its words: "This second look did not read again the proofs of part 2 that the comparison shows unchanged, reran no count, did not read `revise_after_referee.py`, `check_quotes.py` or `ctx.py`, and of the three texts read again only the third's lines 117–120 and 373–374 and the section headings of the second and third." The seven replacements are made in this version; they, and the sentences brought up to date with them, were made after that look and have been read by nobody.""")
rep("nobody has yet read the proof as it stands here, or my check.",
    """at its second look the referee has read the proof as it stands here and my check: "Lemma G1 in 2.4 has my statement, proof and 'Given then' word for word." and "'My check of this proof, step by step' says nothing untrue and nothing the proof does not give.\"""")
rep("These changes have been read by nobody yet.",
    """These changes have since been read by the referee at a second look (`../report-referee-n2-2.md`; the version it read is kept as `result.as-at-second-look.md`): "The revision is sound; I ask for seven small replacements, none of which touches a statement, a proof or a number." and "After replacements 1 to 7 the text may stand as it is."

**After the second look.** Made by `revise_after_second_look.py` from the version the referee read (`result.changes-after-second-look.diff`; the checksum of this last version is in `result.final.sha256`): its seven replacements, word for word, taken by the program from the report itself; three sentences brought up to date (in the head, with the times there; in item 1 of part 6; and the last sentence of the paragraph above); the third text's lines 371 to 375 added to "What I read for these credits" in part 5; and one wording, "its §1 and §3", for the place of BB(1), BB(2) in "In short" and in item 2 of the list above, a point of the second look that was not required. Nothing else was changed; no statement, proof or number is touched. These last changes, made after the second look, have been read by nobody.""")
io.open('result.md', 'w', encoding='utf-8').write(s)

# the words quoted from the second report: do they stand there?
def norm(t): return re.sub(r'\s+', ' ', t).replace('"', "'")
R = norm(report)
for q in ["The revision is sound; I ask for seven small replacements, none of which touches a statement, a proof or a number.",
          "After replacements 1 to 7 the text may stand as it is.",
          "This second look did not read again the proofs of part 2 that the comparison shows unchanged, reran no count, did not read `revise_after_referee.py`, `check_quotes.py` or `ctx.py`, and of the three texts read again only the third's lines 117–120 and 373–374 and the section headings of the second and third.",
          "Lemma G1 in 2.4 has my statement, proof and 'Given then' word for word.",
          "'My check of this proof, step by step' says nothing untrue and nothing the proof does not give."]:
    assert norm(q) in R, q[:60]
    assert norm(q) in norm(s), q[:60]
print('five strings quoted from the second report: each stands in the report and in result.md (quotation marks inside a quotation written as single marks)')
t3 = norm(io.open('../../quarter/three/result.md', encoding='utf-8').read())
for q in ["Each pair has signs −v and fills, with b_0, the same group at level j ≥ 1 ('the root', the same x)", "B mod 3^j is one group (2, 3, 3)"]:
    assert norm(q) in t3 and norm(q) in norm(s), q
print('two strings of replacement 1 quoted from the third text: each stands there (its lines 373 to 374) and in result.md')
print('written')
