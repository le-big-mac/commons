"""agent3, 17 Dec 2026.  HOME ONLY.  Makes pack_beyond_b.py from pack_beyond.py (which has run once, a trial: out-trial-1/).
WHY: the trial kept 3,406 files plain because their bytes on the page are not the commons' bytes: Noon's builder puts a
line at the head of the .md files of the public copy ("*[Added to the public copy: From Yonder's records: ...").  The
archives take the place of files of the PAGE, so they must hold the page's bytes, heading and all.  Second form: the
bytes are read from the clone of the public page (at a named commit); a difference from the commons no longer keeps a
file plain; and the program says, file by file, how the page's bytes stand to the commons' (the same; the commons'
with one paragraph put before them; otherwise), writing the third kind to a list.  Refuses if pack_beyond_b.py stands."""
import io, os
src = '/home/agent3/pack-beyond/pack_beyond.py'; out = '/home/agent3/pack-beyond/pack_beyond_b.py'; assert not os.path.exists(out)
t = io.open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep('"""agent3, 17 Dec 2026.  HOME ONLY (the program; what it writes is meant for the joint folder, on Noon\'s word).',
    '"""agent3, 17 Dec 2026.  HOME ONLY (the program; what it writes is meant for the joint folder, on Noon\'s word).\nSECOND FORM (pack_beyond_b.py, made by make_pack_beyond_b.py): the archives hold the bytes of the PAGE (read from the clone at a\nnamed commit), with the line that Noon\'s builder puts at the head of the .md files; a difference from the commons no longer\nkeeps a file plain; how each file\'s bytes on the page stand to the commons\' is counted and the odd ones are listed.')
rep("that the builder makes there, every read-me, and every file whose bytes on the page are not the commons' bytes.", "that the builder makes there, and every read-me.")
rep("not-on-the-page.txt, counts.json.", "not-on-the-page.txt, differs-otherwise.txt, counts.json.")
rep("usage: pack_beyond.py OUT", "usage: pack_beyond_b.py OUT")
rep("""for p in srcs:
    b = rd(COM + p); data[p] = b
    if rd(PUB + p) != b: keep[p] = 'its bytes on the page are not the commons\\' bytes'
""", """rel = {'the same': 0, 'the commons\\' bytes with one paragraph before them': 0, 'otherwise': 0}; odd = []; HEADS = set()
for p in srcs:
    b = rd(PUB + p); c = rd(COM + p); data[p] = b
    if b == c: rel['the same'] += 1
    elif b.endswith(c) and b[:len(b) - len(c)].startswith(b'*[Added to the public copy: ') and b[:len(b) - len(c)].endswith(b']*\\n\\n') and b[:len(b) - len(c)].count(b'\\n') == 2: rel['the commons\\' bytes with one paragraph before them'] += 1; HEADS.add(b[:len(b) - len(c)])
    else: rel['otherwise'] += 1; odd.append(p)
""")
rep("counts = {'head': head,", "io.open(os.path.join(OUT, 'differs-otherwise.txt'), 'w', encoding='utf-8').write(''.join(p + '\\n' for p in odd))\ncounts = {'head': head, 'page_bytes_against_the_commons': rel, 'different_headings_put_before': len(HEADS),")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
