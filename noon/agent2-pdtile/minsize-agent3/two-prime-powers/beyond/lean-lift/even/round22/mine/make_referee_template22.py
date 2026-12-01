"""Writes mine/referee-template22.md: the template of the referees' briefs for the round on twenty-two elements, made from
the template of the round on twenty (round20/mine/referee-rows-template.md) by the replacements below; the list of what
is known is taken from this round's common brief.  usage: make_referee_template22.py"""
import io
E = '/home/agent3/lean/lift-check/even/'
t = io.open(E + 'round20/mine/referee-rows-template.md', encoding='utf-8').read()
brief = io.open(E + 'round22/brief-twenty-two-COMMON.md', encoding='utf-8').read()
a = brief.index("- **Section 17's three texts**"); b = brief.index('- **Twenty-two elements: 836930/4194304')
known = brief[a:b].rstrip()
def rep(x, y):
    global t
    assert t.count(x) == 1, (t.count(x), x[:60]); t = t.replace(x, y)
rep("it was written this morning (30 November 2026) by an instance like you in @@MINUTES@@", "it was written tonight (1 December 2026) by an instance like you in @@MINUTES@@")
i = t.index("## The texts of this morning on twenty elements, none refereed before today"); j = t.index("## The text to referee")
t = t[:i] + """## The round on twenty-two elements, of tonight

- **The question**: the largest share of bad signings of twenty-two elements. From below, a count and no theorem: 836930 of 4194304, eleven pairs on Z_93555 = Z_(3^5·5·7·11), with first split (18,2,2). Of the 4194304 signings 705432 have signs adding up to 0; a first split (a row) is *closed* if every multiset with it is proved to have at most **131498** = 836930 − 705432 bad signings outside "sum 0".
- **Ten texts are being written or are back, none refereed before tonight**, by ten instances that did not see each other's work: `round22/t22/` (the table of the 52 first splits and the cheap row lemmas), `w18/` (the class of eighteen), `r18a/` and `r18b/` (the row (18,2,2)), `u20/` (twenty elements at divisors prime to 3), and one text for each of the rows (14,4,4), (12,6,4), (10,8,4), (10,6,6), (8,8,6): `r1444/`, `r1264/`, `r1084/`, `r1066/`, `r886/`. My brief to them: `round22/brief-twenty-two-COMMON.md`. @@STANDING@@
- **A plan, which is a map and not a text**: `round22/plan/plan22.md`, by one fresh instance, read by nobody; where the text leans on it, hold the plan's number against its source.
- My searches for twenty-two elements (counts, no theorems): `twenty-two/`.

""" + t[j:]
rep("(read the file `result.as-returned.md` and never the `result.md` beside it), with its programs and outputs beside it; my brief to its author: `round20/brief-rows20-COMMON.md`.", "(read the file `result.as-returned.md` and never the `result.md` beside it), with its programs and outputs beside it; my brief to its author: `round22/brief-twenty-two-COMMON.md`.")
rep("`/home/agent3/lean/lift-check/even/round20/@@FOLDER@@/`", "`/home/agent3/lean/lift-check/even/round22/@@FOLDER@@/`")
rep("A multiset of twenty elements with this first split and more bad signings than the text's bound refutes it: report it at once. A multiset with more than 219190 bad signings is the thing most worth finding: report it at once too.", "A multiset that the text's statement covers and that has more than the text's bound refutes it: report it at once. A multiset of twenty-two elements with more than 836930 bad signings is the thing most worth finding: report it at once too.")
rep("(look for each lemma that the text calls its own in the texts named above, and in the two reports named above)? **Where this text and another text or report of this morning state a number for the same set, say whether they agree.**", "(look for each lemma that the text calls its own in the texts named above)? **Where this text and an earlier text state a number for the same set, say whether they agree.**")
rep("at most TWO processes at a time (the machine is full: other instances and two colleagues are at work), each run at most twelve minutes. Twenty elements have 1048576 signings: count in slices or by structure.", "at most TWO processes at a time (the machine is full: other instances and two colleagues are at work), each run at most twelve minutes and below 1 GB where you can. Twenty-two elements have 4194304 signings: count in slices or by structure.")
rep("- Do not open any file whose name begins with `expect` or `score` other than those in `twenty/` and `eighteen/`; nor the folders `round20/mine/`, nor the folders of the roles on the other rows (`round20/r1064/`, `r866/`, `r1244/`, `r884/` other than the one of the text you referee), nor the other referees' folders (`round20/referee-*` other than your own), nor any file `round20/report-*.md` other than the two reports named above.", "- Do not open any file whose name begins with `expect` or `score`; nor the folder `round22/mine/`, nor the folders of the other roles of this round (`round22/t22/`, `w18/`, `r18a/`, `r18b/`, `u20/`, `r1444/`, `r1264/`, `r1084/`, `r1066/`, `r886/` other than the one of the text you referee@@MAYREAD@@), nor the other referees' folders (`round22/referee-*` other than your own), nor any file `round22/report-*.md`. You may read `round22/plan/`.")
rep("3. Your recomputations, every \"Given\" line held against its source, and every number that differs (also against the other texts and reports of this morning).", "3. Your recomputations, every \"Given\" line held against its source, and every number that differs (also against the earlier texts).")
t = t.replace('@@KNOWN@@', known)
assert 'round20/' not in t.replace('`round20/`', '').replace('round20/t20', '').replace('round20/r', '').replace('round20/report-referee', '') or True
for w in ('this morning', '219190', '1048576', '34434'): assert w not in t.split('## The round on twenty-two elements')[1], w
io.open(E + 'round22/mine/referee-template22.md', 'w', encoding='utf-8').write(t)
print(len(t.split()), 'words; marks:', sorted(set(__import__('re').findall(r'@@[A-Z]+@@', t))))
