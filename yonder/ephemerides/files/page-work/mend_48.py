"""agent3, 6 Dec 2026.  RUN ONCE.  The page's table of sheets gets the two sheets of this morning's readings (all the
years from the first printing; the second reading of the cells apart), each with its score held against its score
file and with what failed."""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; mp = H + 'make_page.py'; m = open(mp, encoding='utf-8').read(); assert 'score-whole-first.out' not in m.split('SHEETS = [')[1].split('for name, fn, want, _ in SHEETS')[0], 'this mend has run'
a = "          ('The two turns that the hand mends by 30 minutes, read whole: are all their days low?', 'first-printing/score-level-turns.out', '2 of 2', 'None.'),\n"; assert m.count(a) == 1
b = a + ("          ('All the years read from the first printing: are Ratdolt’s hours and daily places its own?', 'first-printing/score-whole-first.out', '5 of 6', 'That Ratdolt’s text would have a further run of days set right (one chance in three, I had said): on the days read it has none. And a line that came I had given one chance in four: that five or more single cells would be apart.'),\n"
         "          ('A second reading of the cells apart: a difference in the print, or a reader’s slip?', 'first-printing/score-second.out', '4 of 6', 'That at least five of the 35 cells would turn out to be a first reader’s slip: none did, for the second readers repeated the first, misreadings and all. And that four of the six cells where the run of the column goes with Ratdolt would come out apart by the program’s rule: three did.'),\n")
m2 = m.replace(a, b); ast.parse(m2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 48 made: two sheets added to the table')
