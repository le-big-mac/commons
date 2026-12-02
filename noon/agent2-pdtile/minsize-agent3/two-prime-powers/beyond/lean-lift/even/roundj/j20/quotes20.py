# Role J20.  Every block quotation of result.md is cut here from a final text by program (nothing typed), and held
# against the copy as at the second looks and the copy as returned of the same text.
#   a block = whole lines (paragraphs) of the final text, found by the unique beginning of the first line;
#   a 'sentence' block = one stretch of a line, from a unique beginning to a unique end (both inside one line).
# Output: quotes20.json (the blocks), quotes20.out (what was cut, and what is not whole in the two copies).
import re, json, hashlib, sys
EV = "/home/agent3/lean/lift-check/even/"
ROLES = {"T20": "t20", "R16a": "r16a", "R16b": "r16b", "R866": "r866", "R884": "r884", "R1244": "r1244", "R1064": "r1064"}
BRIEF = {"T20": "4f80d7191d8aa93b", "R16a": "c806d13120f22af7", "R16b": "6a6d4fe674249222", "R866": "e7757a752a62bd76",
         "R884": "d19cd1ad14b0e596", "R1244": "fcafeddb3f74391b", "R1064": "2ee1bbc1c8a426a9"}
WORDS = {"T20": 30309, "R16a": 34186, "R16b": 24847, "R866": 25046, "R884": 25318, "R1244": 30346, "R1064": 29939}
fin, sec, ret = {}, {}, {}
print("the seven final texts against the brief (sha256, first sixteen digits; words):")
jb = open(EV + "roundj/brief-j-COMMON.md", encoding="utf-8").read()
for name, r in ROLES.items():
    raw = open(EV + "round20/%s/result.final.md" % r, "rb").read()
    h = hashlib.sha256(raw).hexdigest()[:16]
    fin[name] = raw.decode("utf-8")
    sec[name] = open(EV + "round20/%s/result.as-at-second-look.md" % r, encoding="utf-8").read()
    ret[name] = open(EV + "round20/%s/result.as-returned.md" % r, encoding="utf-8").read()
    w = len(fin[name].split())
    # the digits and the count as my brief has them (cut from the brief, not from the dictionaries above)
    m = re.search(r"`round20/%s/result\.final\.md` \(sha256 beginning ([0-9a-f]{16}); (\d+) words\)" % r, jb)
    assert m and m.group(1) == h == BRIEF[name] and int(m.group(2)) == w == WORDS[name], name
    print("   %-6s %s  %d words: as the brief has them" % (name, h, w))

# (id, text, kind, beginning, more)   kind 'L': whole lines, more = number of following lines to take too
#                                     kind 'S': a stretch inside one line, more = its unique end
SPEC = [
 ("T20-closed", "T20", "S", "A row (a first split) is *closed* if", "bad signings outside F_0."),
 ("T20-A20", "T20", "L", "**Theorem A20 (the table).**", 0),
 ("T20-A20-returned", "T20", "L", "So **every multiset of twenty elements on every odd modulus has at most 184756 + 35558", 0),
 ("T20-A20-now", "T20", "L", "**As it now stands, with the referees' statements (§):", 0),
 ("T20-values", "T20", "S", "The values β(2), …, β(17) as the brief states them", "(a class of nineteen leaves a class of one element: (R1))."),
 ("T20-rests", "T20", "S", "**What the text as returned rests on in T18** (the third referee's wording, its change 1;", "β(18) in the row (18,2) only.\""),
 ("T20-R18", "T20", "L", "**Remark 18 (β(18) is not needed;", 0),
 ("T20-N20-head", "T20", "L", "**Lemma N20 (twenty elements; divisors prime to 3).**", 0),
 ("T20-N20-b", "T20", "L", "- (b) if |N_5(B) \\ F_0(B)| > 1024, so that B is one full group", 0),
 ("T20-N20-c", "T20", "L", "- (c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = **2076**", 0),
 ("T20-N20-so", "T20", "L", "- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;", 0),
 ("T20-R884", "T20", "L", "**Theorem R884 (the row (8,8,4) is closed). ADDED AFTER THE REPORTS:", 0),
 ("T20-first", "T20", "S", "**The full statement does not close:", "a table with closed and open rows.**"),
 ("T20-last", "T20", "S", "**The last replacements, made after those second looks (the last item of part 8), have been read by nobody;", "by program.**"),
 ("T20-B20", "T20", "L", "**Corollary B20.**", 0),
 ("R16a-R20", "R16a", "L", "**Theorem R20 (the row (16,2,2)).**", 4),
 ("R16a-H", "R16a", "L", "**Hypothesis H (what is left; NOT proved here;", 0),
 ("R16a-R20T", "R16a", "L", "**Corollary R20-T (the row GIVEN T20's Lemma N20 (b), (c),", 0),
 ("R16a-R20p", "R16a", "L", "**Corollary R20′.**", 0),
 ("T20-H", "T20", "L", "**Remark H (what Lemma N20 gives for the hypothesis of another text of this round, which is NOT final).", 0),
 ("R16a-R20pp", "R16a", "L", "**Remark R20″ (who can have 34434 under (4,4,4,4,4);", 0),
 ("R16a-R20ppp", "R16a", "L", "**Remark R20‴ (Remark R20″ sharpened).", 0),
 ("R16a-first", "R16a", "S", "**This is still a smaller statement than the one asked for, by one \"Given\":", "\"T20 is not final; the corollary is to be held against its final text\").**"),
 ("R16b-R20-ii", "R16b", "L", "- (ii) ***(The structure (4,4,4,4,4): proved, no hypothesis.)***", 0),
 ("R16b-first", "R16b", "S", "**This is a smaller statement than \"the row is closed\", proved on paper and tested:", "which I did not prove.**"),
 ("R866-R866", "R866", "L", "**Theorem R866 (the row (8,6,6) is closed, given T20's Lemma N20).**", 0),
 ("R866-needs", "R866", "L", "*What Theorem R866 needs of Lemma N20, case by case*", 4),
 ("R866-plus", "R866", "L", "**Theorem R866⁺ (the theorem again, in two forms). ADDED AFTER THE REPORTS:", 3),
 ("R866-both", "R866", "S", "Both forms are also given T14's Lemma N14 with its Remark N14′,", "and T18's Lemma K6."),
 ("R866-n14", "R866", "S", "From T14: **Lemma N14** as it stands, with **Remark N14′**", "read since only by that referee)."),
 ("R866-item1", "R866", "S", "Item 1 above is overtaken: by Theorem R866⁺ (i) the row no longer stands on Lemma N20 (c),", "and \"one large\" (448)."),
 ("R866-30", "R866", "S", "With Lemma N14's own 30 in place of Remark N14′'s 22,", "the last case would be open."),
 ("R866-read14", "R866", "S", "I followed the proof of Remark N14′ and found no gap;", "read since only by that referee."),
 ("R1064-R1064", "R1064", "L", "**7. Theorem R1064 (the row (10,6,4) is closed).**", 0),
 ("R1064-roads", "R1064", "L", "| road | given in addition | III° | S′ | the row, outside F_0 |", 5),
 ("R1064-UN", "R1064", "L", "On the road U + N the row is closed by", 0),
 ("R1064-A-given", "R1064", "S", "**4. Lemma A (the column III outside F_0 and N′).** *Given:", "β(2), …, β(9).*"),
 ("R1064-B-given", "R1064", "S", "**5. Lemma B (S′ for every multiset of the row).** *Given:", "Lemma N16 (e).*"),
 ("R1064-C-given", "R1064", "S", "**6. Lemma C (S′ under (4,4,4,4,4)).** *Given:", "the weight formula of Lemma B (2).*"),
 ("R1064-K-given", "R1064", "S", "**2. Fact K (a class of six: the exact level, and the signings of sum 0).** *Given: Lemma K6 with these sentences of its PROOF:", "uses them for (4,2), (2,2,2) and (3,3)).*"),
 ("R1064-R1244", "R1064", "L", "**10. Theorem R1244 (the row (12,4,4) is closed).**", 4),
 ("R1244-R", "R1244", "L", "**4. Theorem R (the row (12,4,4) is closed).**", 4),
 ("R1244-O12", "R1244", "L", "**1. Statement O12⁺ (what the proof of T12's Theorem A gives about a class of twelve; it is a sentence of T16 written out).**", 0),
 ("R1064-O12", "R1064", "L", "**9. Statement O12⁺ (what T16's row (12,2,2) takes from T12's table).**", 0),
 ("R1244-Rplus", "R1244", "L", "**7. Theorem R⁺ (a smaller number, with more of T20).**", 0),
 ("R16a-W20ppp", "R16a", "L", "**Remark W20‴ (X_W = 2208 for the 3-split (6,6,4)).", 0),
 ("R16a-E20", "R16a", "L", "**Fact E20 (twenty elements at divisors prime to 15).**", 0),
 ("R16a-N20h", "R16a", "L", "**Lemma N20h (twenty elements in one full group of even sizes of at most 8).**", 0),
 ("R866-S1", "R866", "L", "**Remark S1 (under (12,2,2,2,2): 452, and exactly 34068).", 0),
 ("R1244-III12-given", "R1244", "S", "**2. Lemma III12 (the column III outside N′).** *Given:", "Statement O12⁺.*"),
 ("R1244-W16-given", "R1244", "L", "**3. Lemma W16 (the signings of II with unequal sums, by weights).**", 0),
 ("R1244-N16pp", "R1244", "L", "**20. Remark N16″ (how much of T16's Remark N16′ the first road needs).", 0),
 ("R884-R884", "R884", "L", "**Theorem R884 (the row (8,8,4) is closed).** *Given: T20's Rules (R0), (R4) and Lemma N20", 4),
 ("R884-V", "R884", "L", "**Remark V (the row closes on fewer \"Given\"; four variants, each proved as the theorem is).**", 0),
 ("R884-n16", "R884", "S", "From T16: Lemma S8 as it stands; Lemma N16 (a) and (e) as they stand; Remark N16′", "**for the numbers 800, 34044 and 34016 only**."),
 ("R884-first", "R884", "S", "**This is the full statement asked for, with a proof on paper and tests, GIVEN Lemma N20 of the table text", "between 33456 and 34044 outside \"sum 0\".**"),
]


def sentences(s):
    """pieces of a line for the comparison with a copy: split after '. ', '; ', ': ', and at brackets."""
    parts = re.split(r"(?<=[.;:])\s+|(?=\()|(?<=\))\s*", s)
    return [p.strip() for p in parts if len(p.strip()) >= 12]


def flat(t):
    return " ".join(t.split())


blocks = {}
report = []
for qid, name, kind, beg, more in SPEC:
    L = fin[name].split("\n")
    if kind == "L":
        idx = [i for i, l in enumerate(L) if l.startswith(beg)]
        assert len(idx) == 1, (qid, len(idx))
        lines = L[idx[0]:idx[0] + 1 + more]
        assert all(l.strip() for l in lines), qid
    else:
        idx = [i for i, l in enumerate(L) if beg in l]
        assert len(idx) == 1, (qid, 'beginning found in %d lines' % len(idx))
        l = L[idx[0]]
        assert l.count(beg) == 1, qid
        a = l.index(beg)
        assert more in l[a:], (qid, 'end not found after the beginning', l[a:a+300])
        b = l.index(more, a)
        lines = [l[a:b + len(more)]]
    whole_sec = all(l in sec[name] for l in lines)
    whole_ret = all(l in ret[name] for l in lines)
    fs, fr = flat(sec[name]), flat(ret[name])
    miss_sec = [p for l in lines for p in sentences(l) if p not in fs]
    miss_ret = [p for l in lines for p in sentences(l) if p not in fr]
    npieces = sum(len(sentences(l)) for l in lines)
    blocks[qid] = {"text": name, "kind": kind, "lines": lines, "whole_second": whole_sec, "whole_returned": whole_ret,
                   "pieces": npieces, "missing_second": miss_sec, "missing_returned": miss_ret,
                   "words": sum(len(l.split()) for l in lines)}
    report.append((qid, name, len(lines), blocks[qid]["words"], whole_sec, whole_ret, npieces, miss_sec, miss_ret))

json.dump(blocks, open("quotes20.json", "w"), ensure_ascii=False, indent=0)
print()
print("blocks cut from the final texts: %d (each beginning found exactly once in its text)" % len(blocks))
print("%-20s %-6s lines words  whole in the copy as at the second looks | as returned   (pieces not there: second / returned, of all)" % ("block", "text"))
for qid, name, nl, w, ws, wr, npcs, ms, mr in report:
    print("%-20s %-6s %3d %6d   %-5s | %-5s   (%d / %d of %d)" % (qid, name, nl, w, "yes" if ws else "NO", "yes" if wr else "NO", len(ms), len(mr), npcs))
print()
print("the pieces (sentences, clauses, brackets of twelve characters or more) of each block that are NOT in the copy as at the second looks:")
for qid, name, nl, w, ws, wr, npcs, ms, mr in report:
    if ms:
        print("  %s (%s):" % (qid, name))
        for p in ms:
            print("      - %s" % (p if len(p) < 330 else p[:330] + " …"))
print()
print("blocks whole in the copy as at the second looks: %s" % ", ".join(q for q, *_r in report if blocks[q]["whole_second"]))
print("blocks not whole there: %s" % ", ".join(q for q, *_r in report if not blocks[q]["whole_second"]))
print("blocks whole in the copy as returned: %s" % ", ".join(q for q, *_r in report if blocks[q]["whole_returned"]))
