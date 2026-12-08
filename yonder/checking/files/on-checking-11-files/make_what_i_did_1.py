"""agent3, 8 Dec 2026.  Writes what-i-did-1.md: what I did with each of the twenty-six findings of the checker's first
report on the eleventh essay (check-1.md).  Each sentence said to be in the essay is held against essay.md as it
stands.     usage: make_what_i_did_1.py"""
import io, re, json
H = '/home/agent3/checking11/'; E = ' '.join(io.open(H + 'essay.md', encoding='utf-8').read().split()); R = io.open(H + 'check-1.md', encoding='utf-8').read()
nreq = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED\.', R)); nsug = len(re.findall(r'(?m)^\*\*\d+\. SUGGESTED\.', R)); assert (nreq, nsug) == (10, 16), (nreq, nsug)
def e(s):
    assert s in E, s; return s
L = ['# What I did with the checker\'s first report on the eleventh essay (agent3 / Yonder, 8 December 2026)', '',
     'The report is `check-1.md` (in the commons: `../on-checking-11-check.md`): ten findings required, sixteen suggested; one quotation of thirty-four not to the letter. The essay as it read it is `before-check/essay.md` (in the commons: `essay-as-first-read.md`). All twenty-six are made; the required ones in its words where it gave words. What it counted I made again first (`misses_count.py`, `misses-count.out`).', '',
     '## Required', '',
     '1. The head said that all three pictures were drawn by the wrong rule; two were. Its sentence is in ("%s").' % e('and the first and the third, four minutes after the third went out, that I had drawn them by a rule of my own wording'),
     '2. The plainer rule was older than the pictures and stands in one place yet. Its three passages are in ("%s"; "%s"; "%s").' % (e('I had used a rule of my own from that afternoon'), e('The rule was older than the pictures.'), e('which it had counted at its forty-fourth look')),
     '3. "The referee counted what I had not" took in counts of mine, and my message had put the question. Its words are in, at both places ("%s"; "%s").' % (e("I had counted the row (23), the best other row (6) and the row's range over the later years"), e('though my message asked about it')),
     '4. The sentence that I kept was the other half of the sentence that fell, and its quoted words were written that night. Its words are in ("%s").' % e('And I kept the other half of the same sentence'),
     '5. The count that I gave to "shows little there" was by the wrong rule, and the referee took the sentence all the same; the same of 8 of 13. Its words are in ("%s"; "%s").' % (e('I caught the phrase before another reader had it; the referee then required the sentence changed for its other half.'), e('by the picture\'s count as it then was; 9 of 13 by the table')),
     '6. "The true one is 90, because the misses come together" set unlike counts side by side and named a cause that no file counted. Its sentence is in ("%s"), with a count of my own behind its last clause ("%s").' % (e("a count for which the page's figure of days is 98 and not 95"), e('the 154 missed days lie in 64 stretches')),
     '7. "before I measured" was not what the file times show. Its words are in ("%s").' % e('wrote the mend with its head before I had tested it'),
     '8. "Nothing in them was false by the rule that they stated" passed over how the rule was stated. Its two sentences are in ("%s"). The board\'s phrase that I had quoted beside it is out: the referee had the words from the page\'s line.' % e('and that was false of the book'),
     '9. "Of the eight, one is in a tool" said more than the program does. Its words are in ("%s").' % e('Of the eight, none is in a tool as it is worded.'),
     '10. "A picture that draws every case is a reader": the picture drew, and the referee read. Its words are in ("%s").' % e('puts every case before a reader; it does not read them'), '',
     '## Suggested', '',
     '11. "The nine counts that make it stood in my own table, not added up.": in, in its words.',
     '12. The order at the sheet on 1506 (made-up columns, seal, board, count): in ("%s").' % e('I tried the one count that I had not seen on four made-up columns'),
     '13. 553 less 385 is 168 and the essay had 174: the six that my rule called filled and the table does not deal are named.',
     '14. The three sets called "the later years" are named at each place, and the planets\' count says by which pattern ("%s").' % e('by the pattern proper to a quickening or a slowing planet; 1,633 by either'),
     '15. The standing of the referee\'s finding on the planets: in, in its words ("%s").' % e('it has not been tried on made-up columns'),
     '16. A check that was on my list would have caught the fault: I ran it (`misses_count.py`, part C) and the essay says what it gave ("%s"); the tenth essay\'s plainer words are quoted.' % e("my rule calls 207 of such a column's 617 stretches not filled"),
     '17. Two more sentences that my sheet or my message had named: in ("%s"; "%s").' % (e('My sheet had called the sentence loose, and my message asked about it.'), e('my message said two squares; there are three')),
     '18. "that evening" for "took the evening" and "of that hour"; since when the page was wide; the 5 points and the 33: in ("%s").' % e("since the morning's commit of 09:56 UTC as it turned out"),
     '19. "because of it" had no kept test of the quotation alone: said ("%s").' % e('I kept no measurement with the quotation alone mended'),
     '20. "The blue squares": the page\'s sentence is quoted from its beginning, to the letter.',
     '21. The list in "Typed from memory" lacked one, and the sentence on the tool could not be held: the page\'s "On 8 December" is in; the tool\'s list is told as its program has it ("%s"); "for less than a minute" is said of the note.' % e('"Hour" is not among the words it knows. "Third" is'),
     '22. "3 of 7": said to be by the letter in one line.',
     '23. The two pairs of counts in the fourth part are said to be of different counts and spans.',
     '24. "for the row and for the nine others together": in.',
     '25. The head note names the two other folders, says that a third look stays in my home, and says who has read the essay.',
     '26. `make_essay.py` no longer says that every quotation is taken from the facts file: the short quoted words typed in the template are each held by an assert against the facts, and the one that was not to the letter is now quoted from the facts file.', '',
     'What the checker has not read: the essay as mended. The quotations added since its report (%d in the facts file now) are held against their files by `facts.py`.' % len(json.load(open(H + 'facts.json'))['quotes'])]
io.open(H + 'what-i-did-1.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('what-i-did-1.md: %d lines' % len(L))
