# Searches behind "none", "no text states" and the credits (stems, line breaks taken out), and the differences of one remark.
import re, json
EVEN = "/home/agent3/lean/lift-check/even/"
ROUND = ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]
def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())
T = {r: flat("round22/%s/result.final.md" % r) for r in ROUND}
print("=== is the value stated by one of the ten final texts? stems: 'β(22) = 8', 'β(22) = 4', '418465', 'β(22) is', 'β(22) ≤ 836930', '= β(22)'")
for r in ROUND:
    out = []
    for s in ["β(22) = 8", "β(22) = 4", "418465", "β(22) is", "β(22) ≤ 836930", "= β(22)", "β(22)"]:
        ks = [m.start() for m in re.finditer(re.escape(s), T[r])]
        out.append("%s: %d" % (s, len(ks)))
    print("  %-6s %s" % (r, "; ".join(out)))
    for m in re.finditer(r"β\(22\) = [84]", T[r]):
        print("        …%s…" % T[r][max(0, m.start() - 110):m.start() + 90])
    for m in re.finditer(r"β\(22\) is", T[r]):
        print("        …%s…" % T[r][max(0, m.start() - 110):m.start() + 120])
print()
print("=== T22 on whose the readings of Remark B are (stem 'Remark B' in its part 5)")
t = open(EVEN + "round22/t22/result.final.md", encoding="utf-8").read().split("\n")
part = ""
for l in t:
    if l.startswith("## "):
        part = l[:6]
    if part.startswith("## 5."):
        for m in re.finditer(r"Remark B(?!′)", l):
            print("   …%s…" % l[max(0, m.start() - 260):m.start() + 420])
print()
print("=== R18a, Remark R22'': the clauses of the final text that the copy as returned does not have")
Q = json.load(open("quotes.json", encoding="utf-8"))
ret = flat("round22/r18a/result.as-returned.md")
q = Q["r18a_r22pp"]["text"]
for p in [p.strip() for p in re.split(r"(?<=[.;:])\s+|\s+\(|\)\s*", q) if len(p.strip()) >= 12]:
    if p not in ret:
        print("   not as returned: “%s”" % p[:300])
k = ret.find("Remark R22″ (who can have 131498")
print("   as returned, the head and 'Given': %s" % ret[k - 6:k + 560])
print()
print("=== R18a, part 4 or 5: what the author read of R22'' and who read Remark R22'' (stem 'R22″')")
ra = T["r18a"]
for m in list(re.finditer(r"R22″", ra))[:40]:
    ctx = ra[max(0, m.start() - 130):m.start() + 170]
    if "third" in ctx or "read" in ctx:
        print("   …%s…" % ctx)
print()
print("=== stems of my own sums in the note's section 41 (lines 1374 to 1419 of the note, cut by its two headings) and in the seven finals")
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
a = note.index("\n## 41. ")
b = note.index("\n## 42. ", a)
sec = re.sub(r"\s+", " ", note[a:b])
print("   section 41: %d words" % len(sec.split()))
for s in ["836822", "836928", "836882", "131390", "20548", "61646", "9278", "35538", "Remark B", "as the brief gives", "8984", "34434", "β(18)", "β(20)", "Lemma Z18", "given those", "joined"]:
    hits = [m.start() for m in re.finditer(re.escape(s), sec)]
    print("   %-22s section 41: %d%s" % (s, len(hits), ("  first: …" + sec[max(0, hits[0] - 100):hits[0] + 140] + "…") if hits else ""))
for s in ["836822", "836928"]:
    print("   %-10s %s" % (s, "; ".join("%s: %d" % (r, T[r].count(s)) for r in ROUND)))
print()
print("=== N22 (round23), which all seven take: does it name a text of round22, or a joined value? stems in its final text")
n22 = flat("round23/n22/result.final.md")
for s in ["T22", "R18a", "R18b", "W18", "U20", "R1444", "R1264", "R1084", "R1066", "R886", "round22", "β(18)", "β(20)", "b(18)", "b(20)", "57604", "219190", "14401/65536", "109595/524288"]:
    ks = [m.start() for m in re.finditer(re.escape(s) + r"(?![0-9a-z])", n22)]
    print("   %-14s %d%s" % (s, len(ks), ("   first: …" + n22[max(0, ks[0] - 110):ks[0] + 130] + "…") if ks else ""))

# ---------- after the referees' reports: the 'no hit' clauses of the text ASSERTED (referee j22a: this program asserted nothing)
print()
print("=== asserted after the reports")
for s in ["β(18)", "as the brief gives", "9278", "35538", "Remark 18", "836822"]:
    assert s not in sec, s
print("   (the section has brackets dated 13:56 UTC, 2 December, on twenty-four elements, added after my first search: %d words now; 'joined' stands %d times, each in such a bracket: %s)"
      % (len(sec.split()), sec.count("joined"), all("section 47" in sec[max(0, m.start() - 400):m.start() + 400] for m in re.finditer("joined", sec))))
assert len(re.findall(r"Remark B(?!′)", sec)) == 0 and "Remark B′" in sec
for r in ROUND:
    assert "418465" not in T[r] and "β(22) = 4" not in T[r] and "836822" not in T[r], r
    if r != "t22":
        assert "β(22) = 8" not in T[r] and "β(22) is" not in T[r], r
assert T["t22"].count("β(22) = 8") == 1 and T["t22"].count("β(22) is") == 1
for s in ["T22", "R18a", "R18b", "W18", "U20", "R1444", "R1264", "R1084", "R1066", "R886", "round22", "β(18)", "β(20)", "b(18)", "b(20)", "57604", "14401/65536", "109595/524288"]:
    assert not re.search(re.escape(s) + r"(?![0-9a-z])", n22), s
print("   section 41: no hit of β(18), 'as the brief gives', 9278, 35538, 'Remark 18', 836822; 'Remark B' only as 'Remark B′'")
print("   the ten finals: 418465, 'β(22) = 4', 836822 nowhere; 'β(22) = 8' and 'β(22) is' once each, in T22")
print("   N22: none of the ten role stems, 'round22', β(18), β(20), b(18), b(20), 57604 and the two fractions")
print()
print("=== the joined value for eighteen in the texts of twenty and of eighteen that the seven statements take (stems, all hits)")
for nm, pth in [("T20", "round20/t20"), ("R16a", "round20/r16a"), ("R866", "round20/r866"), ("R1064", "round20/r1064"), ("T18", "round19/t18"),
                ("R14a", "rows18/r14a"), ("R10", "rows18/r10"), ("R8", "rows18/r8")]:
    t = flat(pth + "/result.final.md")
    print("   %-6s %s" % (nm, "  ".join("%s:%d" % (s, len(re.findall(re.escape(s), t))) for s in ["β(18)", "b(18)", "O(18)", "8984", "57604", "14401/65536", "as the brief gives"])))
t20 = flat("round20/t20/result.final.md")
assert "it enters as O(18) = 8984 in the row (18,2) only" in t20 and "21722" not in t20
print("   T20 has: 'it enters as O(18) = 8984 in the row (18,2) only'; the number 21722 does not stand in T20")
print("search22.py: the additions after the referees' reports done")
