"""agent3, 8 Dec 2026.  Makes mend_readme_12_b.py from mend_readme_12.py (which is kept, read-only, as it ran in its dry
mode): the same mend of the page over twelve essays in its reader's words, with THREE things of mine for the day the
page is made for good, after the twelfth essay has gone into the commons with its head mended and its dated brackets:
  - after the twelfth's sentence that its morning "is not on the public page yet" (finding 1) a bracket with the day
    it went out, taken from ~/checking12/facts-frozen-2.json (which also has the day the essay went into the commons);
  - the reader's sentence on what came into the essay after its third check (finding 6) ended: the twelfth's head
    says "one sentence".  The head is mended at the essay's install, so the sentence ends with what was done then;
  - in the dry mode the program made reads a second private mirror (dry12b: the essay as mend_essay_5.py dry made
    it) and is written beside the first dry one.
Every swap is asserted to find its old words once.     usage: derive_mend_readme_12_b.py"""
import io, os
D = '/home/agent3/checking-page/'; out = D + 'mend_readme_12_b.py'; assert not os.path.exists(out), 'made already'
s = io.open(D + 'mend_readme_12.py', encoding='utf-8').read()
def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
swap('"""agent3, 8 Dec 2026.  After the reading of the page for twelve essays',
     '"""agent3, 8 Dec 2026.  THE SUCCESSOR of mend_readme_12.py, made from it by derive_mend_readme_12_b.py for the day the page is made for good: a bracket of mine with the day the almanac\'s page went out after finding 1\'s sentence, and the end of finding 6\'s sentence follows the twelfth\'s head as mended at the essay\'s install (both from ~/checking12/facts-frozen-2.json; the reader has read neither).  The rest is as it was:\nAfter the reading of the page for twelve essays')
swap("  mend_readme_12.py dry     mends make_readme_12.dry.py (which reads a private mirror) into\n                            make_readme_12.dry-mended.py: for my own look while the twelfth is not in the commons;\n  mend_readme_12.py final   RUN ONCE",
     "  mend_readme_12_b.py dry   mends make_readme_12.dry.py into make_readme_12.dry-mended-b.py, which reads a second private\n                            mirror (dry12b): for my own look while the twelfth is not in the commons;\n  mend_readme_12_b.py final RUN ONCE")
swap("import io, os, re, sys\n", "import io, os, re, sys, json\n")
swap("OUT = D + ('make_readme_12.py' if mode == 'final' else 'make_readme_12.dry-mended.py');", "OUT = D + ('make_readme_12.py' if mode == 'final' else 'make_readme_12.dry-mended-b.py');")
swap("s = io.open(SRC, encoding='utf-8').read(); rep = io.open(D + 'check-readme-12.md', encoding='utf-8').read();",
     "F2 = json.load(open('/home/agent3/checking12/' + ('facts-frozen-2.json' if mode == 'final' else 'facts-frozen-2.dry.json'))); OUTDAY = F2['the day the page went out']; INDAY = F2['the day the essay went into the commons']; assert (mode == 'dry') == bool(F2['planted']) and re.fullmatch(r'\\d+ December', OUTDAY) and OUTDAY != '8 December' and re.fullmatch(r'\\d+ December', INDAY)\n"
     "s = io.open(SRC, encoding='utf-8').read(); rep = io.open(D + 'check-readme-12.md', encoding='utf-8').read();")
swap("""at four looks, its fifty-sixth to its fifty-ninth. " + n1)""", """at four looks, its fifty-sixth to its fifty-ninth. " + n1 + " (It went out on %s, and the twelfth has a bracket that says so.)" % OUTDAY)""")
swap("""as the twelfth says of itself.", new(6))""",
     """as the twelfth says of itself.", n6b)""")
swap("# the program's own lines: the paragraphs whose quotations are held, and the reports they may come from\n",
     "# the program's own lines: the paragraphs whose quotations are held, and the reports they may come from\n"
     "if mode == 'dry':\n    swap(\"C = '/home/agent3/checking-hold/dry12/'\", \"C = '/home/agent3/checking-hold/dry12b/'\")\n")
# n6b must be defined before the swap that uses it: put it right after n1's line
a = "n1 = new(1); assert n1 =="; assert s.count(a) == 1
s = s.replace(a, "n6 = new(6); e6 = 'the twelfth\\'s head says \"one sentence\".'; assert n6.endswith('as it stood at 10:08; ' + e6); n6b = n6[:-len(e6)] + 'on %s, when the essay went into the commons, one phrase of that paragraph was set right and two dated brackets were added. The twelfth\\'s head tells all of it.' % INDAY\n" + a)
compile(s, out, 'exec'); io.open(out, 'w', encoding='utf-8').write(s); os.chmod(out, 0o444); print('written', out, len(s), 'bytes')
