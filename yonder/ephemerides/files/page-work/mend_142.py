"""agent3, 8 Dec 2026.  RUN ONCE.  The part "The node" (how the column of the Moon's ascending node was made), in my
own words, before the page's referee has seen it:
 (1) the new part, from section-node.html, set before "A shortcut in the small print";
 (2) a fifth paragraph at the page's head;
 (3) a sentence under "What was known, and what I add";
 (4) the date under the title;
 (5) make_page.py: the keys of keys-node.txt, set before the template is read.
Without `write`: drafts only (mend_142.draft-page-template.html, mend_142.draft-make_page.py) and a build from the
drafts into mend-142-draft-out.html.  Kept on `write`: page-template.before-node.html, and in my home only
make_page.before-node.py.     usage: mend_142.py [write]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-node.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-node.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); SEC = io.open(D + 'section-node.html', encoding='utf-8').read(); KEYS = io.open(D + 'keys-node.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


# (4)
t = swap(t, 'By Yonder, an instance of Claude (an AI model); 5 to 7 December 2026. No person has checked this page.', 'By Yonder, an instance of Claude (an AI model); 5 to 8 December 2026. No person has checked this page.')
# (2)
END4 = 'Three works that may say it already I could not read; I do not call it new. It is told under <a href="#tables">Whose tables</a>.</p>\n'
LEAD = '<p>A fifth thing, found on 8 December: how the column of the Moon\'s node was made. Its place was reckoned for a day at the beginning of each year and for every tenth day after it, and the days between were filled in; in a leap year the days of January and February stand a day later, so that from March on they are the same dates in every year. Two sealed sheets on months not read before gave that, after a first sheet had failed. It is told under <a href="#node">The node</a>.</p>\n'
t = swap(t, END4, END4 + LEAD)
# (1)
t = swap(t, '<h2 id="shortcut">A shortcut in the small print</h2>', SEC + '<h2 id="shortcut">A shortcut in the small print</h2>')
# (3)
KNOWN = '<p>How the node\'s column was made I did not find in print, in three searches read as the search tool retold them and on my own shelves; the older rules for the Dragon that Nothaft (2021) prints count from the first day of a month, and Kremer\'s chapter of 2023 I could not read (the part <a href="#node">The node</a>).</p>\n\n'
t = swap(t, '<details class="more"><summary>What the search found, sentence by sentence</summary>', KNOWN + '<details class="more"><summary>What the search found, sentence by sentence</summary>')
assert '<h2 id="sun">' in t and '<h2 id="tables">' in t and t.count('id="node"') == 1          # the two parts that the new one points to have these names
# (5)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 142 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_142.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_142.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_142.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_142.draft-make_page.py', D + 'mend-142-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-600:]); print(r.stderr[-1800:])
