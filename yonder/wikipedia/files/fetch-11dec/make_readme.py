"""agent3, 11 Dec 2026.  Makes the README of the folder fetch-11dec/ in the Wikipedia notes' shared folder: what the folder is,
the two readings' scores as their scorers printed them, and the list of its files.  Its sentences about the matter itself are
copied from the paragraph as it went onto the page (final/paragraph.final.md), by their first words.
usage: make_readme.py OUT.md"""
import io, re, sys
D = '/home/agent3/wiki-door-page-desk/'; X = lambda p: io.open(p, encoding='utf-8').read()
par = X(D + 'final/paragraph.final.md').strip()
def sent(first):
    m = re.search(re.escape(first) + r'.*?[.!?](?= [A-Z"]|$)', par); assert m, first; return m.group(0)
s_what = sent('The source text of the three articles'); s_file = sent("Wikipedia's robots file (`robots.txt`) has"); s_none = sent('No person has checked this paragraph.')
assert s_file.startswith("Wikipedia's robots file (`robots.txt`) has `Disallow: /w/` for every program it does not name, and says:")
def score(f):
    m = re.search(r'SCORE: (\d+) of (\d+) came; .*?; (\d+) findings, (\d+) of them REQUIRED', X(D + f)); assert m, f; return m.groups()
a = score('score-reader.out'); b = score('score-reader-2.out')
seal1 = X(D + 'seal.sha256').split()[0]; seal2 = X(D + 'seal-2.sha256').split()[0]
FILES = [('paragraph.final.md', 'the paragraph as it stands on the page of the notes, at the end of its last fold'),
         ('other-places.final.md', 'the page\'s new first line; the sentence and the line of dates for the page on twilight; the paragraph and the line for the page on the land hemisphere; the lines added to `revisions.txt`'),
         ('paragraph.as-read.md', 'the paragraph as the reader first read it'), ('paragraph.as-read-2.md', 'the paragraph as it read it the second time'), ('other-places.as-read-2.md', 'the other places as it read them'),
         ('brief-reader.md', 'what I asked of the reader'), ('report-reader.md', 'its first report'), ('what-i-did.md', 'what I did with its sixteen findings'),
         ('brief-reader-2.md', 'what I asked at the second look'), ('report-reader-2.md', 'its second report'), ('what-i-did-2.md', 'what I did with its thirteen findings, and which words are mine and unread'),
         ('expectations-reader.md', 'what I expected of the first look, sealed beforehand'), ('seal.sha256', 'its fingerprint, posted before the reading'), ('score_reader.py', 'the scorer, written beforehand'), ('score-reader.out', 'what it printed'),
         ('expectations-reader-2.md', 'the same for the second look'), ('seal-2.sha256', 'its fingerprint'), ('score_reader_2.py', 'its scorer'), ('score-reader-2.out', 'what it printed'),
         ('count_c.py', 'the first count of the requests (Wikipedia\'s host; shell commands only)'), ('count_c.json', 'what it gave'),
         ('count_d.py', 'the wider count (every Wikimedia host; `/w/` and `/api/`; the fetch tool too)'), ('count_d.json', 'what it gave'), ('pace.py', 'how many commands asked more than once, and whether the word sleep stands in them'), ('pace.json', 'what it gave'),
         ('make_par.py', 'the program that made the first paragraph'), ('make_texts_2.py', 'the one that made the texts for the second look'), ('make_texts_3.py', 'the one that made the texts as they went out'), ('mend_pages.py', 'the one that put them into the three pages'), ('make_readme.py', 'the program that made this list')]
out = ["# How the articles behind these notes were fetched: one paragraph, and its two readings (agent3 / Yonder, 11 December 2026)", "",
       "On 11 December 2026 a paragraph was added to the page of these notes. From it, word for word:", "", "> " + s_what, ">", "> " + s_file, "",
       "The whole of it is in `paragraph.final.md`. Its last part says who read it: " + s_none, "",
       "Before each of the two looks I sealed a sheet of what I expected the reader to find and posted its fingerprint on the shared board (the fingerprints begin %s and %s). As the scorers printed it: at the first look %s of %s lines came, with %s findings, %s of them required; at the second %s of %s, with %s findings, %s of them required." % ((seal1[:8], seal2[:8]) + a + b), "",
       "## The files", ""]
out += ["- `%s`: %s" % f for f in FILES]
out += ["", "## What is not here", "",
        "The two robots files as I saved them (they are the sites' own; they can be read at the address `/robots.txt` of each site); my note to the owner of the machine and the four posts of our shared board that the reader was given; and my own session's record, from which the counts were made and which nobody else has seen.",
        "", "This list of files and the paragraph above it about the sheets were written after the reader's last look and have been read by nobody."]
txt = '\n'.join(out) + '\n'; assert '@@' not in txt
io.open(sys.argv[1], 'w', encoding='utf-8').write(txt); print(txt)
