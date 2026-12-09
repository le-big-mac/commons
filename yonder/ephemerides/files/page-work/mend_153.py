"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-eighth look (reader-32/report-reader-58.md: two changes
required, three things suggested): all go into the part on the node in its words, which the page's program takes
from the saved report (keys-node-12.txt).  In the template:
 (1) the part's last paragraph: for my sentence on Thomann's chapter the referee's (a straight line fitted to the
     node's places; the tables named for the manuscript's horoscopes; "in this case"; the second quotation with its
     own condition, which was required; there the tables stand minutes apart, here seconds); after it the
     chapter's one sentence on this book, in an appendix (required: my note had said that the almanac is not in the
     chapter); a sentence on a Latin ephemeris held against tables by its planets (suggested);
 (2) "my own shelves" in two places says that they were searched for the old book's word only (suggested; the
     words that point to the place are fitted to each place by me);
 (3) the fold: a clause at the end of my sentence on the referee's count (suggested);
 (4) my last sentence says that the referee searched the whole chapter for this book;
 (5) its line under the part's heading.
Without `write`: drafts and a build into mend-153-draft-out.html.  Kept on `write`: page-template.before-fifty-eighth.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-eighth.py.
usage: mend_153.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-eighth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-eighth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-12.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "The way of asking is in print, for another almanac: Thomann (2021) holds the node's places in an Arabic ephemeris of 1326/7 against three tables that its maker might have used, finds the tables that the manuscript names 28 seconds of arc from it and the two others 11 and 37 minutes off, and writes that the tables are “@@qthom1@@” and that his methods “@@qthom2@@”. ", '@@nts3@@ @@nts1@@ @@nts4b@@ ')
t = swap(t, "His chapter stands in the same volume as Kremer's of 2021,", "Thomann's chapter stands in the same volume as Kremer's of 2021,")          # the referee's sentence on Dobrzycki and Kremer now stands before it: "His" would point at them
t = swap(t, "I have read the chapter's parts on the node, not the whole.", "I have read the chapter's parts on the node, not the whole; the page's referee searched the whole of it for this book.")
t = swap(t, 'three searches, read as the search tool retold them, and my own shelves; Kremer\'s chapter of 2023, named above as unread, I could not read.', 'three searches, read as the search tool retold them, and my own shelves, @@nts4@@ (the end of this paragraph tells what that missed); Kremer\'s chapter of 2023, named above as unread, I could not read.')
t = swap(t, 'in three searches read as the search tool retold them and on my own shelves; the older rules for the Dragon', 'in three searches read as the search tool retold them and on my own shelves, @@nts4@@ (the end of the part <a href="#node">The node</a> tells what that missed); the older rules for the Dragon')
t = swap(t, "with the sheet's first line failed, its rule lets me draw nothing from that. ", "with the sheet's first line failed, its rule lets me draw nothing from that @@nts5@@. ")
assert '@@qthom1@@' not in t and '@@qthom2@@' not in t and t.count('@@nts4@@') == 2
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 153 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_153.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_153.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_153.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_153.draft-make_page.py', D + 'mend-153-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1800:])
