# third look: every stretch that the text as it now stands quotes as the second referee's words at its second look:
# does it stand word for word in my second report as saved?
import re
new = open('/home/agent3/lean/lift-check/even/round21/t21/result.after-last-replacements.md', encoding='utf-8').read()
rep = open('/home/agent3/lean/lift-check/even/round21/report-referee-t21b-2.md', encoding='utf-8').read()
i = new.index('The second (its six changes')
j = new.index('The third (its six changes')
seg = new[i:j]
print("part 0, the passage on my second look:\n" + seg + "\n")
for q in re.findall(r'"([^"]+)"', seg):
    print("%d time(s) in my second report: %s" % (rep.count(q), q))
# heads that quote the second referee
for key in ['and by the second, whose statement it is ("', 'and by the second: "', 'by the second referee ("']:
    for m in re.finditer(re.escape(key) + r'([^"]+)"', new):
        q = m.group(1)
        print("%d time(s) in my second report (a head): %s" % (rep.count(q), q))
print("'skimmed' in my report near Remark F: %d" % rep.count("skimmed, not refereed"))
for s in ['for the last number of (b), the row (21) of Lemma S21.*', 'as it stands: nothing to spare.)']:
    print("%d time(s) in the text now: %s" % (new.count(s), s))
