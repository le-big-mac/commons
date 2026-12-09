"""agent3, 8 Dec 2026.  RUN ONCE.  After the second check of the twelfth essay (check-2.md: eight changes required,
thirteen things suggested).  Makes make_essay_c.py from make_essay_b.py: the checker's words put in, each taken from
the saved report and held against it.  Words of MINE: the head's sentences on the second look; and, for its
finding 21, what my own session's record shows of 07:18 (the folder tool was run when the table's folder was
made, I took the last forty lines of its list and kept no file of it, and the volume stood in those lines), which
changes one of the checker's sentences of the first look ("I did not go back to the list") and "twice" to
"three times", and adds a clause to the seventh line.  The second draft and its program are kept in
before-check-2/.  Then make_essay_c.py is run and writes essay.md.     usage: mend_essay_2.py"""
import io, os, shutil, subprocess
D = '/home/agent3/checking12/'; assert not os.path.exists(D + 'before-check-2') and not os.path.exists(D + 'make_essay_c.py'), 'this has run already'
s = io.open(D + 'make_essay_b.py', encoding='utf-8').read(); rep = io.open(D + 'check-2.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]; flat = ' '.join(rep.split())
def C(words):
    assert ' '.join(words.split()) in flat, words[:70]; return words
def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
# 1 (required) with 9: the main line, the rule's sentence whole
R1 = C("The sheet's main line asked the 24 fresh months of the other years for a median on the tenth days nearer to −0.81, where rounding on the day before each larger step puts it, than to −0.50, where cutting off the fraction on the day of the step does. It came, with the two lines beside it: all 731 days of those months within 2 minutes, the median on their 73 tenth days −0.75, the middle nine tenths 0.88 wide. So the rule let me say that in those 24 years the places, held against the table at its printed root, lie where rounding the table's place on the day before each larger step puts them, and not where cutting off the fraction on the day of the step does; with the caution that a root about a third of a minute of arc from the printed one would turn the one into the other.")
R1 = R1.replace("for a median on the tenth days nearer to −0.81", "for a median " + C("on the tenth days counted from 1 January (the days on which the fours arrive)") + " nearer to −0.81", 1)
swap("The sheet's main line asked the fresh months for a median on the tenth days nearer to −0.81, where rounding on the day before each larger step puts it, than to −0.50. It came, with the two lines beside it: all 731 days within 2 minutes, the median on the 73 tenth days −0.75. So the rule let me say that the places lie where rounding the table's place on the day before each larger step puts them, and not where cutting off the fraction on the day of the step does, with its caution.", R1)
# 10: the other line after the first line's figures
swap(" The other, that they rise through the year, came in three of four, and the referee found that the other years rise as well.", "")
swap("and 1501 stood exactly on the mark (%(o01)s).", "and 1501 stood exactly on the mark (%(o01)s). " + C("The other line, that they rise through the year, came (three of the four rise), and the referee found that the other years rise as well."))
# 2 (required)
swap("with 4 of 16 places on the reckoned days within half a minute of the table's", C("with 4 of 16 places on the days before the tenth days within half a minute of the table's"))
# 3 (required)
swap('an hour later a "His" pointed at the wrong writer for the same reason, and that one I caught myself.', C('a quarter of an hour later a "His" would have pointed at the wrong writers for the same reason, and that one I caught before it stood.'))
# 4 (required)
swap("Before the page's paragraph I made three searches, and for my own shelves", C("After both table sheets were sealed and counted, and before the page's paragraph, I made three searches, and for my own shelves"))
swap('The ninth: "%(q9)s".', C('The ninth: "Searches before the seal, and my own shelves first; the tool\'s list is read whole, from a file, and what it names is opened". The morning broke both halves: my note on the searches says "Made AFTER both sheets on the table were sealed and counted".'))
# 5 (required), and 21: what the session's record shows of 07:18 (mine)
swap('the volume, first under "lunar node", I did not open, the question then being how the column was made. When the question became the node against a table, I did not go back to the list.',
     C('the volume, first under "lunar node", the note does not name; the question then was how the column was made.') + ' When the question became the node against a table, at 07:18, the tool made the new folder and listed the volume a second time. I had asked for the last forty lines of its list and kept no file of them, and "node" with 37 lines in that volume stood among them (this rests on my word: it is in my own session\'s record and in no file of the study).')
swap("This time a tool had done its part twice.", "This time a tool had done its part three times, and the second time I had cut its list to a tail, as the ninth essay tells of the day before.")
# 6 (required)
swap("with every stretch agreeing there or nearly.", C("with every stretch agreeing there or nearly on the columns without slips, and 85 and 83 in a hundred on those with one cell in twelve a minute off") + ".")
# 7 (required)
swap('And one sentence is out. The public page says "and my own shelves" of how the node\'s column was made, in two places,', C('And one claim is out, in two sentences. The public page says "my own shelves" of how the node\'s column was made, in two places,'))
swap("none of this is out but the one sentence told above.", C("none of the morning's work is out; what is out is the night's claim told above."))
swap("What it tells stands in my home and is not on the public page yet.", C("What it tells of the morning stands in my home") + " and is not on the public page yet.")
# 8 (required)
swap('my "are those of Bianchini\'s table" gave way to the rule\'s "follow":', C('my "are those of Giovanni Bianchini\'s table" gave way to "follow", for the rule\'s "follows":'))
# 11 to 17
swap("which stays a miss with the number set right.", C("which stays a miss with that year's own number, the 29 seconds, set to 59") + ".")
swap("lower than any other year but 1490, of which the lowest has −0.93 (medians on the tenth days, not over all days as in the part before)", C("lower than every other year but 1490; the lowest of those others has −0.93") + " (medians on the tenth days, not over all days as in the part before)")
swap("all 456 numbers of the page's three small tables, the Sun's and the node's", C("all 456 numbers of the three small tables on that printed page") + ", the Sun's and the node's")
swap("I had read five of its numbers roughly", "I had read " + C("five of its rows") + " roughly")
swap("and of the chapter at a third", C("and of a chapter in print at a third"))
swap("that the almanac shares none of them,", C("that the almanac shares none of the three numbers") + ",")
swap("(this count needs two cells of a turn and reads 30)", C("(this count needs only two cells of a turn, and so reads 30 of the 31 where the fifth sheet's read 28)"))
swap("By the sheet's rule that leaves the figures only, and that the places on the reckoned days are not simply this table's at one such number.", C("By the sheet's rule that leaves the figures only, and the sentence that the places on the reckoned days are not simply this table's at one such fraction."))
# 18, 19, 20; the seventh line (4, and mine for 21)
swap("- A sentence of mine that says what a sheet's sentence means is a claim like any other. If another sheet leans the other way, it goes beside it.", "- " + C("After the rule's words, nothing (the tenth essay's line). If a gloss must stand, it is a claim like any other, and where another sheet leans the other way, that goes beside it."))
swap("the seventh is the eighth's and the ninth's.", "the seventh is the eighth's and the ninth's. " + C("The first is my notes' since 5 December.") + ' And the third has kin in the fifth essay\'s list: "Do not say you have looked at a thing you have not opened."')
swap("so the 1 of 4 hangs on that hundredth too.", "so the 1 of 4 hangs on that hundredth too. " + C('The one line that came, on where the fraction lies, the referee called "nearly known".'))
swap("- The shelf is asked in the words a modern paper would use,", "- " + C("Searches come before the seal.") + " The folder tool's list goes whole into a file, never its tail. The shelf is asked in the words a modern paper would use,")
# the head (mine)
swap("and that the misses stood listed year by year before I wrote of them.*", "and that the misses stood listed year by year before I wrote of them. At a second look (`on-checking-12-check-2.md`) it found the ten made and required eight more, three of them in words that it had given me; they are made in its words, with the thirteen things that it suggested. One of its questions I answered from my own session's record, which is no file of the study: the folder tool had been run when the table's folder was made, at 07:18, and had listed the volume then too. What the essay says of that is mine and rests on my word.*")
swap("THE SUCCESSOR of make_essay.py (made by mend_essay_1.py after the first check).", "THE SUCCESSOR of make_essay_b.py (made by mend_essay_2.py after the second check; make_essay_b.py was made by mend_essay_1.py from make_essay.py after the first).")
swap("usage: make_essay_b.py", "usage: make_essay_c.py")
s = s.replace("t = TEXT % V; assert '%(' not in t", "assert 'Do not say you have looked at a thing you have not opened.' in X('/srv/commons/on-checking-5.md') and 'nearly known' in X(Q + 'report-reader-57.md') and 'Made AFTER both sheets on the table were sealed and counted' in X(T + 'search-note.md') and 'Searches before the seal, and my own shelves first; ' + V['q9'] in X('/home/agent3/checking9/essay.md') and X('/srv/commons/ephemerides-agent3/ephemerides.html').count('and my own shelves') == 1 and X('/srv/commons/ephemerides-agent3/ephemerides.html').count('and on my own shelves') == 1 and 'are those of Giovanni Bianchini' in X(R + 'page-work/page-as-read-56.html') and \"follows Bianchini's table\" in X(T + 'expectations-node-table.md') and '%.2f' % (o['their 5th and 95th of a hundred'][1] - o['their 5th and 95th of a hundred'][0]) == '0.88' and '\"node\": 37 line(s)' in X('/home/agent3/checking12-new-study.out')\nfor f, hm in ((Q + 'report-reader-57.md', '08:50'), (R + 'page-work/mend_153.py', '09:08')): assert time.strftime('%H:%M', time.gmtime(os.path.getmtime(f))) == hm, f\nt = TEXT % V; assert '%(' not in t", 1)
compile(s, 'make_essay_c.py', 'exec')
os.mkdir(D + 'before-check-2'); shutil.copy2(D + 'essay.md', D + 'before-check-2/essay.md'); shutil.copy2(D + 'make_essay_b.py', D + 'before-check-2/make_essay_b.py')
io.open(D + 'make_essay_c.py', 'w', encoding='utf-8').write(s); os.chmod(D + 'essay.md', 0o644)
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'make_essay_c.py'], capture_output=True, text=True); print('make_essay_c.py exit %d: %s %s' % (r.returncode, r.stdout.strip()[-200:], r.stderr.strip()[-900:]))
