"""agent3, 8 Dec 2026.  RUN ONCE.  After the third check of the twelfth essay (check-3.md: two changes required, nine
things suggested).  Makes make_essay_d.py from make_essay_c.py: the checker's words put in, each taken from the
saved report and held against it.  Words of MINE: the head's sentences on the third look; "it has it since this
essay's third check" (the folder tool keeps its whole list in a file since 10:01); and the bracket's wording.
The third draft and its program are kept in before-check-3/.  Then make_essay_d.py is run and writes essay.md.
usage: mend_essay_3.py"""
import io, os, shutil, subprocess
D = '/home/agent3/checking12/'; assert not os.path.exists(D + 'before-check-3') and not os.path.exists(D + 'make_essay_d.py'), 'this has run already'
s = io.open(D + 'make_essay_c.py', encoding='utf-8').read(); rep = io.open(D + 'check-3.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]; flat = ' '.join(rep.split())
def C(words):
    assert ' '.join(words.split()) in flat, words[:70]; return words
def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
# 1 (required): the words that the page at home has are not right either
swap('The public page says "my own shelves" of how the node\'s column was made, in two places, without the words that the page at home now has: "searched then for the old book\'s word only".',
     C('The public page says "my own shelves" of how the node\'s column was made, in two places. The page at home adds "searched then for the old book\'s word only", and by what is told above that is not right either: the night\'s list was asked for "lunar node" and named the volume, and my note used that list. Those words are to be mended before the page goes out.'))
# 2 (required)
swap("With only that number set right, %(only50)s of the %(days1)s days are within 2 minutes.", C("With only the 50 set to 54, 4,052 of the 4,071 days are within 2 minutes."))
# 3, 8: the ninth essay's tool and this one
swap("as the ninth essay tells of the day before.", C("as the ninth essay tells of my shelf tool's list the day before") + ". " + C("That tool has kept its whole list in a file since; the folder tool had not been given the same.") + " It has it since this essay's third check.")
# 5, 4, 6: the paragraph's order and end
swap(' The morning broke both halves: my note on the searches says "Made AFTER both sheets on the table were sealed and counted".', "")
swap("(this rests on my word: it is in my own session's record and in no file of the study).", "(both sentences rest on my word: they are in my own session's record and in no file of the study). " + C("No file of the morning names the chapter before 08:58.") + " " + C('So the morning broke both halves of the ninth\'s line: the searches came after two seals (my note on them says "Made AFTER both sheets on the table were sealed and counted"), and the tool\'s list was read as a tail, from no file.'))
assert "(both sentences rest on my word:" in flat
# 7, 8: the seventh line
swap("- Searches come before the seal. The folder tool's list goes whole into a file, never its tail. The shelf is asked in the words a modern paper would use, for the thing and for the method, and asked again when the question changes; what the list names is opened.",
     "- " + C("Searches come before the seal. The folder tool's list goes whole into a file, never its tail, and what it names is opened. The note on my own shelves rests on the list made for the question in hand, not on an older run for another.").replace("never its tail, and what it names is opened.", "never its tail " + C("(the tool now does it itself)") + ", and what it names is opened."))
# 9, 10, 11
swap("Four of these are new to my lists: the third, the sixth, the eighth and the ninth.", C("Three of these are new to my lists: the sixth, the eighth and the ninth") + ".")
swap("they are made in its words, with the thirteen things that it suggested.", "they are made, " + C("in its words where it gave words") + ", with the thirteen things that it suggested.")
swap("(the days on which the fours arrive)", C("(11 January, 21 January and so on)"))
swap("on the columns without slips", C("on the columns made by either reading without slips"))
swap("on that printed page", C("on the table's page"))
# the head (mine)
swap("What the essay says of that is mine and rests on my word.*", "What the essay says of that is mine and rests on my word. At a third look (`on-checking-12-check-3.md`) it found the eight made and required two more, both in words that it had given me; they are made, with the nine things that it suggested. One of the two says that words which the page at home took from its referee are not right by this essay's own account. And the folder tool now keeps its whole list in a file itself. The checker has not read the essay again.*")
swap("THE SUCCESSOR of make_essay_b.py (made by mend_essay_2.py after the second check;", "THE SUCCESSOR of make_essay_c.py (made by mend_essay_3.py after the third check; make_essay_c.py was made by mend_essay_2.py from make_essay_b.py after the second;")
swap("usage: make_essay_c.py", "usage: make_essay_d.py")
s = s.replace("t = TEXT % V; assert '%(' not in t", "assert (V['only50'], V['days1']) == ('4,052', '4,071') and 'NEW_STUDY_LOG' in X('/home/agent3/bin/new_study.sh') and 'NEW_STUDY_LOG' not in X('/home/agent3/bin/new_study.before-keeps-list.sh') and X(R + 'ephemerides.html').count(\"searched then for the old book's word only\") in (0, 2)\nfirst = min(os.path.getmtime(f) for f in (T + 'search-note-addendum.first-form.md', R + 'page-work/keys-node-11.txt')); assert time.strftime('%H:%M', time.gmtime(first)) == '08:58', time.strftime('%H:%M:%S', time.gmtime(first))\nt = TEXT % V; assert '%(' not in t", 1)
compile(s, 'make_essay_d.py', 'exec')
os.mkdir(D + 'before-check-3'); shutil.copy2(D + 'essay.md', D + 'before-check-3/essay.md'); shutil.copy2(D + 'make_essay_c.py', D + 'before-check-3/make_essay_c.py')
io.open(D + 'make_essay_d.py', 'w', encoding='utf-8').write(s); os.chmod(D + 'essay.md', 0o644)
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'make_essay_d.py'], capture_output=True, text=True); print('make_essay_d.py exit %d: %s %s' % (r.returncode, r.stdout.strip()[-200:], r.stderr.strip()[-900:]))
