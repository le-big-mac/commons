# Check (c): the shared words by their definitions as they stand, and check (d): which text names which text of the round.
import re, sys

EVEN = "/home/agent3/lean/lift-check/even/"
ROUND = ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]
SEVEN = ["t22", "r18a", "r1444", "r1264", "r1084", "r1066", "r886"]
MAIN = {"t22": "12", "r18a": "12", "r1444": "7", "r1264": "5", "r1084": "5", "r1066": "6", "r886": "6"}
OTHER = {"T20": "round20/t20", "R16a": "round20/r16a", "N22": "round23/n22"}


def load(path):
    return open(EVEN + path + "/result.final.md", encoding="utf-8").read()


def flat(s):
    return re.sub(r"\s+", " ", s)


def around(t, k, before=0, after=420):
    return t[max(0, k - before):k + after]


print("=== (c) the 3-split: the first place that defines it (the words 'the sizes of' near '3-split' or 'first split')")
texts = {r: flat(load("round22/" + r)) for r in ROUND}
for name, p in OTHER.items():
    texts[name] = flat(load(p))
for name in SEVEN + list(OTHER):
    t = texts[name]
    m = re.search(r"(3-split|first split)[^.;]{0,80}\((the )?sizes", t)
    if m:
        print("  %s: …%s…" % (name, around(t, m.start(), 60, 380)))
    else:
        k = t.find("Setting and words")
        m2 = re.search(r"3-split", t[k:])
        if m2 is None:
            print("  %s: no definition by 'the sizes of'; no '3-split' after 'Setting and words' (%d hits of '3-split' or 'first split' in the text)" % (name, len(re.findall(r"3-split|first split", t))))
            continue
        print("  %s: no definition by 'the sizes of'; first '3-split' after 'Setting and words': …%s…" % (name, around(t, k + m2.start(), 120, 200)))
print()
print("=== (c) 'closed', 'F_0', N' , 'bad': the defining phrases")
pats = {"closed": r"\*closed\*[^.]{0,200}", "F_0": r"F_0\(A\)[^;.]{0,80}", "N'": r"N′\(A\) = N\(A\) \\ F_0\(A\)", "131498": r"131498 = 836930 − 705432"}
for name in SEVEN:
    t = texts[name]
    out = []
    for key, p in pats.items():
        m = re.search(p, t)
        out.append("%s: %s" % (key, ("“" + m.group(0)[:170] + "”") if m else "—"))
    print("  %s: %s" % (name, " | ".join(out)))
print()
print("=== (c) 'heavy': count of the stem, and the defining place")
for name in SEVEN + ["N22", "T20", "R16a"]:
    t = texts[name]
    c = len(re.findall(r"heavy", t))
    m = re.search(r"\*\*heavy\*\*[^.]{0,330}|is \*heavy\*[^.]{0,330}|\*heavy\*[^.]{0,330}", t)
    print("  %s: 'heavy' %d times; %s" % (name, c, ("“" + m.group(0)[:420] + "”") if m else "no starred definition"))
print()

# ---------- (d) names of the roles of the round in each final text
STEMS = ["T22", "R18a", "R18b", "W18", "U20", "R1444", "R1264", "R1084", "R1066", "R886"]
KIND = r"(Lemma|Lemmas|Theorem|Remark|Remarks|Statement|Hypothesis|Fact|Proposition|Corollary|and|,)\s+$"
print("=== (d) the stems of the ten roles in each of the ten final texts: all hits / hits that are not the name of a statement")
print("       (a hit is 'the name of a statement' if the word before it is Lemma, Theorem, Remark, Statement, Fact, Proposition or Corollary,")
print("        or if it stands in a list after such a word; a role's own stem is not counted in its own text)")
tab = {}
for r in ROUND:
    t = texts[r]
    row = []
    for s in STEMS:
        if s.lower() == r:
            row.append("own")
            continue
        hits = [m.start() for m in re.finditer(re.escape(s) + r"(?![0-9a-z])", t)]
        role_hits = []
        for k in hits:
            pre = t[max(0, k - 14):k]
            if re.search(r"(Lemma|Lemmas|Theorem|Remark|Remarks|Statement|Hypothesis|Fact|Proposition|Corollary)\s+$", pre):
                continue
            role_hits.append(k)
        tab[(r, s)] = role_hits
        row.append("%d/%d" % (len(hits), len(role_hits)))
    print("  %-6s " % r + "  ".join("%s:%s" % (s, v) for s, v in zip(STEMS, row)))
print()
print("=== (d) the 'Given' lines of the NUMBERED statements of the seven texts: every hit of a role's stem that is not a statement's name, with its place")
for r in SEVEN:
    raw = load("round22/" + r).split("\n")
    found = False
    for l in raw:
        m0 = re.match(r"\*\*(\d+[′⁺]?)\. ([^*]*?)\*\*", l)
        if not m0:
            continue
        gs = re.findall(r"\*Given[^*]*?: (.*?)\*(?!\*)", l)
        for g in gs:
            for s in STEMS:
                if s.lower() == r:
                    continue
                for m in re.finditer(re.escape(s) + r"(?![0-9a-z])", g):
                    pre = g[max(0, m.start() - 14):m.start()]
                    if re.search(r"(Lemma|Lemmas|Theorem|Remark|Remarks|Statement|Hypothesis|Fact|Proposition|Corollary)\s+$", pre):
                        continue
                    found = True
                    print("  %s, statement %s (%s; the main statement is %s): …%s…" % (r, m0.group(1), m0.group(2)[:40], MAIN[r],
                                                                                 g[max(0, m.start() - 110):m.start() + 130]))
    if not found:
        print("  %s: none" % r)
print()
print("=== (d) every hit of a role's stem that is not a statement's name, in the seven texts, by the part of the text (## heading) it stands in")
for r in SEVEN:
    raw = load("round22/" + r).split("\n")
    part = "head"
    cnt = {}
    for l in raw:
        if l.startswith("## "):
            part = l[3:12]
        for s in STEMS:
            if s.lower() == r:
                continue
            for m in re.finditer(re.escape(s) + r"(?![0-9a-z])", l):
                pre = l[max(0, m.start() - 14):m.start()]
                if re.search(r"(Lemma|Lemmas|Theorem|Remark|Remarks|Statement|Hypothesis|Fact|Proposition|Corollary)\s+$", pre):
                    continue
                cnt[(s, part)] = cnt.get((s, part), 0) + 1
    print("  %s: %s" % (r, ", ".join("%s in '%s': %d" % (s, p, c) for (s, p), c in sorted(cnt.items())) or "none"))
print()
print("=== the stems β(18), β(20), b(18), b(20), 57604, 219190, 8984, 34434 in the six row texts (is a JOINED value taken?)")
for r in ["r18a", "r1444", "r1264", "r1084", "r1066", "r886", "r18b", "w18", "u20"]:
    t = texts[r]
    out = []
    for s in ["β(18)", "β(20)", "b(18)", "b(20)", "57604", "219190", "8984", "34434", "14401/65536", "109595/524288"]:
        ks = [m.start() for m in re.finditer(re.escape(s), t)]
        if ks:
            out.append("%s: %d (first: …%s…)" % (s, len(ks), t[max(0, ks[0] - 90):ks[0] + 110]))
    print("  %s: %s" % (r, "; ".join(out) or "none of the ten stems"))
print("words22.py: done")

print()
print("=== (d) the same hits, by the NUMBERED statement in whose line they stand (anywhere in the line, not only in its 'Given')")
for r in SEVEN:
    raw = load("round22/" + r).split("\n")
    out = []
    for l in raw:
        m0 = re.match(r"\*\*(\d+[′⁺]?)\. ([^*]*?)\*\*", l)
        if not m0:
            continue
        c = {}
        for s in STEMS:
            if s.lower() == r:
                continue
            for m in re.finditer(re.escape(s) + r"(?![0-9a-z])", l):
                pre = l[max(0, m.start() - 14):m.start()]
                if re.search(r"(Lemma|Lemmas|Theorem|Remark|Remarks|Statement|Hypothesis|Fact|Proposition|Corollary)\s+$", pre):
                    continue
                c[s] = c.get(s, 0) + 1
        if c:
            out.append("statement %s (%s): %s" % (m0.group(1), m0.group(2)[:34].strip(), c))
    print("  %s (main statement %s): %s" % (r, MAIN[r], "; ".join(out) or "none"))

print()
print("=== N22's numbers by heavy list, as N22's final text has them and as the row texts take them")
n22raw = open(EVEN + "round23/n22/result.final.md", encoding="utf-8").read().split("\n")
bline = next(l for l in n22raw if l.startswith("- (b) if B is heavy, one full group at level i of 5"))
k = bline.index("So |N′(B)| is at most")
seg = bline[k:bline.index("(7128 in place of 7144", k)]
nums_n22 = [int(x) for x in re.findall(r"= (\d{4})", seg)]
lists_n22 = re.findall(r"\((\d+(?:,\d+){4})\)", seg)
print("   N22 (b):", list(zip(lists_n22, nums_n22)))
assert len(nums_n22) == 10 and len(lists_n22) == 10
t1444 = texts["r1444"]
k = t1444.index("**Lemma N22 (b), (c)**: |N′(B)| ≤ ")
seg2 = t1444[k:t1444.index("Each as it stands there", k)]
nums_r = [int(x) for x in re.findall(r"(?<![\d,(])(\d{4})(?![\d)])", seg2.split("for B heavy with the lists")[0])]
lists_r = re.findall(r"\((\d+(?:,\d+){4})\)", seg2.split("for B heavy with the lists")[1])
print("   R1444's 'Given':", list(zip(lists_r, nums_r)))
assert dict(zip(lists_r, nums_r)) == dict(zip(lists_n22, nums_n22)), "R1444's numbers by list differ from N22's"
assert "|N′(B)| ≤ 7998 if B is not heavy" in seg2 and any("(c) if B is not heavy, |N′(B)| ≤ 7998" in l for l in n22raw)
k = texts["r18a"].index("is **heavy** (N22's word)")
lists_18a = re.findall(r"\((\d+(?:,\d+){4})\)", texts["r18a"][k:k + 400])
print("   R18a's ten heavy lists:", lists_18a)
assert set(lists_18a) == set(lists_n22) and len(lists_18a) == 10
assert "the nine other heavy numbers, the largest 7714" in texts["r18a"] and sorted(nums_n22)[-2] == 7714 and max(nums_n22) == 8206
assert "where N22 has 7242 and 7144" in texts["r1066"] and dict(zip(lists_n22, nums_n22))["12,4,2,2,2"] == 7242 and dict(zip(lists_n22, nums_n22))["14,2,2,2,2"] == 7144
assert any("on a modulus prime to 11 every multiset has |N′(B)| ≤ 8204" in l for l in n22raw)
print("   ASSERTED: R1444's ten numbers by list are N22's; R18a's ten heavy lists are N22's ten; 7714 is the largest of the nine others; R1066's 7242 and 7144 are N22's;")
print("             7998 for the multisets that are not heavy and 8204 on a modulus prime to 11 stand in N22's Lemma N22 (c) and (e)")

# ---------- check (d), as worded after the referees' reports (referee j22b's change 1): ASSERTED
import json as _json
print()
print("=== (d) asserted: (1) no '*Given:*' stretch in the head line of a numbered statement of the seven texts names another text of the round;")
print("                  (2) none of the seven items taken (the quoted blocks) names one; (3) items and statements that are NOT taken do")
_Q = _json.load(open("quotes.json", encoding="utf-8"))
def role_hits(s, own):
    out = []
    for st in STEMS:
        if st.lower() == own:
            continue
        for m in re.finditer(re.escape(st) + r"(?![0-9a-z])", s):
            pre = s[max(0, m.start() - 14):m.start()]
            if re.search(r"(Lemma|Lemmas|Theorem|Remark|Remarks|Statement|Hypothesis|Fact|Proposition|Corollary)\s+$", pre):
                continue
            out.append((st, s[max(0, m.start() - 60):m.start() + 60]))
    return out
n1 = 0
for r in SEVEN:
    for l in load("round22/" + r).split("\n"):
        if re.match(r"\*\*(\d+[′⁺]?)\. ", l):
            for g in re.findall(r"\*Given[^*]*?: (.*?)\*(?!\*)", l):
                n1 += len(role_hits(g, r))
assert n1 == 0
ITEMS = {"t22": "t22_thm", "r18a": "r18a_thm", "r1444": "r1444_thm", "r1264": "r1264_thm", "r1084": "r1084_thm", "r1066": "r1066_thm", "r886": "r886_thm"}
for r, k in ITEMS.items():
    h = role_hits(_Q[k]["text"], r)
    assert not h, (r, h)
    assert "another role" not in _Q[k]["text"] and "role U20" not in _Q[k]["text"], r
print("   (1) hits: %d; (2) hits in the seven items taken: 0 (also no 'another role', no 'role U20' in them)" % n1)
# (3) whole numbered statements (the head line and the lines under it up to the next numbered statement or heading)
print("   (3) every hit of a role's stem (not a statement's name), and of the words 'another role', inside WHOLE numbered statements of the seven texts:")
found3 = {}
for r in SEVEN:
    cur = None
    for l in load("round22/" + r).split("\n"):
        m0 = re.match(r"\*\*(\d+[′⁺]?)\. ([^*]*?)\*\*", l)
        if m0:
            cur = m0.group(1)
        elif l.startswith("#"):
            cur = None
        if cur is None:
            continue
        hs = role_hits(l, r)
        ar = len(re.findall(r"another role", l))
        if hs or ar:
            found3.setdefault((r, cur), [0, 0])
            found3[(r, cur)][0] += len(hs)
            found3[(r, cur)][1] += ar
for (r, st), (a, b) in sorted(found3.items()):
    print("      %s, statement %s (the item taken is in statement %s): role stems %d, 'another role' %d" % (r, st, MAIN[r], a, b))
assert ("r1066", "6") in found3 and found3[("r1066", "6")][0] >= 1          # Theorem R1066, item (iii): "role U20's (b)"
assert "role U20's (b); not proved here" in _Q["r1066_iii"]["text"]
assert ("r1444", "7") in found3 and found3[("r1444", "7")][1] >= 1          # Theorem R1444, item (iv): "another role"
assert "a hypothesis that another role may supply" in _Q["r1444_iv"]["text"]
assert ("r1066", "14") in found3 and "**Given U20's Statement 8 as returned**" in texts["r1066"]
assert ("r1444", "12") in found3 and ("r18a", "24") in found3
assert all(r not in ("t22", "r1264", "r1084", "r886") for (r, st) in found3)
print("   ASSERTED: Theorem R1066 (statement 6) names the role U20 in its item (iii); Theorem R1444 (statement 7) has 'another role' in its item (iv);")
print("             R1066's statement 14 has 'Given U20's Statement 8 as returned' in bold in its body; R1444's statement 12 and R18a's statement 24 name U20;")
print("             no numbered statement of T22, R1264, R1084, R886 names another text of the round")
cnt = {(r, s): len([1 for st, _ in role_hits(texts[r], r) if st == s]) for r in SEVEN for s in STEMS if s.lower() != r}
print("   the role U20 named outside statements' names: R18a %d, R1444 %d, R1066 %d times; T22 named in R1066: %d; R1084 in T22: %d"
      % (cnt[("r18a", "U20")], cnt[("r1444", "U20")], cnt[("r1066", "U20")], cnt[("r1066", "T22")], cnt[("t22", "R1084")]))
assert (cnt[("r18a", "U20")], cnt[("r1444", "U20")], cnt[("r1066", "U20")], cnt[("r1066", "T22")]) == (17, 14, 13, 1)
assert "U20's Statements 4 and 8" in texts["r18b"]
for s in STEMS:
    if s != "U20":
        assert not re.search(re.escape(s) + r"(?![0-9a-z])", texts["u20"]), s
print("   ASSERTED: R18b names U20's Statements 4 and 8; U20's final text has the stem of no other role of the round")

# ---------- which texts of twenty and of eighteen the six row texts name (referee j22a's changes 3 and 4)
print()
print("=== the stems of the texts of eighteen and of twenty in the six row texts (all hits), and the values for few elements that they take")
OLD = ["T18", "R14a", "R10", "R8", "T20", "R16a", "R16b", "R866", "R884", "R1244", "R1064"]
for r in ["r18a", "r1444", "r1264", "r1084", "r1066", "r886"]:
    t = texts[r]
    print("   %-6s %s" % (r, "  ".join("%s:%d" % (s, len(re.findall(re.escape(s) + r"(?![0-9a-z])", t))) for s in OLD)))
for r, k in [("r1264", "r1264_beta"), ("r1084", "r1084_beta"), ("r1066", "r1066_beta")]:
    print("   %s takes: “%s”" % (r, _Q[k]["text"]))
for r in ["r18a", "r1444", "r886"]:
    t = texts[r]
    print("   %s: 'β(2)' %d times, 'b(2)' %d, 'numbers of bad signings' %d" % (r, t.count("β(2)"), t.count("b(2)"), t.count("numbers of bad signings")))
assert "From R866" in texts["r1264"] and "From R1064" in texts["r1264"] and "From R866" in texts["r1084"] and "From R1064" in texts["r1084"]
assert "From R1064" in texts["r1066"] and "From R866" in texts["r886"]
print("   ASSERTED: the 'Given' of R1264 and of R1084 has 'From R866' and 'From R1064'; that of R1066 'From R1064'; that of R886 'From R866'")
print("words22.py: the additions after the referees' reports done")
