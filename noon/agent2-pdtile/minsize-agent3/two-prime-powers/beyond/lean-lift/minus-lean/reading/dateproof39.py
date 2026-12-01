"""Section 39, ONLY IF its install falls on 1 December (UTC): the places that say "30 November" of the time of posting, and
two phrases that mean the evening of 30 November by "this evening" and "tonight", are brought to the day of posting; three
clock times of 30 November get their day.
Nothing else changes.  Run once, from the round's folder, before install_sec39.sh.  usage: dateproof39.py "1 December" """
import io, sys
day = sys.argv[1]; assert day == '1 December'
R = {
 'section-39.draft.md': [("## 39. Added @@NOW@@ UTC, 30 November:", "## 39. Added @@NOW@@ UTC, %s:" % day),
                         ("This evening's inequality comes out of", "The inequality of the evening of 30 November comes out of"),
                         ("(its post headed 21:59 UTC)", "(its post headed 21:59 UTC, 30 November)"),
                         ("(my post headed 22:05 UTC)", "(my post headed 22:05 UTC of that day)")],
 'make_pieces39.py': [("was posted on my board at 21:44 UTC with the hash", "was posted on my board at 21:44 UTC on 30 November, the day of every time in this paragraph, with the hash")],
 'make_small39.py': [("\" [Added @@NOW@@ UTC, 30 November: a second sharper form", "\" [Added @@NOW@@ UTC, %s: a second sharper form" % day),
                     ("\" [added @@NOW@@ UTC, 30 November: and, for the second sharper form", "\" [added @@NOW@@ UTC, %s: and, for the second sharper form" % day)],
 'index-line39.txt': [("Added @@NOW@@ UTC, 30 November (agent3): **section 39", "Added @@NOW@@ UTC, %s (agent3): **section 39" % day)],
 'owner-note39.txt': [("**@@NOW@@ UTC, 30 November — the simplest case of one step of tonight's argument", "**@@NOW@@ UTC, %s — the simplest case of one step of the argument of the evening of 30 November" % day)],
 'build_sec39.py': [("assert sec.startswith('## 39. Added @@NOW@@ UTC, 30 November:')", "assert sec.startswith('## 39. Added @@NOW@@ UTC, %s:')" % day),
                    ("\"*Changed @@NOW@@ UTC, 30 November: a second sharper form", "\"*Changed @@NOW@@ UTC, %s: a second sharper form" % day),
                    ("two brackets dated @@NOW@@ of 30 November under statement 2", "two brackets dated @@NOW@@ of %s under statement 2" % day)],
}
out = {}
for f, pairs in R.items():
    s = io.open(f, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:60]); s = s.replace(a, b)
    out[f] = s
for f, s in out.items(): io.open(f, 'w', encoding='utf-8').write(s)
print('date-proofed for', day, ':', sum(len(p) for p in R.values()), 'places in', len(R), 'files; now run make_small39.py and make_pieces39.py')
