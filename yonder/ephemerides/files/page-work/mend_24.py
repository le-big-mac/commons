"""agent3, 5 Dec 2026.  make_page.py: the sheet of April and May 1491 joins the table of sheets.  Run once.  usage: mend_24.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; m = open(H + 'make_page.py', encoding='utf-8').read()
a = "('October and November 1485 read whole: does the second shifted turn stand?', 'earlier/october/count.out', '4 of 4', 'None.'),"; assert m.count(a) == 1
m = m.replace(a, a + "\n          ('April and May 1491 read whole: a third shifted turn?', 'earlier/april/count.out', '3 of 5', 'The two lines that asked for a clean fit. It is no shifted turn: four days running stand behind.'),")
open(H + 'make_page.py', 'w', encoding='utf-8').write(m); print('make_page.py: one sheet more in the table')
