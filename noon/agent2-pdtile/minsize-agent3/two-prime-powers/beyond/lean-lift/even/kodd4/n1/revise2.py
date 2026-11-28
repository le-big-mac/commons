"""revise2.py -- the replacements after the referee's second look.  The old and new words of A to D are read from section 5
of the referee's second report (the lines '- Old: "..."' and '- New: "..."'); each old string must occur exactly as often
as the report says (one place or two places, the second place in section 9), otherwise nothing is written.
usage: revise2.py dry | write"""
import sys, re, time, hashlib
txt = open('result.md').read()
assert hashlib.sha256(txt.encode()).hexdigest() == "cd4f5f6a910c395b6ca4d6e845d4a14e3483c8e67866e7adb5691cde0a56b146", "result.md is not the text of the second look"
assert txt == open('result.as-at-second-look.md').read()
rep = open('../report-referee-n1-2.md').read().split("\n")
items = []; cur = None
for line in rep:
    m = re.match(r'^\*\*([A-D])\. (.*)\*\* \((one place|two places)\)\.', line)
    if m: cur = {"letter": m.group(1), "place": m.group(2) + " (" + m.group(3) + ")", "n": 1 if m.group(3) == "one place" else 2}; items.append(cur); continue
    m = re.match(r'^- (Old|New): "(.*)"$', line)
    if m and cur is not None: cur[m.group(1)] = m.group(2)
assert [it["letter"] for it in items] == ["A", "B", "C", "D"] and all("Old" in it and "New" in it for it in items)
cut = txt.index("\n## 9. Changes after the referee's report")
ok = True
for it in items:
    c = txt.count(it["Old"]); before = txt[:cut].count(it["Old"]); after = txt[cut:].count(it["Old"])
    print(it["letter"], "| places named:", it["n"], "| old string found:", c, "(before section 9: %d, in section 9: %d)" % (before, after), "| new string already there:", txt.count(it["New"]))
    if c != it["n"] or before != 1 or after != it["n"] - 1: ok = False
SENT = "The referee has read the changes in a second look (28 November 2026): all seven made as required, no statement, constant or proof step changed beyond them, Observation 3 (b) and the sentences that leaned on it right as now written; its verdict: pass, with four sentences to replace, which are made; it has not read them as made."
dated = [("E", "the head, the paragraph \"Status after the referee\" (one place)", "; **the referee has not yet read them** (at the time above).", ". **" + SENT + "**"),
         ("F", "§9, its first paragraph, outside the record of the edits (one place)", "**The referee has not read these changes.**", "**" + SENT + "**")]
for letter, place, old, new in dated:
    c = txt.count(old); print(letter, "| old string found:", c)
    if c != 1: ok = False
if not ok: print("STOP: an old string is not found as often as named; nothing written"); sys.exit(1)
if sys.argv[1] != "write": print("dry run: all old strings found as named; nothing written"); sys.exit(0)
s = txt
for it in items: s = s.replace(it["Old"], it["New"])
for letter, place, old, new in dated: s = s.replace(old, new)
now = time.strftime("%H:%M", time.gmtime())
q = lambda t: "> " + t.replace("\n", "\n> ")
sec = ["", "**After the referee's second look** (made on 28 November 2026 at " + now + " UTC by `revise2.py`; the old and new words of A to D are read by the program from section 5 of the referee's second report, `../report-referee-n1-2.md`, and put in each place it names; E and F are the two dated sentences, replaced by the sentence that the coordinator gave; nothing else was changed, and the text as it stood at the second look is kept as `result.as-at-second-look.md`).", ""]
for it in items:
    sec += ["**%s.** Place: %s." % (it["letter"], it["place"]), "", "Old:", "", q(it["Old"]), "", "New:", "", q(it["New"]), ""]
for letter, place, old, new in dated:
    sec += ["**%s.** Place: %s." % (letter, place), "", "Old:", "", q(old), "", "New:", "", q(new), ""]
s = s.rstrip("\n") + "\n" + "\n".join(sec)
open('result.md', 'w').write(s)
print("written at", now, "; replacements:", sum(it["n"] for it in items) + len(dated), "places ; characters", len(s))
