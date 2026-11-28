# edit_after_second_look.py -- makes result.md from result.as-at-second-look.md: the two replacements of the referee's second
# look (old and new words read from its report), the sentence on the second look in place of the two sentences that were out
# of date, and a dated sub-list at the end of the last section.  Stops if an old string is not where the report says.
import re, subprocess, hashlib, sys
base = open('result.as-at-second-look.md').read()
assert hashlib.sha256(base.encode()).hexdigest() == "b8734126d0537ebacca99bfd8c055bbee7074292af926d817e5a97fe80599dc1"
rep = open('../report-referee-u-2.md').read()
olds = re.findall(r'^- \*\*Old:\*\* "(.*)"\s*$', rep, flags=re.M); news = re.findall(r'^- \*\*New:\*\* "(.*)"\s*$', rep, flags=re.M)
assert len(olds) == 2 and len(news) == 2
(old1, old2), (new1, new2) = olds, news
assert old1.startswith("the accounting of (b), cut after P,") and old2.startswith("U5, U6, U6′ (the graph checks)")
second = "The referee has read the changes in a second look (28 November 2026): all seven made, nothing beyond them in a statement or a constant; its own recount agrees with the new count of the orders; its verdict: pass, with two sentences to replace, which are made; it has not read them as made."
stat_head = "The referee has not yet read the changes."
stat_9 = "The referee has not yet read any of it."
s = base
i9 = s.index("## 9. Changes after the referee's report")
def places(t): return [m.start() for m in re.finditer(re.escape(t), s)]
def line_of(p): return s[s.rfind("\n", 0, p) + 1: s.find("\n", p)]
# 1: in 2.8 (e) and in the "New" block of item 11 of section 9
p = places(old1); assert len(p) == 2 and p[0] < i9 < p[1], "old string 1 is not where the report says"
assert line_of(p[0]).startswith("*(e)* Induction on P as in (c).")
l11 = line_of(p[1]); assert l11.startswith("11. **Referee's change 2; §2.8 (e), first sentence.**")
assert s.rfind("New: “", 0, p[1]) > s.rfind("Old: “", 0, p[1]) > s.rfind("\n", 0, p[1]), "in item 11 the words are not in the New block"
# 2: in section 5, the paragraph "What I add"
q = places(old2); assert len(q) == 1 and q[0] < i9 and line_of(q[0]).startswith("What I add, from the statements of role S's text"), "old string 2 is not where the report says"
# 3, 4: the two sentences out of date
h = places(stat_head); assert len(h) == 1 and h[0] < s.index("## 1. What is claimed") and line_of(h[0]).startswith("**Refereed.**")
n = places(stat_9); assert len(n) == 1 and n[0] > i9 and line_of(n[0]).startswith("The referee's report is `../report-referee-u.md`")
assert s.count(new1) == 0 and s.count(new2) == 0 and s.count(second) == 0
s = s.replace(old1, new1).replace(old2, new2).replace(stat_head, second).replace(stat_9, second)
assert s.count(new1) == 2 and s.count(new2) == 1 and s.count(second) == 2 and s.count(old1) == 0 and s.count(old2) == 0
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
sub = ["", "**After the referee's second look** (its report: `../report-referee-u-2.md`; these replacements were made at %s UTC on 28 November 2026, by the machine's clock, with `edit_after_second_look.py`, from the strings of that report and of the coordinator's message; nothing else is changed; the referee has not read them as made)." % now, "",
       "1. **§2.8 (e), and the \"New\" block of item 11 above, which repeats it (the referee's second look, its section 3).** Old: “%s” New: “%s”" % (old1, new1),
       "2. **§5, the paragraph \"What I add\" (the referee's second look, its section 5).** Old: “%s” New: “%s”" % (old2, new2),
       "3. **Head, the paragraph \"Refereed\" (a sentence out of date).** Old: “%s” New: “%s”" % (stat_head, second),
       "4. **§9, its first paragraph (a sentence out of date).** Old: “%s” New: “%s”" % (stat_9, second)]
s = s.rstrip("\n") + "\n" + "\n".join(sub) + "\n"
open('result.md', 'w').write(s)
# what differs from the copy at the second look, line by line
a = base.split("\n"); b = s.split("\n")
changed = [i + 1 for i in range(len(a)) if i < len(b) and a[i] != b[i]]
print("written at", now, "; lines of the copy at the second look:", len(a) - 1, "; lines changed in place:", changed, "; lines added at the end:", len(b) - len(a))
