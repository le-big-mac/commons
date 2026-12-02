def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part3.tmpl.md', "**What the named multisets show.**",
    "**A second count** (`recount.py`, mine: for nine of the named multisets, every divisor, all signings with first sign +, by one random integer functional of the vectors of Z[ζ_d] and then the whole vector; no meeting of two halves, no prime; the sets D and their minimal members formed again by a plain loop; asserted equal to the first count in |N′|, |Exc| and |A(A)|):\n\n```\n@@RECOUNT@@\n```\n\n**What the named multisets show.**")
rep('assemble.py', "t3 = open('part3.tmpl.md').read().replace('@@SUMM@@', summ).replace('@@NAMED@@', '\\n'.join(named))",
    "rec = '\\n'.join(l.rstrip() for l in open('recount.out') if 'second count' in l or l.startswith('recount:'))\nassert rec.count('EQUAL') == 9 and 'every one equal' in rec\nt3 = open('part3.tmpl.md').read().replace('@@SUMM@@', summ).replace('@@NAMED@@', '\\n'.join(named)).replace('@@RECOUNT@@', rec)")
rep('part4.md', "Nothing of `round24/plan/`, `shapes/` or `twenty-four/` was opened.", "Nothing of `round24/plan/`, `shapes/` or `twenty-four/` was opened. My second count (`recount.py`) shares no routine with `cnt22.py` but the idea of the tensor form of Z[ζ_d], which it builds again.")
print('text patched 12')
rep('checknums.py', "for fn in glob.glob('*.out'):\n    t = open(fn).read()\n    if fn.startswith('o15')", "for fn in glob.glob('*.out'):\n    if fn.startswith('recount'): continue\n    t = open(fn).read()\n    if fn.startswith('o15')")
print('patched 12b')
rep('assemble.py', "    named.append(line.rstrip())",
    "    line = line.rstrip()\n    if not line.startswith(KEEP): line = re.sub(r': A = \\[[^\\]]*\\] on Z_', ': on Z_', line)\n    named.append(line)")
rep('assemble.py', "named = []\n", "named = []\nKEEP = ('kind 17 beside five equal sums, list (6, 6, 4, 4, 2)', 'kinds 13 and 17', 'minimal divisors 7 and 95', 'minimal divisors 11 and 85', \"U20's twenty elements with |Exc| = 12, and its element 3430\", 'minimal divisors 175 and 143')\n")
rep('part3.tmpl.md', "**The runs** (written by `summ.py` from the output files; no number typed):",
    "**The runs** (written by `summ.py` from the output files; no number typed; one line for each family, with its files, v1 to v4 being the version of the program that made the run; the lines of the single runs are in the files):")
rep('part3.tmpl.md', "fourth version; every line a count over all signings):", "fourth version; every line a count over all signings; the multiset is printed here for six of them, and all are in `named-4.out`):")
print('patched 12c')
rep('part3.tmpl.md', "N22 and U20 held it against the count from the definition; I did not test it again)", "N22 and U20 held it against the count from the definition; I held it against a second count of my own on nine of the named multisets, below)")
print('patched 12d')
