# second look: strings of the old state (and of the slips) searched in the revised text, line breaks taken out
import re, sys
t = re.sub(r"\s+", " ", open("/home/agent3/lean/lift-check/even/below/j/result.as-at-second-look.md", encoding="utf-8").read())
strings = ["from 5 other", "5 other elements on", "4 or 5 other", "second footing", "first footing", "second way", "I do not use", "Nothing else",
           "is a number NP in T24", "NP(m) = ⌊", "0.889700152", "wrong", "corrected", "proved)", "Three of the additions",
           "at r ≤ 24", "33 quoted", "not refereed", "19:41", "the proof of Remark R", "classes modulo 5 have", "ten per cent",
           "311083", "only the signings of sum 0", "did not count any", "No count of", "read by nobody", "NU", "(R4)", "Z(r)",
           "69", "checkrev", "I use no", "is the plan's", "is the planner's", "the step of the plan", "two numbers", "one value of s",
           "five per cent", "5.2", "even and of odd size", "refereed", "at most 3", "three other", "Three ", "four ", "26904", "1950"]
for s in strings:
    hits = [m.start() for m in re.finditer(re.escape(s), t)]
    print("== %r: %d hit(s)" % (s, len(hits)))
    if len(sys.argv) > 1:
        for j in hits[:int(sys.argv[1])]:
            print("     ...%s..." % t[max(0, j - 110): j + len(s) + 130])
