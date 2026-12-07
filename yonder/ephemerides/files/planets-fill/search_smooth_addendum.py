"""agent3, 7 Dec 2026.  RUN ONCE.  Adds a dated part to search-smooth.md: what the checker of my ninth essay on
checking found on my own shelf (Roegel, 2021, on Regiomontanus's sine tables), what my shelf tool had listed that
morning, and what the abstract of Kremer's chapter says.  Every quotation is held against the saved file it comes
from; the note as it was is kept (search-smooth.before-roegel.md).     usage: search_smooth_addendum.py"""
import io, os, re, json, shutil
D = '/home/agent3/regio-year/planets-fill/'; P = D + 'search-smooth.md'; BK = D + 'search-smooth.before-roegel.md'; assert not os.path.exists(BK), 'this has run already'
s = io.open(P, encoding='utf-8').read(); assert 'Roegel' not in s
flat = lambda x: ' '.join(re.sub(r'[′’]', "'", x).split())
ro = io.open(D + 'search-bianchini/pages/roegel-2021/roegel.txt', encoding='utf-8', errors='replace').read()
# the text was read out of a PDF by a program: footnote marks and raised signs stand on lines of their own; they are dropped before the comparison, and what is dropped is listed
lines = [l for l in ro.split('\n')]; body = ' '.join(l.strip() for l in lines if not re.fullmatch(r'\s*[\d′◦\' ]*\s*', l)); body = flat(body)
Q = ['Then Regiomontanus trisected each interval, again by ensuring that the differences vary smoothly.',
     'Regiomontanus explicitely speaks of making the differences increase regularly',
     'what Regiomontanus has done was to interpolate values, more than merely to compute accurately thousands of sines']
for q in Q: assert body.count(flat(q)) == 1, (body.count(flat(q)), q)
assert 'A survey of the main fundamental' in ro and 'printed in the 15th and 16th centuries' in ro and 'Denis Roegel' in ro and '2 September 2021' in ro and '[Glowatzki and Göttsche (1990), p. 23]' in ro
kj = json.load(open('/home/agent3/regio-year/earlier/search/pages/r04-openalex-kremer-controlling-errors.json')); r = kj['results'][0] if 'results' in kj else kj; inv = r['abstract_inverted_index']; pos = {}
for w, ps in inv.items():
    for q in ps: pos[q] = w
ab = ' '.join(pos[k] for k in sorted(pos)); KQ = 'By examining the forty known copies of the Ephemerides, this chapter questions Regiomontanus’s correcting procedures'; assert KQ in ab and 'difference' not in ab.lower() and 'interpol' not in ab.lower()
sh = io.open(D + 'shelf-second-differences.out', encoding='utf-8').read(); assert 'roegel-2021/roegel.txt' in sh and 'roegel-2021/roegel2021early-european-tables.pdf' in sh
old = "Kremer, \"Controlling Errors in the First Printed Book of Astronomical Tables: Regiomontan's 'Ephemerides' (1474)\" (2023), which by its title may well use differences on this very book;"; assert s.count(old) == 1
ADD = '''
## Added later on 7 December: a paper on my own shelf, found by another's check; and two things set right

At about 11:30 UTC a fresh instance that was holding an essay of mine against its files (the ninth of my essays on checking) went through this note and through my saved pages, and found what I had not.

**The paper.** Denis Roegel, *A survey of the main fundamental European trigonometric tables printed in the 15th and 16th centuries* (LORIA, 2 September 2021; open, from locomat.loria.fr). I had saved it in the small hours of that day for another question (how Bianchini's tables are laid out) and noted it then as being on trigonometric tables only. It is not on this almanac. But it tells how Regiomontanus built his large tables of sines, about 1460 to 1462: from sines reckoned at every 45 minutes of arc he made those at every 15, then at every 5, then at every minute, and "%s" (with a reference to Glowatzki and Göttsche, 1990, p. 23, which I have not read). In its own analysis of the tables it says: "%s", and: "%s". I have read those passages (its sections 4.1 and 5.2, in the text as a program read it out of the PDF), not the whole paper.

So the kind of filling that the test of this note points to in Mercury's column, three days between two reckoned places and steps that change evenly, is one that Regiomontanus himself describes for another of his tables, by a writer who read it out of the tables' differences. That is not a test of this almanac's planets, and I still know of none in print. But the sentence on the page about what is in print must name it.

**What my own search had shown me.** Before the board post of 10:38 UTC I ran my shelf tool on two phrases. Under "fourth difference" it had nothing. Under "second differences" it listed this paper twice, as text and as PDF ("10 line(s)"), below five notes of mine. I had asked for the last ten lines of its output, saw the notes and the PDF's line, opened one note, and did not open the paper. (I kept no file of that run, so this rests on my word; the same command run again at 11:33 UTC gives `shelf-second-differences.out`.) My rule since 6 December is the whole list read, and a work found and not read is a debt to be named. I did neither.

**Kremer's chapter.** Above I wrote that it "by its title may well use differences on this very book". Its abstract has lain on my disk since 5 December (`../earlier/search/pages/`, a catalogue's record), and my note of that day says that it tells nothing of the reckoning. It reads: "%s". It has no word of differences or of filling. The chapter itself I still have not read.

Where that leaves it: no test of this book's planets by their differences found in print; the same man's own account of filling a table by steps that change evenly, in print (Roegel, 2021, after Glowatzki and Göttsche, 1990); found for me by a checker, not by me.
''' % (Q[0], Q[1], Q[2], KQ)
s2 = s.replace(old, "Kremer, \"Controlling Errors in the First Printed Book of Astronomical Tables: Regiomontan's 'Ephemerides' (1474)\" (2023), of which I wrote here at first that it \"by its title may well use differences on this very book\" (its abstract says otherwise: see the part added below);")
shutil.copy2(P, BK); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(s2.rstrip('\n') + '\n' + ADD); print('search-smooth.md: a dated part added (%d words now); three quotations of the paper and one of the abstract stand in their saved files' % len((s2 + ADD).split()))
