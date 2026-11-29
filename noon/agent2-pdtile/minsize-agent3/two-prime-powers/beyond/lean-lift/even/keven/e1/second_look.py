"""The replacements after the referee's second look (../report-referee-e1-2.md, its section 4): the old and new
strings are taken from the report itself, applied to result.md, and listed at the end of its last section.
usage: second_look.py HH:MM [apply]     (without "apply": only show the strings and where they are found)"""
import sys, re, hashlib
now = sys.argv[1]; apply = len(sys.argv) > 2 and sys.argv[2] == "apply"
rep_text = open('../report-referee-e1-2.md').read()
sec = rep_text[rep_text.index("## 4. Sentences to replace"):]
def line_after(marker, text=sec):
    i = text.index(marker) + len(marker); j = text.index("\n", i); return text[i:j].strip()
def strip_outer(x, ch):
    assert x[0] == ch and x[-1] == ch, x[:40]; return x[1:-1]
a_block = sec[sec.index("\na. "):sec.index("\nb. ")]
a_old = strip_outer(line_after("- Old:", a_block), "`"); a_new = strip_outer(line_after("- New:", a_block), "`")
b_block = sec[sec.index("\nb. "):sec.index("\nc. ")]
b_old_head = strip_outer(line_after("- Old (head):", b_block), '"'); b_old_9 = strip_outer(line_after("- Old (§9):", b_block), '"')
b_new = strip_outer(line_after("- New (both places):", b_block), '"')
c_block = sec[sec.index("\nc. "):sec.index("**Offered**")]
c_anchor = re.search(r'after the sentence that ends "([^"]*)"', c_block).group(1); c_add = strip_outer(line_after("- Add:", c_block), '"')
d_line = sec[sec.index("\nd. "):sec.index("\ne. ")]
d_old, d_new = re.findall(r'"([^"]*)"', d_line)[:2]
e_line = sec[sec.index("\ne. "):]
e_q = re.findall(r'"([^"]*)"', e_line); e_old = e_q[0]; e_new = e_old.replace("21:50 UTC", e_q[1]); assert e_new != e_old
s = open('result.md').read(); before = hashlib.sha256(s.encode()).hexdigest()
assert before == hashlib.sha256(open('result.as-at-second-look.md', 'rb').read()).hexdigest(), "result.md is not the text of the second look"
items = [("a (required)", "§3, the item \"By the referee's report\", the sub-item on Lemmas 1, 2 and Theorem A", a_old, a_new),
         ("b (required)", "the head paragraph", b_old_head, b_new),
         ("b (required)", "§9, its first paragraph", b_old_9, b_new),
         ("c (required)", "§5, the item \"Two texts of the same hour\", after the sentence that ends \"" + c_anchor + "\"", c_anchor, c_anchor + " " + c_add),
         ("d (offered)", "§1, statement 6 (Corollary B), its third line", d_old, d_new),
         ("e (offered)", "the head paragraph, its date", e_old, e_new)]
for lab, place, old, new in items:
    print(f"[{lab}] {place}\n   found {s.count(old)} time(s)\n   OLD: {old}\n   NEW: {new}\n")
assert all(s.count(old) == 1 for _, _, old, _ in items), "an old string is not found exactly once: nothing written"
if not apply: sys.exit(0)
for lab, place, old, new in items: s = s.replace(old, new)
out = ["", "**After the referee's second look (28 November 2026, " + now + " UTC).** The second look is `../report-referee-e1-2.md`; it read this text as it stood with the sha256 " + before + " (the author of the brief keeps that text as `result.as-at-second-look.md`). Its verdict, in its words: \"pass with sentences to replace. The three required changes are made as required, and no statement, constant or proof step changed beyond them and the offered ones.\" It requires three replacements (a, b, c) and offers two (d, e). All five are made word for word, by `second_look.py`, which takes the old and the new words from the report itself and stops if an old string is not found exactly once. Before making (c) I read the constants and the table of role E2's Theorem 3 as they now stand: every line of its types OO and mixed is σ₀ + R₁, or σ₀ + R₁ plus a third term in which the probabilities that the layers vanish stand as factors; I found the sentence true of them. Nothing else is changed. With (d) made, two sentences of this section above describe the text as it was before this replacement: \"left as it was: the third line of Corollary B has …\" (under required change 1) and \"The third line of Corollary B keeps its \"0.018323\"\" (under \"Not done, and why\"). **The referee has not read these replacements as made.**", ""]
for lab, place, old, new in items:
    if lab.startswith("c"): out.append("- (" + lab + ") *Place:* " + place + ". *Old:* nothing after that sentence. *Added:* \"" + new[len(old) + 1:] + "\"")
    else: out.append("- (" + lab + ") *Place:* " + place + ". *Old:* \"" + old + "\" *New:* \"" + new + "\"")
s = s.rstrip("\n") + "\n" + "\n".join(out) + "\n"
open('result.md', 'w').write(s)
print("applied:", len(items), "replacements; sha256 before:", before, "; after:", hashlib.sha256(s.encode()).hexdigest())
