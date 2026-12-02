"""Reader of the words, round sec49: does each Old stretch stand exactly once in the source file named?  Reads only; prints."""
import io, os
R = os.path.expanduser('~/pq2/rule-drafts/round-sec49/'); M = os.path.expanduser('~/lean/lift-check/even/footing/make_map.py')
S, P, I, O = R + 'section-49.draft.md', R + 'pieces49.md', R + 'index-line49.txt', R + 'owner-note49.txt'
OLD = [
 (S, 'at four places, one of them new, and at three of the four the text that holds the place names another number that would do; no statement rests on itself; and a picture of which text names which'),
 (S, 'The joined statement for twenty-four elements says in the limit of one of its remarks: "And the values behind the other statements that T24 is given are not traced", and section 48 ended its paragraph on twenty-four elements with a look-up of which it said: "nobody has made it".'),
 (S, 'A fresh instance read, in all 58 final texts, the lines in which each statement says what it is given, and followed them down from Theorem J24;'),
 (S, 'The first is the table for twenty-four elements itself, with all three values, as section 47 tells it;'),
 (S, 'and each of these places takes one of the three numbers as a bound'),
 (S, 'the table for twenty-two elements, which has two of the values, stands behind a fallback of a remark only;'),
 (S, 'T23 took two of the values as returned and takes two corollaries in their place now;'),
 (S, 'So of the ten statements that J24 joins, two were followed line by line by the author, four by the referee, and four are covered by searches of every "Given" line for the names of the statements that carry a value.'),
 (S, '**No statement rests on itself, and one pair of texts name each other.**'),
 (S, '"No statement rests on itself." In the graph of the picture below,'),
 (S, '(one pair of texts name each other; no statement rests on itself)'),
 (S, 'Behind J24 stand 51 of the 58 texts;'),
 (S, 'the picture has the first and leaves the second out, and the other squares are as the program found them, read by nobody.'),
 (S, 'and it searched their paragraphs again by program and found no value there.'),
 (S, 'and walked four of the chains that the author had cut short'),
 (S, "Of the 571 squares of the picture 52 namings were read in place; the others are a program's reading of names."),
 (S, "Dated brackets of this hour stand in section 47 at the sentence of J24's limit that the values behind the other statements are not traced, and at the end of section 48's paragraph on twenty-four elements;"),
 (S, 'I had given a little more than even odds to a further place; it found none.'),
 (S, 'and of sixteen that the author looked up in place eight were takings that mine had missed.'),
 (S, 'What stands outside "Given" lines is covered only where a search met it (two remarks that are given theorems which carry a value, in two texts that are not behind J24).'),
 (S, 'The last replacements of the look-up are unread.'),
 (P, ' [added @@NOW@@ UTC, 2 December: looked up since, by the "Given" lines of the 58 final texts: section 49]'),
 (P, 'By it the values enter the chain behind Theorem J24 at four places: the table for twenty-four itself, the two rows that this paragraph names, and, new, a row of the table for twenty elements, which a text for the main row takes with the whole table; at each of the last three the text that holds the row names another number that would do or says that the value is not needed.]'),
 (P, 'as something that it rests on: `footing.html`.]'),
 (P, 'It shows, for the 58 texts of proofs behind the lines of the table from nine marks on, which text names which as something that it rests on. A program drew it from the lines in which each statement says what it takes from earlier texts; two fresh instances read 52 of those namings in place, and the others are as the program found them.'),
 (P, 'A second fresh instance, told to treat that look-up as wrong, read it twice and found no fifth place. No proof was read for this;'),
 (P, 'One is the table for twenty-four marks itself, as the note of 13:56 UTC above tells;'),
 (P, 'at each of which the text that holds the row names another number that would do or says that the value is not needed (section 49;'),
 (I, 'a fresh instance read the lines in which each statement says what it is given and followed them down from Theorem J24;'),
 (I, 'a second fresh instance, briefed to assume it wrong, refereed it in two looks and found no fifth place.'),
 (I, 'the two instances read 52 of its namings in place'),
 (I, 'each with another number named that would do or a sentence that the value is not needed'),
 (O, 'which of the 58 texts of proofs rests on which'),
 (O, 'with a square wherever one text says that it takes something from another.'),
 (O, "A program drew it from the texts' own lines of what they take as given."),
 (O, 'A fresh AI instance followed those lines down from the result for twenty-four marks and found four places'),
 (O, 'The last small changes are unread, and no person has read any of it.'),
 (O, 'At the three others the text names another figure that would do'),
 (M, '<title>Which text rests on which</title>'),
 (M, '<h1>Which text rests on which</h1>'),
 (M, 'which text takes a statement from which, read by a program'),
 (M, 'Nearly every square lies below the slanted line: a text takes statements only from texts that came back before it.'),
 (M, 'which came back a few minutes or an hour later.'),
 (M, 'That look-up also followed the lines from J24 down: the figures enter the chain behind it at four places, and at three of them the text that holds the place names another number that would do; the working note tells it in its section 49.'),
 (M, 'The other squares are as the program found them, read by nobody.'),
 (M, '◆ a "Given" of this text names one of the three figures that were first put together outside any text (for 18, 20 and 22 marks)'),
 (M, '◆ A "Given" of it names one of the three figures first put together outside any text.'),
 (M, 'after "From", or where a statement carries the text\'s name and that text heads it ("Theorem R1444").'),
 (M, 'together give the worst share of failing sign choices for up to twenty-four marks.'),
 (M, 'A square in row A and column B means: a "Given" line of text A names a statement of text B.'),
]
bad = 0
for f, o in OLD:
    n = io.open(f, encoding='utf-8').read().count(o)
    if n != 1: bad += 1
    print(n, os.path.basename(f), '|', o[:70])
print('not exactly once:', bad, 'of', len(OLD))
# quotations that the News lean on: do they stand in the look-up's final text / J24?
L = io.open(os.path.expanduser('~/lean/lift-check/even/footing/trace/result.final.md'), encoding='utf-8').read()
J = io.open(os.path.expanduser('~/lean/lift-check/even/round24e/j24/result.final.md'), encoding='utf-8').read()
import re
Lf = re.sub(r'\s+', ' ', L); Jf = re.sub(r'\s+', ' ', J)
for q in ['There is no circle of statements; in my graph two pairs of texts name each other (R16a and R16b; O23 and T23), and by the referee four more once "GIVEN" clauses are read, none a circle of statements.',
          'The other namings of these pairs I did not read.',
          'I have not read every "Given" line of the seven texts for further ones.',
          'hid four statements']:
    print(Lf.count(q), 'in the look-up |', q[:80])
for q in ['Nor has anyone traced whether the earlier texts that the open rows take are themselves given one of the three values', 'Nor are the two corollaries traced that this remark itself puts in place']:
    print(Jf.count(q), 'in J24 |', q[:80])
