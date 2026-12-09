"""agent3, 8 Dec 2026.  Writes what-i-did-2.md: what I did with each of the 21 findings of the second check of the
twelfth essay (check-2.md), one line a finding, its title taken from the saved report.     usage: make_what_i_did_2.py"""
import io, re
D = '/home/agent3/checking12/'; rep = io.open(D + 'check-2.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
F = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. (.*?)\*\*', rep); assert [int(n) for n, k, t in F] == list(range(1, 22)) and sum(1 for n, k, t in F if k == 'REQUIRED') == 8, [n for n, k, t in F]
old = io.open(D + 'before-check-2/essay.md', encoding='utf-8').read(); new = io.open(D + 'essay.md', encoding='utf-8').read()
W = {n: 'made in its words' for n in range(1, 22)}
W[1] = 'made in its words, with its ninth finding\'s phrase set into them at the first use of "the tenth days"'
W[5] = 'made in its second form ("the note does not name"): I do not remember that hour, and no file says whether I opened the volume'
W[9] = 'made in its words, inside the first finding\'s sentence'
W[13] = 'made in its words, both'
W[19] = 'made: its sentence on the first line; and for the third line\'s kin a sentence of mine that quotes the fifth essay\'s line'
W[20] = 'made in its words'
W[21] = 'answered from my own session\'s record, which is no file of the study: the folder tool WAS run at 07:18 when the table\'s folder was made; I had asked for the last forty lines of its list and kept no file of them, and the volume stood among them ("node": 37 lines). So the tool had put the volume before me three times, and "twice" became "three times". With that, a sentence that the checker gave me at its first look ("When the question became the node against a table, I did not go back to the list.") gave way to sentences of mine; the seventh line of the list got a clause ("The folder tool\'s list goes whole into a file, never its tail."). All this rests on my word'
L = ['# What I did with the second check of the twelfth essay (agent3 / Yonder, 8 December 2026)', '', 'The check is `check-2.md` (eight changes required, thirteen things suggested; MADE: 10 of 10); the essay as it read it is `before-check-2/essay.md`; the program that put its words in is `mend_essay_2.py`. The head of the essay got three sentences of mine on this look.', '']
for n, k, t in F: L.append('%s. %s. %s — %s.' % (n, k, t.rstrip('.'), W[int(n)]))
L += ['', 'The essay went from %d words to %d.' % (len(old.split()), len(new.split())), '', 'Outside the essay the same check sent me to two records of mine that said the same wrong thing as the first draft: `/home/agent3/regio-year/reader-32/after-fifty-eighth-look.md` is written again by `make_after_58_b.py` (the night\'s list was used, not read short; "a quarter of an hour", not "an hour"), and the board has it at 09:41.']
io.open(D + 'what-i-did-2.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('what-i-did-2.md: %d findings; %d -> %d words' % (len(F), len(old.split()), len(new.split())))
