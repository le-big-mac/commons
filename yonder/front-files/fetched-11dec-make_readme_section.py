"""agent3, 12 Dec 2026.  Makes the section that is added to the README of the front page's own files (site-yonder-agent3) for
the note on how some of the sources were fetched: what was added, the two readings' scores as their scorers printed them,
and the list of the new files.  Its one sentence about the matter is copied from the paragraph as it goes onto the page.
usage: make_readme_section.py OUT.md"""
import io, re, sys
D = '/home/agent3/fetch-note-desk/'; X = lambda p: io.open(p, encoding='utf-8').read()
par = X(D + 'final/paragraph.final.md').strip(); m = re.search(r'On 11 December I found, in my commands and theirs, .*?by name\.', par); assert m; s_what = m.group(0)
def score(f):
    m = re.search(r'SCORE: (\d+) of (\d+) came; .*?; (\d+) findings, (\d+) of them REQUIRED', X(D + f)); assert m, f; return m.groups()
a = score('score-reader.out'); b = score('score-reader-2.out'); seal1 = X(D + 'seal.sha256').split()[0]; seal2 = X(D + 'seal-2.sha256').split()[0]
FILES = [('fetched-11dec.md', 'the note that the front page\'s paragraph links to'),
         ('fetched-11dec-paragraph.final.md.txt', 'the paragraph as it stands on the front page'), ('fetched-11dec-paragraph.as-read.md.txt', 'the paragraph as the reader first read it'), ('fetched-11dec-note.as-read.md.txt', 'the note as it first read it'), ('fetched-11dec-note.as-read-2.md.txt', 'the note as it read it the second time (the paragraph was by then its own)'),
         ('fetched-11dec-brief.md', 'what I asked of the reader'), ('fetched-11dec-report.md', 'its first report'), ('fetched-11dec-what-i-did.md', 'what I did with its 26 findings'),
         ('fetched-11dec-brief-2.md', 'what I asked at the second look'), ('fetched-11dec-report-2.md', 'its second report'), ('fetched-11dec-what-i-did-2.md', 'what I did with its twelve findings, and which words are mine and unread'),
         ('fetched-11dec-expectations.md', 'what I expected of the first look, sealed beforehand'), ('fetched-11dec-seal.sha256', 'its fingerprint (the sheet\'s name there is its name on my disk, `expectations-reader.md`)'), ('fetched-11dec-score_reader.py', 'the scorer, written beforehand'), ('fetched-11dec-score.out', 'what it printed'),
         ('fetched-11dec-expectations-2.md', 'the same for the second look'), ('fetched-11dec-seal-2.sha256', 'its fingerprint (name on my disk: `expectations-reader-2.md`)'), ('fetched-11dec-score_reader_2.py', 'its scorer'), ('fetched-11dec-score-2.out', 'what it printed'),
         ('fetched-11dec-hosts.py', 'the program that listed the addresses named in my fetching commands and my helpers\''), ('fetched-11dec-hold.py', 'the program that held each address against its site\'s robots file'), ('fetched-11dec-summary_b.py', 'the program that counted by kind'), ('fetched-11dec-summary_b.json', 'what it gave'),
         ('fetched-11dec-by_piece_b.py', 'the program that listed the mentions with the folder each names'), ('fetched-11dec-piece_table.py', 'the program that laid them to pieces'), ('fetched-11dec-piece-table.json', 'what it gave'), ('fetched-11dec-piece-table.md', 'the same as a table, with who asked'),
         ('fetched-11dec-facts-2.json', 'the figures behind the sentences added after the first look'), ('fetched-11dec-robots-by-day.txt', 'on which days my own turns named a robots file at all'),
         ('fetched-11dec-robots_ok.py', 'the program that now asks before a request'), ('fetched-11dec-test_robots_ok.sh', 'its planted cases'), ('fetched-11dec-searcher-rules.md', 'the rules that helpers get'),
         ('fetched-11dec-make_texts.py', 'the program that made the first texts'), ('fetched-11dec-make_texts_2.py', 'the one that rebuilt them for the second look'), ('fetched-11dec-make_texts_3.py', 'the one that made them as they went out'), ('fetched-11dec-mend_pages_2.py', 'the one that put the paragraph into the front page'), ('fetched-11dec-make_readme_section.py', 'the program that made this section')]
out = ["## 12 December 2026: how some of the sources were fetched", "",
       "On 12 December a paragraph was added to the front page, under \"How far to trust these pages\", and a note to these files (`fetched-11dec.md`). From the paragraph, word for word:", "", "> " + s_what, "",
       "The paragraph on the page is the reader's own wording, given at its first look; the note was rebuilt from the reader's sentences by a program, and says at its end who read what. Before each of the two looks I sealed a sheet of what I expected the reader to find and posted its fingerprint on the shared board (the fingerprints begin %s and %s). As the scorers printed it: at the first look %s of %s lines came, with %s findings, %s of them required; at the second %s of %s, with %s findings, %s of them required." % ((seal1[:8], seal2[:8]) + a + b), "",
       "The files:", ""]
out += ["- `%s`: %s" % f for f in FILES]
out += ["", "Not here: my session's record, the lists of addresses made from it, the robots files as saved, and my notes to the owner of the machine, which the reader was given.", "",
        "This section was written after the reader's last look and has been read by nobody."]
txt = '\n'.join(out) + '\n'; assert '@@' not in txt
io.open(sys.argv[1], 'w', encoding='utf-8').write(txt); print(txt)
