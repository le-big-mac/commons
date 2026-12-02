# How many sums has the trade of the row (6,6,6)?  (role J18, last replacements: both referees' change 1.)
# Counted in two sentences of T18, each cut by quotes.py: item (7) of Lemma E666, and the sentence of part 6, item 1.
import json, re
q = json.load(open("quotes.json"))
b = q["E666-7"]["block"]
mo = re.search(r"\(((?:\d+ \+ \d+, )+\d+ \+ \d+) for the five structures\)", b); assert mo
five = [tuple(int(x) for x in t.split(" + ")) for t in mo.group(1).split(", ")]
mid = re.search(r"by \(1\) and Lemma N18 \(d\) \((\d+) \+ (\d+)\)", b); last = re.search(r"by \(1\) and Lemma N18 \(c\) \((\d+) \+ (\d+) = (\d+)\)", b); assert mid and last
sums = [a + c for a, c in five] + [int(mid.group(1)) + int(mid.group(2)), int(last.group(1)) + int(last.group(2))]
assert len(five) == 5 and int(last.group(3)) == sums[-1]
print("Lemma E666 (7), its statement: %d sums: %s for the five structures; %s + %s in the middle range; %s + %s in the last range; that is %s" %
      (len(sums), ", ".join("%d + %d" % t for t in five), mid.group(1), mid.group(2), last.group(1), last.group(2), ", ".join(str(x) for x in sums)))
allow = int(re.search(r"≤ (\d+) for every multiset B with 3-split \(6,6,6\)", b).group(1))
print("    of the %d sums, %d equal the %d that the row allows: the first (under (4,4,4,4,2), where the record lies) and the last" % (len(sums), sum(1 for x in sums if x == allow), allow))
assert len(sums) == 7 and sum(1 for x in sums if x == allow) == 2 and sums[0] == allow and sums[-1] == allow
r = q["T18-item1-whole"]["block"]
mo = re.search(r"the sums are ((?:\d+, )+\d+) in the five heavy structures, at most (\d+) in the middle case, and exactly ([\d+ ]+) = (\d+) in the last case, against the (\d+) that the row allows", r); assert mo
s2 = [int(x) for x in mo.group(1).split(", ")] + [int(mo.group(2)), int(mo.group(4))]
assert s2 == sums and eval(mo.group(3)) == int(mo.group(4))
print("T18's part 6, item 1: the same %d numbers: five “in the five heavy structures”, one “in the middle case”, one “in the last case”" % len(s2))
m = q["T18-remarkM-cases"]["block"]; assert m.startswith("The three cases of Lemma E666 (7) have the sums 552 (attained), at most 384, and at most 552")
print("T18's Remark M: “The three cases of Lemma E666 (7)”: three cases, the first of which has five structures")
c18p = q["T18-C18prime"]["block"]; n252 = int(re.search(r"\|N_7\(B\) \\ F_0\(B\)\| ≤ (\d+), and \d+ is attained", c18p).group(1))
w = sums[:-1] + [int(last.group(1)) + (int(last.group(2)) - 254 + n252)]
print("with Remark C18′'s %d for the 254 in the last sum only, the seven read %s (referee j18a's line at its second look, formed again)" % (n252, ", ".join(str(x) for x in w)))
print("RESULT seven: the trade of the row (6,6,6) has seven sums in three cases; two of the seven leave no room")
