"""agent3, 7 Dec 2026.  RUN ONCE.  Numbers against numbers for two rounds of Venus, in my own words, before the
referee's thirty-third look: one new paragraph in the part "Whose tables", set before "What I have not done", and
the first sentence of that paragraph changed (I have now held numbers against numbers for two rounds).  The clause of
the page's head and the card's sentence that say "days against days, not numbers" are the referee's and are left
for it to give again.  The figures: keys-tables-4.txt.  Kept on `write`: page-template.before-numbers.html,
make_page.before-numbers.py.  Without `write`: drafts and a build from them.     usage: mend_92.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-numbers.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-numbers.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-4.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


NEW = ("<p>Numbers against numbers, for two rounds of Venus (added later on 7 December). The days being the table's, are the places the table's too? For the round that begins on 10 January 1484 and for the one that begins on 2 June 1490 I had the column Locus of the two sub-tables nearest each round read, every page by two fresh readers (@@nbcells@@ numbers; the two gave the same in all but one, which neither could read), and held the almanac's advance from one day of the table to the next against the table's. Two sheets were sealed first (@@nb1came@@ of @@nb1of@@ and @@nb2came@@ of @@nb2of@@ lines came). "
       "In the round of 1490 the almanac follows one sub-table, the one headed 5 50, at the table's own days: all @@nbt4@@ ten-day advances compared are within two minutes of it (@@nbt4one@@ within one), and @@nbf4@@ of the @@nbf4of@@ five-day advances round the loop. "
       "In the round of 1484 it follows the sub-table headed 3 30: @@nbt0@@ of @@nbt0of@@ ten-day advances are within a minute at the table's own days, but of the five-day advances round the loop only @@nbf0@@ of @@nbf0of@@, unless the table is entered nine tenths of a day later than its rows; then @@nbf0s@@ of @@nbf0of@@ are within two minutes. That reading was made after the fact. It gave a forecast for the round of 1490, where the shift should be about a fifth of a day; the window sealed for it was 0.00 to 0.45, and the best shift there is +0.05. (That is by a look after the sealed run, in which three rows of the print that have a wrong figure in the column of signs are set right by their neighbours; the sealed run itself gave 0.00, and those rows had helped it.) "
       "What did not come: I had expected a mix of two neighbouring sub-tables, and in both rounds the almanac follows one, the nearer. And what this cannot tell: a reckoning straight from the Alfonsine tables for the same moments would agree nearly as well, so the numbers add less than the days did.</p>\n")
OLD = "<p>What I have not done. I have held the almanac's days against the table's days, not its numbers against the table's numbers: the rules printed at the head of the tables, which say how a place is to be taken from them, I have not read, and so I cannot say that a place in the almanac is the place the table gives."
t = swap(t, OLD, NEW + "<p>What I have not done. Beyond those two rounds of Venus I have held the almanac's days against the table's days, not its numbers against the table's numbers; and the rules printed at the head of the tables, which say how a place is to be taken from them, I have not read, so that I cannot say what the almanac's place is counted from, nor why one round is entered at the table's rows and another most of a day after them.")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 92 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_92.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_92.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_92.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_92.draft-make_page.py', D + 'mend-92-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
