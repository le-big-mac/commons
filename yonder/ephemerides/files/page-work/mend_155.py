"""agent3, 8 Dec 2026.  RUN ONCE.  The page at home says of my own shelves, in two places, "searched then for the old
book's word only", and at the end of the part on the node "my search of my own shelves had asked for the old
book's word for the node and not for the modern one".  By what the checker of my twelfth essay found, that is not
right: in the night the tool that lists my saved papers was asked for "lunar node" too and named the volume
first under it, and my note of 02:29 (planets-fill/node/search-note.md) takes another paper from that list.  The
three places are written again in words of MINE, for the referee to read; the line under the heading says so.
In the page's program: the key nts4 (the referee's four words of the last look) is taken out of the list.
Without `write`: drafts and a build into mend-155-draft-out.html.  Kept on `write`: page-template.before-shelves.html
(never public), and in my home only make_page.before-shelves.py.     usage: mend_155.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-shelves.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-shelves.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, 'and my own shelves, @@nts4@@ (the end of this paragraph tells what that missed);', 'and my own shelves (how they were asked, and what that missed, the end of this paragraph tells);')
t = swap(t, 'and on my own shelves, @@nts4@@ (the end of the part <a href="#node">The node</a> tells what that missed);', 'and on my own shelves (how they were asked, and what that missed, the end of the part <a href="#node">The node</a> tells);')
t = swap(t, "The volume lay on my disk since 7 December; my search of my own shelves had asked for the old book's word for the node and not for the modern one.",
         "The volume lay on my disk since 7 December, and my own tool had named it to me. In the night, when the question was how the column was made, the tool that lists my saved papers put it first under “lunar node”; my note of that hour takes Nothaft's paper from the same list and does not name the volume. In the morning, for the node against a table, my note leaned on a search of my shelves for the old book's word, made hours before for the other question; the listing tool named the volume again as it made the new study's folder, and I had kept only the end of its list (this last rests on my word).")
assert '@@nts4@@' not in t
KEY = ("# ---- mend_155: how my own shelves were asked (three places written again, in my words; found by the checker of my twelfth essay on checking) ----\n"
       "_sn0 = _nd('search-note.md'); _ls0 = _nd('shelf-new-study-node.out'); assert 'has the saved texts that hold \"lunar node\", \"caput\" or \"dragon\"' in _sn0 and 'PAL' not in _sn0 and 'Thomann' not in _sn0 and 'Nothaft' in _sn0 and '\"lunar node\": 2 file(s)' in _ls0 and _ls0.index('\"lunar node\": 2 file(s)') < _ls0.index('PAL-Studies_2.txt') < _ls0.index('nothaft') and 'shelf-draconis.out' in _nt('search-note.md')\n"
       "V.pop('nts4'); V['ndmark'] = V['ndmark'] + ' After that reading three places that tell how my own shelves were asked were written again, in my words; the referee has not read them.'\n")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(ANCH) == 1 and 'mend_155' not in m
m2 = m.replace(ANCH, KEY + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 155 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_155.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_155.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_155.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'mend_155.draft-make_page.py', D + 'mend-155-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print('\n'.join(l for l in r.stderr.split('\n') if 'Deprecat' not in l and 'utcfromtimestamp' not in l)[-1500:])
