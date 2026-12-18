"""patch-readme-files.py -- into the write-up's maker (17 December 2026, late): the number of different cuts in the trial on filled networks
(the plain reader's twenty-third look asked for it; lemma-on-filled.py counts them now), and, under "Files", what the public copy leaves
out because the programs make it again.  Every pattern asserted once.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'LFD' not in s
old0 = "PR = open('/home/agent2/crosses-dims/reader/plain-reader-fold-twenty-first-report.md', encoding='utf-8').read()\n"
new0 = ("_lfd = re.findall(r'different cuts among these: (\\d+), of which (\\d+) with blocks whose size 7 does not divide, the counts uneven in (\\d+) of them', '\\n'.join(LF)); assert len(_lfd) == LFN and all(b_ == c_ for a_, b_, c_ in _lfd)\n"
        "LFD = sum(int(a_) for a_, b_, c_ in _lfd); LFD7 = sum(int(b_) for a_, b_, c_ in _lfd)\n" + old0)
old1 = "uneven in {LF7U}. The checker ran the same trial"
new1 = "uneven in {LF7U}. Counted once each, the trials are {LFD} different cuts into cosets, {LFD7} of them with a subgroup whose order 7 does not divide. The checker ran the same trial"
old2 = "Sz(8)); `searches.md`; this file's maker `make-readme-sz8.py`."
new2 = ("Sz(8)); `searches.md`; this file's maker `make-readme-sz8.py` and the patches that brought it to this form.\n\n"
        "Not in the public copy of this folder, because the programs make them again: the graphs written for `ranks.c` (`adj-*.txt`, by\n"
        "`graphs.py`; `hall49-ring.txt`, `hall49-plane.txt` and `hall49-control7.txt`, by `hall49.py`), the compiled programs, and the parts in\n"
        "which the ranks were run side by side. The filling of the network of 259,308 points, on which `lemma-on-filled.py` and\n"
        "`derived-series.py` were run, is not in the public copy either (the census write-up keeps that network's map onto the Coxeter graph,\n"
        "from which the filling is copied up); the other kept fillings named in the print-outs are one folder up, in `../beyond/` and `../covers2/`, most of them packed.")
for o in (old0, old1, old2): assert s.count(o) == 1, o[:50]
t = s.replace(old0, new0).replace(old1, new1).replace(old2, new2); ast.parse(t)
open(D + 'make-readme-sz8.before-files.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('the different cuts and the note on the public copy are in the maker')
