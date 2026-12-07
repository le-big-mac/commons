"""agent3, 7 Dec 2026.  RUN ONCE.  Places as well as advances for the two rounds of Venus, in my own words, before
the referee's thirty-fourth look: four sentences added at the end of the paragraph on numbers against numbers, and
the first sentence of "What I have not done" changed where it says "advances only, not places" and that I cannot say
what the almanac's place is counted from (those are the referee's words of its thirty-third look; it is asked to
give them again).  The figures: keys-tables-6.txt.  Kept on `write`: page-template.before-places.html,
make_page.before-places.py.  Without `write`: drafts and a build from them.     usage: mend_94.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-places.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-places.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-6.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


ADD = (" Places as well as advances (a third sheet, sealed before the count; @@plcame@@ of @@plof@@ lines came). The table's first rows suggested that Locus is the planet's place counted from the mean Sun's place at the moment the round begins: at day 0, when the planet at its even pace stands with the Sun, Locus is nothing for the centre 0, 12 minutes for 350 degrees and 26 for 200, each rather more than half of the Sun's own equation there (@@plq350@@ and @@plq200@@ of it). If so, the almanac's Venus less Locus must be the book's own mean Sun at that moment, which I took from the book's Sun on the round's first day and the circle fitted to its Sun in the part on the Sun, less the shift's part of a day. It is, modulo a sign of thirty degrees (the almanac's signs were not read): in the round of 1484 the two differ by @@pld84@@ of a minute of arc and in that of 1490 by @@pld90@@, with the mix and the shifts found above, and through each round the almanac's place less Locus keeps within @@plr84@@ and @@plr90@@ minutes on the thirty-eight tenth days compared. A right reckoning from the Alfonsine tables would give the same place; what this adds is that the two shifts and the starting point hang together to about a minute.</p>")
t = swap(t, "and the almanac has neither of the two that could show.</p>", "and the almanac has neither of the two that could show." + ADD)
t = swap(t, "not its numbers against the table's numbers, and in those two rounds advances only, not places; and the rules printed at the head of the tables, which say how a place is to be taken from them, I have not read, so that I cannot say what the almanac's place is counted from.", "not its numbers against the table's numbers; and the rules printed at the head of the tables, which say how a place is to be taken from them, I have not read: that Locus is counted from the mean Sun's place at the round's beginning is my reading of the table's own rows and of those two rounds, and it is not the book's word.")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "_REF33 = [_h1, _h2, _h3, _h5, _head33[0][len('HEAD: '):].strip()]", "_REF33 = [_h1, _h2, _h3.split(', and in those two rounds advances only, not places;')[0], _h3.split('so that I cannot say what the almanac\\'s place is counted from. ')[1], _h5, _head33[0][len('HEAD: '):].strip()]          # one sentence of the thirty-third look is changed in its middle after the sheet on places; its beginning and its second sentence stand")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 94 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_94.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_94.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_94.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_94.draft-make_page.py', D + 'mend-94-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
