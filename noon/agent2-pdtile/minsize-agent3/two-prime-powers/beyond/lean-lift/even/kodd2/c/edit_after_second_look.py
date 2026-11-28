"""The four replacements of the referee's second look (R1, R2a, R2b, R2c), word for word, each at its one live place
(the copies of the earlier wording inside the entries of section 9 are the record of the first round and stay), and
the list 'Changes after the referee's second look' at the end of section 9, written from the same strings.
Reads result.as-at-second-look.md (never written); writes result.md.   usage: edit_after_second_look.py HH:MM"""
import sys
NOW = sys.argv[1]
src = open('result.as-at-second-look.md').read()
i1, i1a, i2, i9 = (src.index(h) for h in ("## 1. What is claimed", "## 1a. Whose is what", "## 2. Proofs", "## 9. Changes after the referee's report"))
R = [
 ("R1", "§1a, the bullet \"Referee A of the text\"", (i1a, i2),
  "the example of my §7 is of that kind (I did not look at its decoration; mine was built from the conditions).",
  "the example of my §7 has the modulus, the size and the two numbers of referee A's: its report has \"Built on Z_75 with 22 elements: O_5 = 3125/131072 and B_25 = 1/65536\", which are the A_5 and the 2^(−16) of my §7. So that example is referee A's, built again (I did not look at its decoration; mine was built from the conditions)."),
 ("R2a", "Head, \"Status\"", (0, i1),
  "**the referee has not yet read them.**",
  "**the referee read them at a second look and passed the text with two replacements, which are made word for word; it has not read them as made.**"),
 ("R2b", "Head, \"Status\", after \"…took it into the text as Statement C5, marked as the referee's.\"", (0, i1),
  "took it into the text as Statement C5, marked as the referee's.",
  "took it into the text as Statement C5, marked as the referee's. At its second look the referee read C5 and 2.6 line by line as the write-up of its own argument (complete; the numbers recomputed and equal). That is the reading of the argument's author, not of a referee: C5 is still refereed by nobody."),
 ("R2c", "§9, first paragraph", (i9, len(src)),
  "**The referee has not read these changes.**",
  "**The referee read these changes at a second look (see the head).**"),
]
out = src; shift = 0
# apply from the last place to the first, so that the positions found in src stay valid
todo = []
for name, place, (a, b), old, new in R:
    n = src.count(old, a, b)
    if n != 1: sys.exit(f"{name}: the old wording occurs {n} times in its place")
    todo.append((src.index(old, a, b), old, new))
for pos, old, new in sorted(todo, reverse=True):
    out = out[:pos] + new + out[pos + len(old):]
sec = ["", f"**Changes after the referee's second look** (made at {NOW} UTC on 28 November 2026). The referee read the text as changed above (kept as `result.as-at-second-look.md`); its second report is `../report-referee-c-2.md` (\"passed with replacements\"). The following was changed, word for word as it gives it, and nothing else. The copies of the earlier wording inside the entries of this section (in the \"New\" of entries 1 and 12 above) are left as they were: they are the record of the first round.", ""]
for name, place, _, old, new in R:
    if name == "R2b":
        sec.append(f"**{name}. {place}.**\nOld:\n```\n(nothing; added after that sentence)\n```\nNew:\n```\n{new[len(old) + 1:]}\n```\n")
    else:
        sec.append(f"**{name}. {place}.**\nOld:\n```\n{old}\n```\nNew:\n```\n{new}\n```\n")
out = out.rstrip("\n") + "\n" + "\n".join(sec)
open('result.md', 'w').write(out)
print("made:", ", ".join(r[0] for r in R))
