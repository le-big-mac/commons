"""After the referee's second look (../report-referee-w2-2.md): makes its replacements 1 to 6 and its offered 7 in
result.md, with the old and the new words taken from the report itself; each old string must stand exactly once IN THE
PLACE THE REPORT NAMES (the program stops otherwise).  result.as-returned.md and result.as-at-second-look.md are only read."""
import datetime, re
R = open("../report-referee-w2-2.md").read()
s = open("result.md").read()
assert s == open("result.as-at-second-look.md").read()
one = " ".join(open("/home/agent3/lean/lift-check/even/kconst/one/result.md").read().split())
# ---- the strings, from the report
rs = R[R.index("## Replacements"):R.index("## Not read at this look")]
def after(tag, text):
    out = []
    for line in text.splitlines():
        if tag in line:
            t = line.split(tag, 1)[1].strip()
            assert t.startswith('"') and t.endswith('"'), line
            out.append(t[1:-1])
    return out
items = re.split(r"\n(?=\d\. \*\*)", rs)[1:]
assert len(items) == 7, len(items)
old = {}; new = {}
for i in range(5):
    o, n = after("*Old:*", items[i]), after("*New:*", items[i]); assert len(o) == 1 and len(n) == 1, i
    old[i + 1], new[i + 1] = o[0], n[0]
add6 = after("*Add:*", items[5]); assert len(add6) == 1; add6 = add6[0]
s7 = after("A sentence for statement 5, if you want it:", items[6]); assert len(s7) == 1; s7 = s7[0]
verdict = [l for l in R.splitlines() if l.startswith("**Pass with sentences to replace.**")]; assert len(verdict) == 1
verdict = verdict[0].replace("**", "")
assert "has 18 places" in R
# ---- the quotations of replacement 6, word for word in the first text (line breaks as spaces)
for q in ("I bound it by 1/64 without using that v_d ≠ v_(d/3) (g not constant)", "The same for the cells c ≠ 0 when k ≥ 2", "v_d ≠ v_(d/3) needs g not constant, and g_x = u_x − f_1"):
    assert q in add6 and q in one, q
assert "If n_1, n_2 ≥ 2 are even, then for every d = 3·5^j | L: > P(v_d new at d, v_d ≡ r mod 2) ≤ 1/256." in one      # (M) as the first text states it
# ---- places
def bounds(a, b):
    assert s.count(a) == 1, a
    i = s.index(a)
    if b is None: return i, len(s)
    return i, s.index(b, i + len(a))      # the first place after the start where the next part begins (the end marker of the head stands a second time inside section 9, in a quotation)
PL = {"head": ("**Status after the referee's report", "**Status (of the text as returned).**"),
      "st5": ("**5. Proposition 4 (one cell, powers of 5).**", "**6. Theorem 3 (the divisors with 9 ∤ d, all even layers).**"),
      "st8": ("**8. What is not reached, exactly.**", "**9. For the table of role W3"),
      "s3": ("## 3. Tests", "## 4. What is used from the texts"),
      "s5": ("## 5. Whose is what", "## 6. What I am least sure of"),
      "s9": ("## 9. Changes after the referee's report", None)}
log = []
def rep(place, label, where, o, n, kind="repl"):
    global s
    i, j = bounds(*PL[place]); seg = s[i:j]
    assert seg.count(o) == 1, ("old string not found exactly once in the place named", label, seg.count(o), o[:60])
    s = s[:i] + seg.replace(o, n) + s[j:]
    log.append((label, where, o, n, kind))
MARK = " (this passage as the referee corrected it at its second look; it is no longer the wording of its first report)"
rep("s5", "1 (required; corrects the author's sentence)", "§5, the item on e1", old[1], new[1])
rep("st8", "2 (required; corrects the author's sentence)", "§1, statement 8, \"My guess\"", old[2], new[2])
rep("head", "3 (required; corrects the author's sentence)", "the head paragraph", old[3], new[3])
rep("s3", "4 (required; corrects a sentence of the referee's own first report)", "§3, \"By the referee's report\", Proposition 4", old[4] + '"', new[4] + '"' + MARK)
rep("s3", "5 (required; corrects a sentence of the referee's own first report)", "§3, \"By the referee's report\", Case (C)", old[5] + '"', new[5] + '"' + MARK)
anchor6 = "the referee's report does not have it: it read that text up to §7c)."
rep("s5", "6 (required; by the report \"An omission of the author's and of my first report\")", "§5, the item on the first text, after the sentence on its §9", anchor6, anchor6 + " " + add6, kind="add")
anchor7 = "(It lowers the weight of the pattern 15 only to 1/256, the bound (N) for two cells; see statement 8.)"
assert s7.endswith(".")
add7 = s7[:-1] + " (the referee's reading at its second look; checked by me case by case)."
rep("st5", "7 (offered; made after my own check)", "§1, statement 5, at its end", anchor7, anchor7 + " " + add7, kind="add")
now = datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M")
READ = "The referee read the changes at a second look on 28 November 2026 (by its own diff of the text as returned against the changed text, 18 places). Its verdict, in its words: \"" + verdict + "\" Its replacements are made (§9, \"After the referee's second look\"); **it has not read them as made.**"
rep("head", "the sentence on what the referee has read (asked for by the message that told me of the second look)", "the head paragraph", "**The referee has not yet read these changes.**", READ)
rep("s9", "the same sentence", "§9, its first paragraph", "**The referee has not read the text since.**", READ)
# ---- the sub-list
sub = ["", "**After the referee's second look (28 November 2026, " + now + " UTC).** The second look is `../report-referee-w2-2.md`; it read this text as it stood with the sha256 5f433c18d251ff9bab3650deea87e13c007bf7ec86ca32d4ab93a03e03706d59 (the author of the brief keeps that text as `result.as-at-second-look.md`). Its verdict, in its words: \"" + verdict + "\" It requires six replacements and offers a seventh. The six are made word for word by `second_look.py`, which takes the old and the new words from the report itself and stops if an old string does not stand exactly once in the place the report names. Before adding 6, the program looked up its three quotations in the first text (its §9, item 1, and its §7b; found word for word, line breaks apart). **The offered 7 is made too, after my own check** (`m_check.py`, `m_check.out`, exact fractions): (M) as the first text states it is \"If n_1, n_2 ≥ 2 are even, then for every d = 3·5^j | L: P(v_d new at d, v_d ≡ r mod 2) ≤ 1/256\"; with one cell no cell is odd, and Proposition 4 gives 1281/524288 < 1/256 (Theorem 2 (C) alone would give 2053/524288 > 1/256 there, so Proposition 4 is needed); with k ≥ 2 cells, case (N) gives 2^(−(k−1))/128 ≤ 1/256, with equality of the bound for two cells, and case (C) at most 2^(−(k−1))·3073/524288 ≤ 3073/1048576 < 1/256; these are all the cases of Theorem 2. I did not check what the first text derives from (M), nor whether later texts have overtaken it (nor did the referee, by its report). No other statement, constant or proof step is changed. The entries of this section above are left as they were made after the first report: those of change 3 on the item on e1 and of change 5 on \"My guess\" quote wording that replacements 1 and 2 have now changed, and the item on the first text has one sentence more than its entry shows. Not read by the referee at its second look, in its words (shortened; markup dropped): \"Paragraphs the diff shows as unchanged were not reread.\"; \"No test was rerun.\"; \"The author's new programs and outputs (`after_referee*.py`, `after_referee_check.out`, `roundings.out`, `check_quotes.py`).\"; \"e1's referee's programs, so I cannot say whether its test of layers (6, 2), (2, 6) checked the layer event.\" **The referee has not read these replacements as made.**", ""]
for (label, where, o, n, kind) in log:
    if kind == "add": sub.append("- (" + label + ") *Place:* " + where + ". *Old:* nothing after \"" + o[-60:] + "\". *Added:* \"" + n[len(o) + 1:] + "\"")
    else: sub.append("- (" + label + ") *Place:* " + where + ". *Old:* \"" + o + "\" *New:* \"" + n + "\"")
s = s.rstrip("\n") + "\n" + "\n".join(sub) + "\n"
open("result.md", "w").write(s)
print("replacements and additions made:", len(log), " at", now)
for (label, where, o, n, kind) in log: print("  ", label, "|", where)
