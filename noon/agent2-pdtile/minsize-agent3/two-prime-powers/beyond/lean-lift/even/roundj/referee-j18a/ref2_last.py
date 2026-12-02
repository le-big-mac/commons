# second look, referee j18a: small counts
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
T18 = flat("round19/t18/result.final.md"); T18s = flat("round19/t18/result.as-at-second-look.md"); J = flat("roundj/j18/result.as-at-second-look.md")
T12 = flat("twelve/t12/result.final.md")
a = T18.index("- (7) So, with Lemma N18:"); b = T18.index("(Equality 552 = 8 + 544 holds", a); blk = T18[a:b]
sums = re.findall(r"(\d+) \+ (\d+)", blk)
print("Lemma E666 (7): sums of two numbers in the item:", len(sums), [int(x) + int(y) for x, y in sums], "; of them equal to 552:", sum(1 for x, y in sums if int(x) + int(y) == 552))
assert len(sums) == 7
s = "the sums are 552, 544, 548, 546, 550 in the five heavy structures, at most 384 in the middle case, and exactly 168 + 254 + 26 + 8 + 96 = 552 in the last case"
assert s in T18; print("T18's sentence names: five heavy structures + the middle case + the last case =", 5 + 1 + 1, "sums")
print("'six cases' in the revised J18 text:", J.count("six cases"), "; 'seven' near 'cases':", len(re.findall(r"seven (cases|sums)", J)))
print("T18: 'four structures of Lemma N12':", T18.count("four structures of Lemma N12"), "; 'one of the four structures of Lemma N12':", T18.count("one of the four structures of Lemma N12"))
for m in re.finditer("four structures of Lemma N12", T18): print("     …" + T18[m.start() - 170:m.end() + 60])
i = T18s.index("**Lemma L153 (the row (15,3))."); seg = T18s[i:i + 2600]
print("second-look copy of T18, Lemma L153: 'For (b) also:' stands:", "For (b) also:" in seg, "; then:", seg[seg.index("For (b) also:"):seg.index("For (b) also:") + 150] if "For (b) also:" in seg else "")
print("T18 final: 'What follows is as returned.' count:", T18.count("What follows is as returned."), "; in the revised J18 text:", J.count("What follows is as returned"))
print("T18 final: '536 (and 546, and 508) for the 552 of the last case of Lemma E666 (7)':", "536 (and 546, and 508) for the 552 of the last case of Lemma E666 (7)" in T18)
print("T18 final: Remark C18′ '… do not need this remark':", "Lemma N18, Lemma E666 and Theorem M are stated and proved with 254 and do not need this remark." in T18)
# the two brackets of T12's statement
for s in ["(Added after the first referee's report, this sentence in its words:) N_5 = ∅ if 5 has no live level, N_7 = ∅ if 7 has none; without a live level of 5 read 7^l for 7^l·5^(i_1).",
          "(Two things that the proof gives and the statement as returned did not say, by the referee's remark; proved under \"Exactness\" at the end of the proof:) no signing outside F_0 is bad at 7^l alone, so N_7 = {bad at 7^l·5^(i_1)} \\ F_0; and the numbers are exact: |N_5| is 8, 6, 4, 4 for the four structures"]:
    print("T12's statement has:", s[:90], "…:", s in T12)
m = re.search(r"\(e\) sums, products and equal fractions in the (\d+) [^:]*: (\d+) formed again, (\d+) different", J); print("part 2 (e), first line:", m.group(0) if m else None)
