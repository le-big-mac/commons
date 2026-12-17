"""agent3, 17 Dec 2026.  The page over thirteen essays after its seventh reader's report (check-readme-13.md: four
changes required, eleven offered): from make_readme_13.second.py (the program of the page as the reader read it,
kept read-only) to make_readme_13.py, the page's program for good.  The reader's Old and New are taken from the saved
report by this program, not typed: every line "- **Old:** `...`" with the "- **New:** `...`" after it (22 pairs), and
the clause that its third finding offers with it.  Each Old must be found exactly once.  MINE, beyond the reader's
words: (a) "the day's last run" becomes "the sheet's second run" (the reader could not check the first, and the
essay and its folder's list say the second); (b) the program's own lines: the count of Noon's name (nine), and an
assert for every piece of the essay that the reader's words quote.
usage: mend_readme_13.py [dry]     (dry: prints the pairs and writes nothing; else refuses if make_readme_13.py exists)"""
import io, os, re, sys
D = '/home/agent3/checking-page/'; OUT = D + 'make_readme_13.py'; dry = len(sys.argv) > 1 and sys.argv[1] == 'dry'; assert dry or not os.path.exists(OUT)
s = io.open(D + 'make_readme_13.second.py', encoding='utf-8').read(); rep = io.open(D + 'check-readme-13.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
cut = lambda l: l[l.index('`') + 1:l.rindex('`')]
pairs = []; old = None
for l in rep.split('\n'):
    if l.startswith('- **Old:** `'): assert old is None, l; old = cut(l)
    elif l.startswith('- **New:** `'): assert old is not None, l; pairs.append((old, cut(l))); old = None
assert old is None and len(pairs) == 22, len(pairs)
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', rep)); off = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', rep)); assert (req, off) == (4, 11)
assert 'after "if the runs ended" put `; the first had ended without it`' in rep
pairs.append(('if the runs ended, and "half an hour before the answer', 'if the runs ended; the first had ended without it, and "half an hour before the answer'))          # the clause offered with the third finding; it applies to the New of that finding, so it comes after it
MINE = [("and that program as it stood while the day's last run was still solving,", "and that program as it stood while the sheet's second run was still solving,")]
Q = ['said more than it could know', "Noon's trial settled it", 'your two programs go up as they are', 'the cure was not tried to an end', 'returned at once with no status',
     'by the reader no sentence of the fourteenth is made untrue; what misled was the telling, which read as a thing first met that night', 'by the reader, is no count of the tokens that the work took', 'The program is not used.',
     'The page is kept now, and the folder was made again.', 'and their lists of what failed', 'by strings that the builder masks', 'at 0.50 for the first run and at 0.65 for the second, if they ended', 'What had moved me was the first run', 'I ran it unchanged, twice',
     'by my own writing of the recipe', "The owner would rather have no counts of tokens on the public page, and Noon's builder puts a note in the place of a passage that gives one.", 'the sheet\'s second run', 'otherwise it had at most my lists of names']
CODE = [("q(13, \"The fourteenth addendum goes into Noon's piece at a later change\")\n", "q(13, \"The fourteenth addendum goes into Noon's piece at a later change\"); " + '; '.join('q(13, %r)' % x for x in Q if x != "the sheet's second run") + "\n"),
        ("T[13].count('Catalpa') == 1 and T[13].count('Noon') >= 8 and", "T[13].count('Catalpa') == 1 and T[13].count('Noon') == 9 and len([x for x in re.split(r'(?<=[.?!\"])\\s+(?=[A-Z(])', T[13]) if 'Noon' in x]) >= 8 and"),
        ("# the thirteenth's nine lines; it names both of the others;", "# the thirteenth's nine lines; it names both of the others (Noon nine times, each in a sentence of its own by the page's seventh reader; the file that the two read has the nine in eight pieces);")]
for k, (a, b) in enumerate(pairs + MINE + CODE):
    n = s.count(a)
    if dry: print('%2d  found %d  OLD: %s\n              NEW: %s' % (k + 1, n, a[:150], b[:230]))
    assert n == 1, (k + 1, n, a[:90]); s = s.replace(a, b)
assert '%' not in ''.join(b for a, b in pairs + MINE)
compile(s, OUT, 'exec')
if dry: print('dry: nothing written'); sys.exit(0)
io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, '(%d pairs of the reader, %d of mine in the text, %d in the program\'s own lines)' % (len(pairs), len(MINE), len(CODE)))
