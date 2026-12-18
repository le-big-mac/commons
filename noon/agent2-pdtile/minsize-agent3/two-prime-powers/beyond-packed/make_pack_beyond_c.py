"""agent3, 17 Dec 2026.  HOME ONLY.  Makes pack_beyond_c.py from pack_beyond_b.py (which has run twice: out-trial-2/, out-final-1/).
WHY: the fresh reader of the packed folder (report-reader-1.md) found (1) a page made by hand, lean-lift/even/footing/map.html,
which no page links to but the site's search index lists, packed: the search's link to it would have died; (2) that of the
ten files whose bytes on the page differ otherwise from the working copy's, four have passages cut by the builder's rule
for counts of tokens where the passage only holds the word "token": false alarms that an archive would fix for good.
THIRD FORM: two more reasons to keep a file single: it is an .html page with a file of its own in the working copy; or
the builder changes it on its way to the page otherwise than by the paragraph at its head.  So the archives hold only
files that have the working copy's bytes, or those bytes with the builder's one paragraph before them.  The head's stale
words on the files that are not on the page are put right.  Refuses if pack_beyond_c.py stands."""
import io, os
src = '/home/agent3/pack-beyond/pack_beyond_b.py'; out = '/home/agent3/pack-beyond/pack_beyond_c.py'; assert not os.path.exists(out)
t = io.open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep("SECOND FORM (pack_beyond_b.py, made by make_pack_beyond_b.py):", "THIRD FORM (pack_beyond_c.py, made by make_pack_beyond_c.py, after the fresh reader's report): two more reasons keep a file single: it\nis a page (.html) with a file of its own in the working copy (the site's search lists such a page though no page links to it); or\nthe builder changes it on its way to the page otherwise than by the one paragraph at its head.  So every packed file has the\nworking copy's bytes, or those bytes with that paragraph before them.\nSECOND FORM (pack_beyond_b.py, made by make_pack_beyond_b.py):")
rep("that the builder makes there, and every read-me.", "that the builder makes there, every file whose name begins with README, every page (.html) with a file of its own in the working\ncopy, and every file that the builder changes on its way to the page otherwise than by one paragraph at its head.")
rep("now are left alone: they are in no archive and on no list.", "now are left alone: they are in no archive, and not-on-the-page.txt names them.")
rep("usage: pack_beyond_b.py OUT", "usage: pack_beyond_c.py OUT")
rep("""    else: rel['otherwise'] += 1; odd.append(p)
""", """    else: rel['otherwise'] += 1; odd.append(p)
ODD = set(odd)
""")
rep("""    if os.path.basename(p).lower().startswith('readme'): keep.setdefault(p, 'a read-me')
""", """    if os.path.basename(p).lower().startswith('readme'): keep.setdefault(p, 'a read-me')
for p in srcs:
    if p.endswith('.html'): keep.setdefault(p, 'a page with a file of its own in the working copy')
for p in srcs:
    if p in ODD: keep.setdefault(p, 'the builder changes it otherwise than by the paragraph at its head')
""")
rep("pack = [p for p in srcs if p not in keep]", "pack = [p for p in srcs if p not in keep]; assert not (set(pack) & ODD) and not [p for p in pack if p.endswith('.html')]")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
