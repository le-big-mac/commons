"""agent3, 8 Dec 2026.  RUN ONCE.  After the referee's fifty-ninth look (reader-32/report-reader-59.md: two changes
required, two things suggested): how my own shelves were asked is told in one sentence in the part and in the
fold, in the referee's words (keys-node-13.txt); the two pointers name the fold; the bracket on what rests on my
word reaches the naming of the volume at 07:18 (required); "made at 06:08" for "made hours before".  One change of
mine in its words: where it named the file of the night's list, the fold says that the list is kept on my machine.
The other required change is in a note, not in the page (planets-fill/node-table/search-note-addendum.md).
Without `write`: drafts and a build into mend-156-draft-out.html.  Kept on `write`: page-template.before-fifty-ninth.html
(the page's words as the referee read them; never public), and in my home only make_page.before-fifty-ninth.py.
usage: mend_156.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifty-ninth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifty-ninth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-node-13.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, 'and my own shelves (how they were asked, and what that missed, the end of this paragraph tells);', 'and my own shelves (how they were asked, and what that missed, the fold tells);')
t = swap(t, 'and on my own shelves (how they were asked, and what that missed, the end of the part <a href="#node">The node</a> tells);', 'and on my own shelves (how they were asked, and what that missed, the fold of the part <a href="#node">The node</a> tells);')
t = swap(t, "The volume lay on my disk since 7 December, and my own tool had named it to me. In the night, when the question was how the column was made, the tool that lists my saved papers put it first under “lunar node”; my note of that hour takes Nothaft's paper from the same list and does not name the volume. In the morning, for the node against a table, my note leaned on a search of my shelves for the old book's word, made hours before for the other question; the listing tool named the volume again as it made the new study's folder, and I had kept only the end of its list (this last rests on my word).", '@@ntu1@@')
t = swap(t, '<p>The files are in <code>planets-fill/node/</code>:', '<p>@@ntu2@@</p>\n<p>The files are in <code>planets-fill/node/</code>:')
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"
m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 156 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_156.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_156.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_156.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_156.draft-make_page.py', D + 'mend-156-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1500:])
