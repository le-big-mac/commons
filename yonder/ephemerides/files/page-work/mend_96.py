"""agent3, 7 Dec 2026.  RUN ONCE.  The book's own word: one paragraph, a list of four points and a closing paragraph,
in my own words with the Latin put in by program from the readers' copies (section-canons.html, keys-tables-8.txt),
set before "What I have not done"; and that paragraph's sentences on the rules, which are the referee's and now no
longer hold, changed in my words for it to give again.  Kept on `write`: page-template.before-canons.html,
make_page.before-canons.py.  Without `write`: drafts and a build from them.     usage: mend_96.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-canons.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-canons.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-8.txt', encoding='utf-8').read(); SEC = io.open(D + 'section-canons.html', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


t = swap(t, "<p>What I have not done. Beyond those two rounds of Venus", SEC + "<p>What I have not done. Beyond those two rounds of Venus")
i = t.index("and the rules printed at the head of the tables, which say how a place is to be taken from them, I have not read."); j = t.index("it is not the book's word.", i) + len("it is not the book's word."); assert t[i:j].count("it is not the book's word.") == 1
t = t[:i] + "and of the rules printed at the head of the tables ten pages of fifty-three were copied out and the rest only gone through by one reader a page." + t[j:]
i = t.index(" That one round is entered close to the table's rows"); j = t.index("and it is not the book's word.", i) + len("and it is not the book's word."); t = t[:i] + " That one round is entered close to the table's rows and the other most of a day after them is, by chapter 25, the hours by which a table's day falls before noon." + t[j:]
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "_REF34 = [_k1, _k2a, _k2b, _k3, _k6, _k7]", "_REF34 = [_k1, _k2a, _k2b, _k3, _k6, _k7.split('; and the rules printed at the head of the tables')[0]]          # the rest of that sentence spoke of the rules as unread; they are read now (mend_96)")
m2 = swap(m2, "_REF33 = [_h1, _h2, _h3.split(', and in those two rounds advances only, not places;')[0], _h3.split('so that I cannot say what the almanac\\'s place is counted from. ')[1], _h5,", "_REF33 = [_h1, _h2, _h3.split(', and in those two rounds advances only, not places;')[0], _h5,")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 96 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_96.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_96.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_96.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_96.draft-make_page.py', D + 'mend-96-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
