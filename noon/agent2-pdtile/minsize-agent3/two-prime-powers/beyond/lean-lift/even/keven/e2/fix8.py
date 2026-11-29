"""The replacements of the referee's second look (its section (6): R1a, R1b, R2, R3, R4a to R4e), and the two
sentences on what the referee has read.  Each old string must stand exactly once in the body of the text (before
section 9) and inside the section named; otherwise the program stops and writes nothing."""
import hashlib, subprocess
t = open('result.md', encoding='utf-8').read()
assert hashlib.sha256(t.encode('utf-8')).hexdigest() == "57be4eb451a5f1c2e4ae0288887bf3e3b395eeea8c63fe7604db1d4b778d6543", "result.md is not the text of the second look"
assert t == open('result.as-at-second-look.md', encoding='utf-8').read()
MARK = "\n## 9. Changes after the referee's report\n"
assert t.count(MARK) == 1
body, sec9 = t.split(MARK)
def section_of(pos):
    heads = [(body.index(f"\n## {k}. "), k) for k in range(1, 9)]
    s = 0
    for p, k in heads:
        if pos > p: s = k
    return s
REC = []
def rep(tag, place, sec, old, new, whose):
    global body
    n = body.count(old)
    if n != 1: raise SystemExit(f"STOP: {tag}: the old string stands {n} times in the body: {old[:80]!r}")
    s = section_of(body.index(old))
    if s != sec: raise SystemExit(f"STOP: {tag}: the old string stands in section {s}, not {sec}")
    body = body.replace(old, new); REC.append((tag, place, old, new, whose))
def insert_before(tag, place, sec, anchor, new, whose):
    global body
    n = body.count(anchor)
    if n != 1: raise SystemExit(f"STOP: {tag}: the anchor stands {n} times in the body: {anchor[:80]!r}")
    s = section_of(body.index(anchor))
    if s != sec: raise SystemExit(f"STOP: {tag}: the anchor stands in section {s}, not {sec}")
    body = body.replace(anchor, new + " " + anchor); REC.append((tag, place, None, new, whose))
rep("R1a", "§4, item on `quarter/one`", 4,
    "All of these are stated as proved in `quarter/one`; they were not refereed again:",
    "The first three are stated as proved in `quarter/one`, the last in `root/one`; they were not refereed again:",
    "Mine (my 2.4 ended so, after naming `root/one`)")
rep("R1b", "§6 item 1", 6,
    "All of these are stated as proved in `quarter/one`; they are used as stated there",
    "These are stated as proved in `quarter/one` (Theorem 5 in `root/one`); they are used as stated there",
    "Mine")
rep("R2", "§3, the referee's tests, Lemma 4 sub-item", 3,
    "over its 1,218,923 multisets for Lemmas 5, 6,",
    "over the 840,779 multisets of five elements among its 1,218,923 multisets for Lemmas 5, 6,",
    "The author's (my report has the phrase under \"Of the fives\")")
rep("R3", "§1, \"From below\"", 1,
    "by 2.10 the value is half the record plus half the expected number of values of D mod 175",
    "by 2.10 and Theorem 1 the value is half the record plus half the expected number of values of the parity of r of D mod 175",
    "The author's")
rep("R4a", "§1, Lemma 7, parenthesis", 1,
    "But the road is theirs: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T go the same way and further; see section 5.",
    "But its frame (the normal form, the cases by (n_1, n_2)) and its binding case are theirs: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T have them and go further; in the other cases the steps differ; see section 5.",
    "Mine")
rep("R4b", "§1, Corollary 4 (iii)", 1,
    "but it is not a second road: it goes the way of `kodd/result.final.md`, Theorem 2 and Lemma T, less far; section 5",
    "but its number does not come by a second road: its frame and its binding case, which gives the number, are those of `kodd/result.final.md`, Theorem 2 and Lemma T, less far; section 5",
    "The author's, built on mine")
rep("R4c", "§5, item on the K_odd base text", 5,
    "its paragraph \"Earlier forms, kept for comparison\"): the road of Lemma 7.",
    "its paragraph \"Earlier forms, kept for comparison\"): the frame and the binding case of Lemma 7.",
    "Mine")
insert_before("R4d", "§5, the same item, before \"The referee's remark\" (an insertion)", 5,
    "The referee's remark, arithmetic only, not required and not made here",
    "In its other shapes that text goes otherwise: by its §6 it uses its sum (1.3), K_other(D) ≤ b_3 + A_5 + C_all (a bound b_3 for D mod 3^a and sums over patterns), with refinements for two shapes; the induction of 2.11 on the inner decoration at the divisors with 9 | d is not in that §6 (by the referee's second look, which read its (1.1) to (1.3) and its §6 only then; neither it nor I read `kodd2`, `kodd3`, `kodd4`).",
    "Mine")
ADD = " in its frame and its binding case"
rep("R4e (1)", "§5 \"Mine\"", 5,
    "whose Theorem 2 and Lemma T go the same way and further.",
    "whose Theorem 2 and Lemma T go the same way" + ADD + " and further.", "Mine")
rep("R4e (2)", "§4 K_odd item", 4,
    "Lemma 7 goes their way (section 5)", "Lemma 7 goes their way" + ADD + " (section 5)", "Mine")
rep("R4e (3)", "head paragraph \"After the referee\"", 0,
    "**Lemma 7 goes the way of the K_odd base text**", "**Lemma 7 goes the way of the K_odd base text" + ADD + "**", "Mine")
Y = ("The referee read the changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 16 places). "
     "Its verdict, in its words: \"pass with sentences to replace. No statement, constant or proof step is wrong or changed beyond Theorem 3's hypothesis.\" "
     "Its replacements are made (section 9); it has not read them as made.")
rep("the coordinator's sentence (head)", "head paragraph \"After the referee\", last sentence", 0, "**The referee has not yet read the changes.**", Y, None)
n = sec9.count("The referee has not read any of this.")
if n != 1: raise SystemExit(f"STOP: section 9: the sentence stands {n} times")
sec9 = sec9.replace("The referee has not read any of this.", Y)
REC.append(("the coordinator's sentence (section 9)", "section 9, first paragraph, last sentence", "The referee has not read any of this.", Y, None))
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
out = ["", f"### After the referee's second look (28 November 2026, made at {now} UTC by the clock of the machine)", "",
       "The second look is `../report-referee-e2-2.md` (the text it read is kept by the coordinator as `result.as-at-second-look.md`). Its verdict is in the first paragraph of this section and at the head. Its section (6) gives nine replacements, R1a to R4e, each with place, old words and new words; all are made, word for word, by `fix8.py`, which wrote this list from the strings it replaced (it stops and writes nothing unless each old string stands exactly once, in the section named, outside the record above). **As the referee asks, it is recorded here that the words on the credit for Lemma 7 which it gave at its first look (\"the road is that of the K_odd base text\"; \"go the same way and further\") are changed at its second look (R4a to R4e):** in its words, \"my own sentence \"the road is that of the K_odd base text\" went too far. At first look I had not read how that text proves its other shapes.\" The entries 5, 7, 15 and 17 of the list above record the first-look wordings and are left as they were. Before R4d was made I read (1.1) to (1.3) and §6 of `kodd/result.final.md`. Two more sentences are replaced at the coordinator's word (what the referee has read). The referee's remark, offered and not required, recorded as its remark and not made: \"\"beyond its table\" in §4 and §6 is loose for n = 9, 11, 13, 15. The table's own entries there are what the line uses (refined by Lemma R at 9, 11, 13; unrefined at 15). Only β(7) = 7/32 lies outside the table. That looseness is also mine.\" No statement, constant or proof step is changed. The referee has not read these replacements as made.", ""]
for tag, place, old, new, whose in REC:
    head = f"**{tag}. {place}.**" + (f" Corrects, in the referee's words: \"{whose}\"." if whose else "")
    out.append(head); out.append("")
    if old is None: out.append("Old: nothing there (an insertion).")
    else: out.append("Old:"); out.append(""); out.extend("> " + l for l in old.split("\n"))
    out.append(""); out.append("New:"); out.append(""); out.extend("> " + l for l in new.split("\n")); out.append("")
new_t = body + MARK + sec9.rstrip("\n") + "\n" + "\n".join(out).rstrip("\n") + "\n"
open('result.md', 'w', encoding='utf-8').write(new_t)
print("replacements:", len(REC), " bytes:", len(new_t.encode('utf-8')), " sha256:", hashlib.sha256(new_t.encode('utf-8')).hexdigest(), now)
