"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-sixth look (reader-32/report-reader-56.md: four changes
required, five things suggested): all go into the part on the node in its words, which the page's program takes
from the saved report (keys-node-8.txt).  In the template:
 (1) the head: its sentence ("follow ... or a table like it"; one faulty number, the 50 degrees) for mine (required);
 (2) the common year's paragraph: after the fifth sheet's sentence, that the two sheets lean opposite ways (required);
 (3) the part's first new paragraph: "follow", and that the counts cannot tell Bianchini's table from one like it
     (required); the day earlier and later goes to the fold in its words (suggested);
 (4) the second: from "Three numbers in the printed table" to its end in the referee's words: one of the three
     faulty numbers is decided by the almanac, a second by two years' medians, the third not (required; I had found
     it while the referee read); the readers had been asked for what breaks a run (required); its sentence on the
     readers stands in the fold with the table's account, as it suggested, after a clause of MINE that leads into it;
 (5) the third: "on the tenth days counted from 1 January" (suggested); for my sentence on which days are meant, the
     referee's four sentences on the two leanings (required); the last sentence shortened to its words (suggested);
 (6) the fold on the table: Bianchini's own rule and the other two roots; the day earlier and later; "on no sheet"
     twice; the table set right; 1501 on the line's mark; the other years rise as well; one cell of November 1502
     that I had seen (all suggested);
 (7) the fold on the fifth sheet: "So, by the sheet's rule, ..." before "Of the other six" (suggested);
 (8) its line under the part's heading.
Figures that the template no longer names are taken out of the page program's list (the program prints them).
Without `write`: drafts and a build into mend-149-draft-out.html.  Kept on `write`: page-template.before-fifty-sixth.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-sixth.py.
usage: mend_149.py [write]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-sixth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-sixth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-8.txt', encoding='utf-8').read(); K7 = io.open(D + 'keys-node-7.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "@@ndhead2@@ Its places are those of Giovanni Bianchini's table of the node's mean motion: of @@nt1days@@ days read, @@ntmin@@ lie within 2 minutes of that table's place once three faulty numbers of the table's printing of 1495 are set right, and the almanac does not share them. It is told under", '@@ndhead2@@ @@nthead@@ It is told under')
t = swap(t, '@@ndp3@@ @@ndr2@@</p>', '@@ndp3@@ @@ndr2@@ @@ntq4a@@</p>')
t = swap(t, '<p>The numbers themselves are those of Giovanni Bianchini\'s table of the node\'s mean motion (his are the tables of the part <a href="#tables">Whose tables</a>). ', '<p>@@ntq3@@ ')
t = swap(t, ' (@@nt1pc@@ in a hundred); the same column set a day earlier has @@nt1early@@ of @@nt1shdays@@ there, and set a day later @@nt1late@@. By the same rule,', ' (@@nt1pc@@ in a hundred). By the same rule,')
t = swap(t, "Three numbers in the printed table of years break the run of their column: 29 seconds where the run asks 59, 50 degrees where it asks 54, 26 seconds where it asks 36. Both readers noted them without being asked. Four years take one of them (1485, 1490, 1494 and 1505), and @@ntmissf@@ of the @@ntmiss@@ days that miss lie in those years. With the three set to what the run asks, @@ntmin@@ of the @@nt1days@@ days are within 2 minutes (@@ntmpc@@ in a hundred), all of 1490 among them, which by the printed 50 would stand four degrees off. So the almanac does not share the print's three faults: whoever reckoned it had those numbers right, or did not use those rows.</p>", '@@ntq1@@</p>')
t = swap(t, 'and on the days on which the fours arrive the printed place stands @@nt2below@@', 'and @@ntq8a@@ the printed place stands @@nt2below@@')
t = swap(t, "The days meant are the reckoned days of the reading told above, by 31 December and the 1st of March: each is the day before a ten-day stretch's first step. ", '@@ntq4b@@ ')
t = swap(t, "On the four odd years the sheet's line did not come, and by its rule I give their figures only (in the fold): I had picked them out on months already read, as standing higher against the table than the rest, and in fresh months two of them did so again and two did not.</p>", '@@ntq9@@</p>')
t = swap(t, "the node's place is the circle less that motion. The measure is the printed minutes less the table's place, taken on the days on which the fours arrive.", "the node's place is the circle less that motion. @@ntq6@@ The measure is the printed minutes less the table's place, taken @@ntq8a@@.")
t = swap(t, 'came @@ntsc1@@. Its median is @@nt1med@@', 'came @@ntsc1@@. @@ntq5@@ Its median is @@nt1med@@')
t = swap(t, 'so its rule gave no reading. With the three faulty numbers set right they are @@ntmw@@ wide and the median is @@ntmmed@@. Looking then year by year at those months:', 'so its rule gave no reading. Three numbers of the table of years are faulty, as told above. @@ntq1r@@ With the three set right the middle nine tenths are @@ntmw@@ wide and the median is @@ntmmed@@. @@ntq8b@@ at those months:')
t = swap(t, 'Each gave way to the next free month of its year, and the sheet says so. ', 'Each gave way to the next free month of its year, and the sheet says so. @@ntq7@@ ')
t = swap(t, 'on the @@nt2r1@@ days on which the fours arrive the median is @@nt2med@@', 'on the @@nt2r1@@ tenth days counted from 1 January the median is @@nt2med@@')
t = swap(t, '1482 (@@nt2o82@@) and 1501 (@@nt2o01@@) do not. The later month stands above the earlier in three of the four, as another line asked. ', '1482 (@@nt2o82@@) and 1501 (@@nt2o01@@) do not: @@ntq8d@@. The later month stands above the earlier in three of the four, as another line asked; @@ntq8e@@. ')
t = swap(t, "Looked at afterwards, over all @@ntlmonths@@ months read: on that reading's reckoned days, @@ntl2in@@ of @@ntl2@@ printed places of the 28 years", '@@ntq8c@@ printed places of the 28 years')
t = swap(t, "of the other kind there is none. @@ndr3@@ So, by the sheet's rule, the turn of the year does not tell the two readings apart.", "of the other kind there is none. So, by the sheet's rule, the turn of the year does not tell the two readings apart. @@ndr3@@")
assert 'days on which the fours arrive' not in t[t.index('<p>@@ntq3@@'):t.index('@@ntq9@@')] and 'without being asked' not in t and 'are those of Giovanni' not in t and "does not share the print's three faults" not in t and 'The days meant are' not in t
names = sorted(set(re.findall(r"V\['(nt\w+)'\]", K7 + KEYS))); gone = [k for k in names if '@@%s@@' % k not in t]; print('figures that the template no longer names (taken out of the list): %s' % ', '.join(gone))
KEYS = KEYS.rstrip('\n') + "\nfor _k in (%s): V.pop(_k)          # figures and words of keys-node-7 and of this file that the template no longer names (held in the asserts above)\n" % ', '.join(repr(k) for k in gone)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 149 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_149.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_149.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_149.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_149.draft-make_page.py', D + 'mend-149-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1800:])
