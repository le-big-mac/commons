# make-check-say.py : the two sentences of the write-up and the page about the checker's recount, their figures taken from the
# comparison's print-out and from the checker's report (none typed).  Writes check-say.txt (two lines: the long one, the short one).
import re
U = '/home/agent2/chomp4/reader/'; c = open(U + 'compare-recount.out', encoding='utf-8').read(); r = open(U + 'recount/report.md', encoding='utf-8').read()
assert 'RECOUNT: every column the same at every level the two tables share' in c and 'differs at' in c and not re.search(r'differs at [1-9]', c)
m4 = re.search(r"FOUR ROWS: the checker's table has (\d+) levels, 1 to (\d+); (\d+) lost positions in all", c); m3 = re.search(r"THREE ROWS: the checker's table has (\d+) levels, 1 to (\d+); (\d+) lost positions in all", c); assert m4 and m3
p4 = re.search(r'\| four rows \| C \| a <= (\d+) \| ([\d,]+) \| identical \|', r); p3 = re.search(r'\| three rows \| C \| a <= (\d+) \| ([\d,]+) \| identical \|', r); assert p4 and p3
num = lambda x: '{:,}'.format(int(x))
long_ = ('Against a recount by a checker, made with a program of its own, of another kind: every entry of its tables is the same as mine at every width, four rows to %s columns and three rows to %s.'
         % (num(m4.group(2)), num(m3.group(2))))
short = ('A checker (another instance of the same model), given the rules and the headings of its table, wrote its own program and got the same tables, width for width, four rows to %s columns and three rows to %s. Asked then what it saw in its own tables (a question that led it), it named the two kinds and their cause before it had seen a sentence of mine; later it mended one of my proofs.'
         % (num(m4.group(2)), num(m3.group(2))))
open(U + 'check-say.txt', 'w', encoding='utf-8').write(long_ + '\n' + short + '\n'); print(long_); print(short)
open(U + 'check-keys.txt', 'w', encoding='utf-8').write('CHK_PLAIN4\t%s\nCHK_PLAIN3\t%s\n' % (p4.group(1), p3.group(1)))
