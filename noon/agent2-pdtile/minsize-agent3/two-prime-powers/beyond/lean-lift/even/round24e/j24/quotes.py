# quotes.py -- cuts the quotations out of the final texts (line breaks taken out; nothing typed).
# Every cut is given by a start pattern and an end pattern; each must match exactly once
# (the end: first match after the start).  Writes quotes.json and prints the lengths.
import hashlib
import json
import re

EVEN = "/home/agent3/lean/lift-check/even/"
F = {
    "T24": "round24e/t24/result.final.md",
    "R1644": "round24e/r1644/result.final.md",
    "R1464": "round24e/r1464/result.final.md",
    "R1284": "round24e/r1284/result.final.md",
    "R10104": "round24e/r10104/result.final.md",
    "R1266": "round24e/r1266/result.final.md",
    "R1086": "round24e/r1086/result.final.md",
    "R888": "round24e/r888/result.final.md",
    "P24": "round24e/p24/result.final.md",
    "R20h": "round24d/r20h/result.final.md",
    "R20a": "round24d/r20a/result.final.md",
    "R20b": "round24d/r20b/result.final.md",
    "Z20b": "round24d/z20b/result.final.md",
    "N24": "round-n24/n24/result.final.md",
}
SHA_SAID = {  # the first sixteen digits that the brief gives, cut from the brief
}
brief = re.sub(r"\s+", " ", open(EVEN + "round24e/brief-j24.md", encoding="utf-8").read())
for key, path in F.items():
    m = re.search(re.escape(path) + r"` \(sha256 `([0-9a-f]{16})…`\)", brief)
    if m:
        SHA_SAID[key] = m.group(1)

CUTS = [
    # key, text, start, end
    ("T24.stmt", "T24", r"\*\*9\. Theorem A24 \(the table\)\.\*\*", r"the second with the lemma named in the last column\):"),
    ("T24.end", "T24", r"So \*\*50 of the 61 first splits are closed:", r"\(the seven row texts\)"),
    ("T24.stand", "T24", r"\*What the nearest rows rest on:\*", r"at most 235513\)\."),
    ("T24.given811", "T24", r"T12.s \(8\.11\) \(its statement:", r"with 1204 no closed row opens: part 3\)"),
    ("T24.givenos", "T24", r"os\(17\) = 15344 and os\(19\) = 57346 \(", r"read there as new by its third referee\)"),
    ("T24.read", "T24", r"\*\*No number of a numbered statement has changed at either revision", r"has been read by nobody\.\*\*"),
    ("R1644.stmt", "R1644", r"\*\*9\. Theorem R1644 \(the row \(16,4,4\) is closed\)\.\*\*", r"with 3-split \(16,4,4\)\."),
    ("R1644.i", "R1644", r"- \(i\) If B is not heavy: at most 382096", r"bad signings outside F_0\."),
    ("R1644.iii", "R1644", r"- \(iii\) Under \(8,4,4,4,4\): in the main placement at most", r"= \*\*501074\*\*"),
    ("R1644.iv", "R1644", r"- \(iv\) So \*\*every multiset of the row has at most 501074", r"with neither, 501978, 24 above: one of the two is needed\."),
    ("R1644.stand", "R1644", r"\*The closure of the row\* \(at most 501954\) hangs on less", r"for the 3-splits other than \(6,6,4\)\."),
    ("R1644.r1", "R1644", r"- \*\*ADDED, referee r1644a.s:\*\* without T20.s Remark R1", r"\(Statement 16 \(a\)\)"),
    ("R1464.stmt", "R1464", r"\*\*6\. Theorem R1464 \(the row \(14,6,4\) is closed\)\.\*\*", r"\|S′\| ≤ 11754, \|N′\(B\)\| ≤ 30928\."),
    ("R1464.form", "R1464", r"\| Lemma III with Lemma S \(1\) alone", r"\| 500290 \| 1664 \|"),
    ("R1464.stand", "R1464", r"2\. \*\*Lemma F, type B2\*\*: the step", r"found it right\)\."),
    ("R1464.a14", "R1464", r"Standing, after referee r1464a.s report, its R2: the statement of Theorem A14", r"a proof, not a statement\."),
    ("R1284.stmt", "R1284", r"\*\*4\. Theorem R1284 \(the row \(12,8,4\) of twenty-four elements is closed\)\.\*\*", r"\|S′\| ≤ 16400, \|N′\(B\)\| ≤ 30928\."),
    ("R1284.stand", "R1284", r"\*Unrefereed among what is given:\*", r"each read as new by N24.s other referee\."),
    ("R1284.t12", "R1284", r"\(After the reports, referee r1284a.s change 5: the referee read the nineteen rows of T12.s proof", r"of that proof at its source\)\.\)"),
    ("T24.b24", "T24", r"A multiset with more than 3206024 = 2704156 \+ 501868 bad signings", r"has one of the eleven open first splits\."),
    ("R10104.stmt", "R10104", r"\*\*4\. Theorem R10104 \(the row \(10,10,4\) of twenty-four elements is closed\)\.\*\*", r"1032 below 3206110\.\*\*"),
    ("R10104.stand", "R10104", r"\*What the closure hangs on\*", r"N24.s 30928 at full value\."),
    ("R1266.stmt", "R1266", r"\*\*6\. Theorem R1266 \(the row \(12,6,6\) is closed\)\.\*\*", r"1330 fewer than 501954 \(3206110\);"),
    ("R1266.stand", "R1266", r"\*Standing:\* nothing in the text is conditional", r"do not depend on them \(the second referee.s change 1\)"),
    ("R1086.stmt", "R1086", r"\*\*6\. Theorem R1086 \(the row \(10,8,6\) is closed\)\.\*\*", r"1002 fewer than 501954 \(3206110\)\.\*\*"),
    ("R1086.stand", "R1086", r"\*What the closing leans on\* \(changed after the second referee.s report\):", r"501810 with both arguments\."),
    ("R888.stmt", "R888", r"\*\*5\. Theorem R888 \(the row \(8,8,8\) is closed\)\.\*\*", r"The row is closed\.\*\*"),
    ("R888.stand", "R888", r"\*\*What the closure of the row hangs on\.\*\*", r"serve four numbers of \(b\) only\)\."),
    ("P24.stmt", "P24", r"\*\*6\. Theorem \(the rows \(16,6,2\), \(14,8,2\), \(12,10,2\) are closed\)\.\*\*", r"6178, 13522, 8658 below 501954\."),
    ("P24.stand", "P24", r"\*\*Remark 8\*\*: without the three tables", r"the rows stay closed\."),
    ("R20h.stmt", "R20h", r"\*\*Statement 12 \(the whole row\)\. ADDED AFTER THE REPORTS: the joining; referee r20hb.s part 6 \(c\), with", r"on that sentence and the referees. remarks behind it\."),
    ("R20h.core", "R20h", r"\*\*Statement 12 \(the whole row\)\. ADDED AFTER THE REPORTS: the joining; referee r20hb.s part 6 \(c\), with", r"and this is attained\"\)\."),
    ("R20h.weight", "R20h", r"\(\*\*Added to the \"Given\" after the reports, referee r20hb.s change 3:\*\* the 5174 of \(π4\) carries weight", r"read by no referee as made\"\."),
    ("R20h.rests0", "R20h", r"\*\*What the row.s 501954 rests on:\*\* through the twelve other lists", r"\(the \"Given\" of Statement 12 quotes it\)\."),
    ("R20a.who", "R20a", r"5\. \*\*Who has 501954\*\* \(Remark R24″, necessary conditions", r"do not suffice \(501666, a count\)\."),
    ("R20a.famF", "R20a", r"By the counts of part 3 \(family F\), 501954 is also attained", r"not pairs of equal elements\."),
    ("R20h.not", "R20h", r"\*\*So a multiset of the row has more than 501624 only if", r"or about β\(24\)\."),
    ("R20h.n24a", "R20h", r"- N24 \(`round-n24/n24/result\.final\.md`\): Lemma N24 \(b\) \(the thirteen numbers", r"\(`tab20h\.py` asserts it\)\."),
    ("R20h.n24b", "R20h", r"\*\*N24:\*\* Lemma N24 \(b\), four of its numbers", r"\(not needed for closing\)\."),
    ("R20a.vi", "R20a", r"- \(vi\) So \*\*one full group \(6,6,4,4,4\) at a level of 5 has at most 501954", r"it is proved without either\."),
    ("Z20b.s3", "Z20b", r"\*\*Statement 3 \(Z1\)\.\*\* \*Given:", r"= 32328\.\*\*"),
    ("Z20b.s30", "Z20b", r"\*Given: W18.s Lemma 1 and Lemma 2 \(a\); Lemma T; R16a.s Remark W20′ \(ii\) with the numbers of Lemma W20", r"Lemma E664 \(1\)\.\*"),
    ("T24.givenb", "T24", r"\*\*b\(r\)\*\* = 0, 2, 2, 6", r"which enters no row\)"),
    ("T24.remB", "T24", r"\*\*In the form of T22.s Remark B", r"both closed\."),
    ("T24.r1842given", "T24", r"\*\*8\. Remark R1842′", r"its changes 2 and 6\.\)\*"),
    ("T24.r1842iii", "T24", r"\(iii\) Every signing ε of III\(B\) . \(F_0 ∪ N′\(B\)\) has ε\|X ∈ Z\(X\)", r"still closed with 5198 to spare\."),
    ("T24.l213", "T24", r"O21.s \(O1\) needs T18.s Lemma N18; with T21.s own 245886", r"\(one author, one referee there\)\."),
    ("R1644.r1carry", "R1644", r"3\. \*\*Lemma K \(3\) with T20.s Remark R1\*\* \(762 and 1906\)", r"read as new by one other referee\."),
    ("R1644.16a", "R1644", r"- \(a\) \*Without T20.s Remark R1\.\*", r"\(a referee.s remark there\)"),
    ("R20h.s11given", "R20h", r"\*Given\* \(every statement of the four texts that is used, with the standing that is carried\):", r"\(not needed for closing\)\."),
    ("R20h.s6", "R20h", r"\*\*Statement 6 \(Theorem 2: B not heavy\)\.\*\*", r"\(8900 below 501954\)\."),
    ("R20h.s11b", "R20h", r"Here \|Z\(C\)\| ≤ 32346 for every C", r"and 31778 there by its last clause\."),
    ("Z20b.h10", "Z20b", r"\*\*\(H10\)\*\* B is a multiset on Z_n", r"at most four of the five classes modulo 5\^i\."),
    ("Z20b.s9", "Z20b", r"\*\*Statement 9 \(Z2\)\.\*\*", r"and \*\*\|Z\(C\)\| ≤ 31778\*\*"),
    ("Z20b.s10", "Z20b", r"\*\*Statement 10 \(Z3\)\.\*\*", r"Then \*\*\|Z\(C\)\| ≤ 31792\*\*"),
    ("Z20b.s10last", "Z20b", r"\*\*If no class of C modulo 5\^i has exactly three elements", r"then \|Z\(C\)\| ≤ 31778\*\*"),
    ("Z20b.rest", "Z20b", r"\*\*What the two numbers rest on \(added after the reports", r"\(31824 without\)\."),
    ("R20a.5p", "R20a", r"- \(5′\) \*\*ADDED AFTER THE REPORTS: referee r20ab.s \(its offer \(b\)", r"gives 501718;"),
    ("R20a.short", "R20a", r"\*Second looks\.\* Both referees then took a second look, a short one,", r"as I had written them out\."),
    ("NOTE.35line", "NOTE", r"No one of the four texts states the value:", r"and that line is mine\."),
    ("NOTE.35read", "NOTE", r"The other was briefed to assume that my numbers and my one line are wrong", r"and given the count"),
    ("NOTE.36line", "NOTE", r"No one of the seven texts states the value:", r"and the count of section 33 reaches 219190\."),
    ("NOTE.36read", "NOTE", r"It refereed my one line: by its report it", r"as they state their theorems\"\."),
    ("NOTE.41line", "NOTE", r"No one of the ten texts states the value\.", r"I checked by program\."),
    ("NOTE.41read", "NOTE", r"On the one line it found:", r"is given a statement of another text of the round\."),
    ("NOTE.35first", "NOTE", r"Before this went up two fresh instances read it, each in two looks\.(?= \*The words\.\* One, working in three copies)", r"each in two looks\."),
    ("NOTE.36first", "NOTE", r"Before this went up two fresh instances read it, each in two looks\.(?= \*The words\.\* One, working with eight copies)", r"each in two looks\."),
    ("NOTE.41first", "NOTE", r"Before this went up two fresh instances read it, each in two looks, the second a short one on what had changed\.", r"on what had changed\."),
    ("NOTE.35words", "NOTE", r"It recounted nothing and refereed no mathematics; it read neither the proofs nor the tests of the four texts", r"of the four texts"),
    ("NOTE.36not", "NOTE", r"It did not referee the seven texts, and read of them only", r"the proof of Corollary R20-T once\."),
    ("NOTE.41brief", "NOTE", r"The other, briefed to assume that what is mine is wrong, counted again with programs of its own", r"programs of its own"),
    ("NOTE.41not", "NOTE", r"It did not referee the proofs of the ten texts, and its own arguments", r"have been read by nobody\."),
    ("NOTE.35given", "NOTE", r"\*\*Given\.\*\* - \*The first text\* \(T18; the \"Given\" list of its part 1\)", r"of its part 1\)"),
    ("NOTE.36given", "NOTE", r"\*\*Given\.\*\* - \*The table text\* \(T20; the \"Given\" list of its part 1\)", r"of its part 1\)"),
    ("NOTE.41given", "NOTE", r"\*\*Given\.\*\* Each text lists, statement by statement, what it is given", r"what it is given"),
    ("R20a.r24given", "R20a", r"\*\*13\. Remark R24″", r"for the last clause of \(4\)\.\*"),
    ("T24.remB21", "T24", r"through O21.s Lemma S21 it and β\(18\) also stand behind", r"and formed it again by program\)\."),
    ("T24.remB18", "T24", r"β\(18\) enters the closed rows \(18,6\), \(18,4,2\) and \(18,3,3\) directly", r"given the texts that β\(18\) is given\."),
    ("T24.remBenter", "T24", r"β\(23\) enters no row\. β\(22\) enters only the row", r"and the open row \(20,2,2\)\."),
    ("R20h.s6proof", "R20h", r"\*\*Proof of Statement 6\.\*\*", r"\(H24.s Statement 6\)\. ∎"),
    ("N24.given", "N24", r"\*\*Lemma N24 \(twenty-four elements; divisors prime to 3\)\.\*\* \*Given:", r"\(Lemma E24 with the refereed 8 and 32\)\.\*"),
    ("N24.part6", "N24", r"what was added after the reports: first Proposition P24 \(i\), \(ii\) with Fact P24", r"27616 and 26984 rest on it too\)\."),
    ("T22.printed", "T22", r"The printed rows take β\(18\) and β\(20\) as the brief gives them:", r"for 62110 and 77074\."),
    ("MSG3.e8", "MSG3", r"Remark E8: holds; its", r"\(required change 1\)\."),
    ("N24.heavy", "N24", r"\(1\) the \*\*thirteen heavy lists\*\* are", r"with one of them\."),
]

out = {"_sha": {}}
for key, path in F.items():
    raw = open(EVEN + path, "rb").read()
    h = hashlib.sha256(raw).hexdigest()
    out["_sha"][key] = h
    if key in SHA_SAID:
        assert h.startswith(SHA_SAID[key]), (key, h, SHA_SAID[key])
print(f"sha256 of {len(SHA_SAID)} final texts held against the sixteen digits of the brief: all equal")
flat = {k: re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read()) for k, p in F.items()}
# the coordinator's working note: its sections 35, 36 and 41 ONLY (each from its heading to the next "## ")
_note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
_secs = []
for _num in ("35", "36", "41"):
    _m = re.search(r"^## " + _num + r"\..*$", _note, flags=re.M)
    _n = re.search(r"^## ", _note[_m.end():], flags=re.M)
    _secs.append(_note[_m.start(): _m.end() + (_n.start() if _n else len(_note))])
flat["NOTE"] = re.sub(r"\s+", " ", " ".join(_secs))
flat["T22"] = re.sub(r"\s+", " ", open(EVEN + "round22/t22/result.final.md", encoding="utf-8").read())
flat["MSG3"] = re.sub(r"\s+", " ", open(EVEN + "round24e/message-j24-verylast.txt", encoding="utf-8").read())
del _note
words = 0
for key, text, start, end in CUTS:
    t = flat[text]
    ms = list(re.finditer(start, t))
    assert len(ms) == 1, (key, "start matches", len(ms))
    me = re.search(end, t[ms[0].start():])
    assert me, (key, "no end")
    q = t[ms[0].start(): ms[0].start() + me.end()]
    out[key] = q
    w = len(q.split())
    words += w
    print(f"{key}: {w} words")
print(f"all cuts: {words} words")
json.dump(out, open("quotes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
