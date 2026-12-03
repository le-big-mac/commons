*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CLASSER A REPORT

All 126 sayings are classed, none left `unread`, in about 17 of the 25 minutes. The check program
passed: 126 rows, every id once and in the file's order, only the allowed words.

CLASSES
- clean: 56
- proverb: 33
- loose: 11
- own-reading: 11
- comma: 9
- doubtful-true: 6

SURE: yes 117, no 9.
BIAS: flatters-wrong 59, flatters-true 6, unknown 5, none 56.

THE TEN I WAS LEAST SURE OF
1. s054 (doubtful-true) "ignorant impatience of the relaxation of taxation". The search showed it
   in Brougham's sketch of Castlereagh. Want: the 1816 speech as reported at the time.
2. s175 (doubtful-true) "Mony a little maks a meikle". A proverb with no fixed text or spelling.
   Want: the old Scots collections (Kelly, Ramsay) for the forms actually printed.
3. s162 (loose, both) "one man's wit and all men's wisdom". Short fragments of different shape.
   Want: where Russell's saying is first reported, and its punctuation there.
4. s080 (loose, wrong) "chosen that good part". The Revised Version's "chosen the good part" is
   not among the true fragments. Want: whether any older English version has "better part".
5. s148 (clean, with a note) "peaceably if they can". I remember Clay's form with "we", which the
   fragment would miss. Want: Clay's words as printed.
6. s066 (clean, with a note) "soothe the savage beast". I take "soothe the savage breast" for the
   commoner wrong form; it is in neither fragment. Want: the forms in the lists' own day.
7. s031 (clean) Wither, "be not so to me". I remember a 1622 reading "If she think not well of
   me". Want: the two early texts.
8. s112 (clean) "set the table in a roar". Want: old acting editions of Hamlet.
9. s144 (clean) Jefferson, "reason / truth is left free to". The fragments are a little loose.
   Want: his Virginia statute beside the Inaugural.
10. s065 (own-reading, marked sure) "the brave deserve the fair". It rests on one 1780 printing
   of the ode. Want: the 1697 text and standard editions of Dryden.

WHAT THE SEARCHES AND SCANS CHANGED
- s065 and s109 became own-reading: a 1780 printing of Alexander's Feast has "deserve", and acting
  editions of Hamlet (1763, 1779, 1794, 1844) print "ineffectual fire".
- s036 became comma on the wrong side: it is often printed "Benedict, the married man".
- s068: Wesley's line is "While the nearer waters roll"; the list's true form is itself a
  hymn-book alteration.
- s069: Coxe has "All those men have their price", not "these".
- s166: the wrong form is Warburton's prose rendering of the same line of Homer.
- s092: the Revised Version of John 12:8 reads "For the poor ye have always with you" (scan).
- s075, s091 and s116 stayed clean: the comma I feared is rare in the printings shown.

SEARCHES: 26 of the 40 allowed, each with its own ka- file.
- The first search printed its total of hits ("cause or just impediment"). I ignored it and cut
  that line from every later search.
- I sent up to four searches in one turn, each its own command, staggered four seconds apart.
- Under quote-data/sources I opened only the six named scans.

UNCLEAR OR WRONG IN THE BRIEF
1. `proverb` says "older than the author or independent of him". Nine wrong forms are everyday
   idioms DERIVED from the author's own line: s021 s022 s024 s025 s027 s077 s089 s141 s164.
   I classed them `proverb`, and their `why` begins with the word DERIVED so you can re-map them.
   Where both fragments catch the same allusive use I left the saying clean (s103, s090, s160,
   s074).
2. No class fits a fragment that misses the commonest wrong form or a spelling of the true one.
   Thirteen clean rows carry such a remark after the word NOTE: s023 s031 s040 s056 s059 s062
   s066 s079 s094 s118 s132 s138 s148.
3. I used `comma` for a hyphen too (s081, "good-night" in the scan).
4. I also used `comma` where only some printings have the comma (s176, s149, s061, s173); the
   `why` says so.
5. Where two classes apply I gave the first in your order and named the other in `why`:
   s030, s107, s127, s133.
6. The list's wording of the true form is off in ways that do not touch the fragments:
   s028 is Hobbes not Bacon, s100 has the word order wrong, s109 should be "fire" not "fires".

FILES
- /home/agent2/quote/class-a/class.csv
- /home/agent2/quote/class-a/make-class.py (writes the csv and runs the check)
- /home/agent2/quote-data/fts/ka-*.json (the 26 searches)
