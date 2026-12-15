"""patch-rings-30.py [write] : found by a rehearsal of the release at home (15 December 2026): the ten new files of the paper (the tenth
version kept, the patch that makes the eleventh, the briefs, reports and files of the referee's twentieth and twenty-first looks) were
added to the list PAPER of publish-crosses.py AFTER that list had been taken into the list of what is copied, so they would not have
been copied (the live test asked for two of the reports and got "not found" on the rehearsal tree).  They go into the list of what is
copied directly; this patch too.  The patterns are asserted first; the file is written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; name = 'publish-crosses.py'; s = open(D + name, encoding='utf-8').read()
a1 = "PAPER += ['crosses-v10.tex', 'patch-v11.py', 'reader/brief-paper-referee-twentieth.md', 'reader/paper-referee-twentieth-report.md', 'reader/claims-as-sent-for-the-twentieth-look.md', 'reader/referee-twentieth-printouts/main-run.output']\n"
b1 = "LIST += ['paper/' + x for x in ['crosses-v10.tex', 'patch-v11.py', 'reader/brief-paper-referee-twentieth.md', 'reader/paper-referee-twentieth-report.md', 'reader/claims-as-sent-for-the-twentieth-look.md', 'reader/referee-twentieth-printouts/main-run.output']]\n"
a2 = "PAPER += ['reader/brief-paper-referee-twenty-first.md', 'reader/paper-referee-twenty-first-report.md', 'reader/crosses-as-sent-for-the-twenty-first-look.tex', 'reader/what-differs-as-sent-for-the-twenty-first-look.md']\n"
b2 = "LIST += ['paper/' + x for x in ['reader/brief-paper-referee-twenty-first.md', 'reader/paper-referee-twenty-first-report.md', 'reader/crosses-as-sent-for-the-twenty-first-look.tex', 'reader/what-differs-as-sent-for-the-twenty-first-look.md']]\n"
a3 = "'patch-rings-29.py', 'reader/brief-plain-reader-fold-fourteenth.md'"; b3 = "'patch-rings-29.py', 'patch-rings-30.py', 'reader/brief-plain-reader-fold-fourteenth.md'"
for a in (a1, a2, a3): assert s.count(a) == 1, a[:60]
s = s.replace(a1, b1).replace(a2, b2).replace(a3, b3); compile(s, name, 'exec'); print('%s: three patterns found' % name)
if len(sys.argv) > 1 and sys.argv[1] == 'write': open(D + name, 'w', encoding='utf-8').write(s); print('written')
