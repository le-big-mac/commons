# Referee j18b, second look: X8 to X12 and the sums of this answer, each asserted; numbers cut from the texts where said.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
t18 = flat("round19/t18/result.final.md"); r10 = flat("rows18/r10/result.final.md"); t15 = flat("fifteen/t15/result.final.md"); j = flat("roundj/j18/result.as-at-second-look.md")
F0 = 48620
# X8: T18's sentence, its sums counted
s = re.search(r"the sums are (\d+), (\d+), (\d+), (\d+), (\d+) in the five heavy structures, at most (\d+) in the middle case, and exactly 168 \+ 254 \+ 26 \+ 8 \+ 96 = (\d+) in the last case, against the (\d+) that the row allows", t18); assert s
sums = [int(x) for x in s.groups()[:7]]; allow = int(s.group(8))
assert 168 + 254 + 26 + 8 + 96 == sums[6] == allow == 552
print("X8: T18's sentence has %d sums (five heavy structures, the middle case, the last case): %s; equal to the %d that the row allows: %d of them" % (len(sums), sums, allow, sum(1 for x in sums if x == allow)))
assert len(sums) == 7 and sum(1 for x in sums if x == allow) == 2
assert 168 + 252 + 26 + 8 + 96 == 550
print("    with 252 for the 254: 550; '550' in T18's final text: %d times; '168 + 252': %d times; 'three cases of Lemma E666 (7)': %d" % (len(re.findall(r"\b550\b", t18)), t18.count("168 + 252"), t18.count("three cases of Lemma E666 (7)")))
print("    in the revised J18 text: 'six cases' %d times; 'seven sums' %d; 'three cases' %d" % (j.count("six cases"), j.count("seven sums"), j.count("three cases")))
# X9, X10
assert max(57582, 57586, 57576) == 57586
m = re.search(r"Theorem R⁺ \((\d+)\): holds as written", r10); assert m and int(m.group(1)) == 8954 and F0 + 8954 == 57574
assert max(57574, 57576) == 57576 and min(57604, 57594, 57586) > 57576
print("X9: max(57582, 57586, 57576) = 57586. X10: R10's Theorem R⁺ has 8954 (cut from R10), 48620 + 8954 = 57574 < 57576; the three first splits above 57576: (6,6,6) 57604, (14,2,2) 57594, (8,6,4) 57586")
# X11, X12
assert F0 + 544 == 49164 and 49164 * 65536 == 12291 * 262144
assert F0 + 8942 == 57562 and 945 == 27 * 35 and 945 % 81 != 0 and max(57556, 57586, 57582, 57586, 57576) == 57586
print("X11: 48620 + 544 = 49164. X12: 57562 on Z_945 = Z_(27·35); the upper end 57586")
# T15's own 1204 in the place of Proposition B′'s 1202
assert "So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204." in t15 and "Lemma S keeps the 1204 that it was given." in t15 and "Lemma B15 (|N(B)| ≤ 1204)" in t15
assert 1204 - 1202 == 2 <= 62 and 2 * 4160 + 544 == 8864 <= 8984 and 4654 + 1238 == 5892
print("T15's Lemma B15 has 1204 (cut), 2 above the 1202 and inside the 62: 2·4160 + 544 = 8864, closed; the case (13,1,1): 4654 + 1238 = 5892")
print("RESULT ref2_sums: every sum asserted")
