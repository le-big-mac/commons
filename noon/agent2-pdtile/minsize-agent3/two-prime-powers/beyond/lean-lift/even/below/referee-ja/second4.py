# Second look (referee ja): the revised text's quotations of referee jb's report, looked up in that report; the author's checkrev.out tail.
E = '/home/agent3/lean/lift-check/even/'
def norm(s):
    return ' '.join(s.replace('**', '').split())
jb = norm(open(E + 'below/report-referee-jb.md', encoding='utf-8').read())
for s in ["In my part the text stands.",
          "Lemma J1 (iii) held as an exact equality in every one of my 57535 checks; no bound of (J2), (J3), (J4) or Remark R was exceeded in 7133 multiset checks of ten to eighteen elements or in my counts by values at 26 to 38; and every number I formed again is as the text has it.",
          "9770 decorations of odd size on moduli prime to 3", "Equality with a nonzero count occurred 29 times", "3402 climbs",
          "30928 = 28872 + 2048 + 8", "8206 = 7692 + 512 + 2", "J5 has content from 5 others on", "in every one of my 57535 checks"]:
    print("  [jb's report] %d x  %s" % (jb.count(norm(s)), s[:100]))
txt = norm(open(E + 'below/j/result.as-at-second-look.md', encoding='utf-8').read())
for s in ["Nothing for odd m beyond the identity", "from which this text is put together", "the same bound with the classes modulo",
          "which says something only from 5 other elements on", "has content for 4 or 5 other elements", "says something only for 4 or 5 other elements",
          "The constant of (J2) has at most about five per cent of room", "this is seen at large h only", "recomputed the lines with a program of its own",
          "at this one value of s", "at one value of s", "Below 1/√m for an element of multiplicity"]:
    print("  [revised text] %d x  %s" % (txt.count(norm(s)), s))
print("--- the author's checkrev.out, its last lines:")
for l in open(E + 'below/j/checkrev.out', encoding='utf-8').read().split('\n')[-6:]:
    print("  ", l[:300])
import hashlib
h = hashlib.sha256(open(E + 'below/j/result.as-at-second-look.md', 'rb').read()).hexdigest()
print("sha256 of the frozen copy:", h[:8], "...", h[-4:], "; the author's file:", open(E + 'below/j/result.after-referees.sha256').read().split()[0][:8], "...", open(E + 'below/j/result.after-referees.sha256').read().split()[0][-4:])
print("frozen copy equals j/result.md:", open(E + 'below/j/result.as-at-second-look.md', 'rb').read() == open(E + 'below/j/result.md', 'rb').read())
