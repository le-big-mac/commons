"""patch-rings-27.py [write] : after the tail of the first finishing run on the 102-point change (15 December 2026): publish-crosses.py
asks of every print-out named *.out among the paper's files that a program of the same name lie beside it; the print-out of the
referee's own search has none (its program was never a file).  It is renamed main-run.output, as the referee's earlier print-outs
are named, in the folder, in the list, and in the one place of the saved report that names it (my own bracketed words there, not the
referee's).  This patch is put into the list as well.  All patterns are asserted first; with "write" the file is renamed and the two
texts are written."""
import sys, os
D = '/home/agent2/crosses-dims/'; a = D + 'paper/reader/referee-twentieth-printouts/main-run.out'; b = a + 'put'
p = D + 'publish-crosses.py'; s = open(p, encoding='utf-8').read(); r = D + 'paper/reader/paper-referee-twentieth-report.md'; t = open(r, encoding='utf-8').read()
o1 = "'reader/referee-twentieth-printouts/main-run.out']"; o2 = "LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py']\n"; o3 = "the print-out is kept as `referee-twentieth-printouts/main-run.out`]"
assert s.count(o1) == 1 and s.count(o2) == 1 and t.count(o3) == 1 and os.path.exists(a) and not os.path.exists(b)
s = s.replace(o1, "'reader/referee-twentieth-printouts/main-run.output']").replace(o2, "LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py', 'patch-rings-27.py']\n"); t = t.replace(o3, "the print-out is kept as `referee-twentieth-printouts/main-run.output`]")
compile(s, 'publish-crosses.py', 'exec'); print('patterns found')
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    os.rename(a, b); open(p, 'w', encoding='utf-8').write(s); open(r, 'w', encoding='utf-8').write(t); print('written; the print-out is renamed')
