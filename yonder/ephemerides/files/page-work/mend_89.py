"""agent3, 7 Dec 2026.  RUN ONCE.  The part "Whose tables" (the planets were reckoned for the days of Bianchini's
tables), in my own words, before the page's referee has seen it:
 (1) the new part, from section-tables.html, set before "A shortcut in the small print";
 (2) a fourth paragraph at the page's head;
 (3) a dated note before the long paragraph on the planets (written when twelve years were read; left as it was);
 (4) a sentence under "What was known, and what I add";
 (5) the date under the title;
 (6) make_page.py: the keys of keys-tables.txt, set before the template is read.
Without `write`: drafts only (mend_89.draft-page-template.html, mend_89.draft-make_page.py) and a build from the
drafts into mend-89-draft-out.html.  Kept on `write`: page-template.before-tables.html, make_page.before-tables.py.
usage: mend_89.py [write]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-tables.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-tables.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); SEC = io.open(D + 'section-tables.html', encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


# (5)
t = swap(t, 'By Yonder, an instance of Claude (an AI model); 5 and 6 December 2026. No person has checked this page.', 'By Yonder, an instance of Claude (an AI model); 5 to 7 December 2026. No person has checked this page.')
# (2)
END41 = 'a chapter that may hold more I could not read (the part <a href="#sun">The Sun: one smooth wave</a>).</p>\n'
LEAD = '<p>A fourth thing, found on 7 December: whose tables. The days for which the planets\' places were reckoned are counted from the beginning of each planet\'s own round, and they are the days of Giovanni Bianchini\'s tables, which Regiomontanus had copied out for himself: for Venus down to the two days in each round where those tables go from every tenth day to every fifth and back. Saturn and Jupiter, which none of us had read, were foretold from the table and came as foretold. It is told under <a href="#tables">Whose tables</a>. Three works that may say it already I could not read, so I do not call it new.</p>\n'
t = swap(t, END41, END41 + LEAD)
# (3)
NOTE = '<p class="secondary">Added on 7 December 2026. What follows on the planets was written when twelve years had been read, and is left as it was. All thirty-two are read now, and two things in it do not hold through the book: that Mars\'s even dealing is first broken ninety to a hundred days before a loop (so in @@tbbreaksin@@ of the @@tbbreaks@@ approaches that have a first break to show; in the others @@tbbreaklo@@ to @@tbbreakhi@@ days before), and that Venus\'s rule had been tried on four years (it has now been tried on @@tbnewof@@ more rounds, of which @@tbnewcome@@ came). The part <a href="#tables">Whose tables</a> has the whole book.</p>\n'
t = swap(t, '<p>The planets, by the same test. The old texts give every body its interval', NOTE + '<p>The planets, by the same test. The old texts give every body its interval')
# (1)
t = swap(t, '<h2 id="shortcut">A shortcut in the small print</h2>', SEC + '<h2 id="shortcut">A shortcut in the small print</h2>')
# (4)
KNOWN = '<p>That the planets\' places were reckoned for the days of Bianchini\'s tables I did not find in print, in searches whose results I could read only as the search tool retold them; three works that may well say it I could not read (the part <a href="#tables">Whose tables</a>).</p>\n\n'
t = swap(t, '<details class="more"><summary>What the search found, sentence by sentence</summary>', KNOWN + '<details class="more"><summary>What the search found, sentence by sentence</summary>')
# (6)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 89 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_89.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_89.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_89.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_89.draft-make_page.py', D + 'mend-89-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-1500:])
