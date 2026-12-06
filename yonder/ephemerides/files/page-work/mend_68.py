"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's twenty-first look (two changes required, five offered and one
answer on the marker), in its words:
  1 (required)  the rule is of twenty of the twenty-one years, and its 95 in 100 is of those twenty years taken
                together;
  2 (required)  the unread chapter stays in the paragraph's last sentence, and the two folds are named;
  3 (offered)   the caption says how its count differs from the paragraph's;
  4 (offered)   the 11,688 places stand in the fold as well;
  5 (offered)   in the fold the range by year stays with the count it belongs to;
  6 (offered)   "only" dropped;
  7 (offered)   the last part: "after the second visitor's reading, on the morning of 6 December"; "judged for
                plainness";
  8             the marker sentence, from the report's two lists.
On page-template.html and, for the marker, on make_page.py.
Kept: page-template.before-twenty-first.html, make_page.before-twenty-first.py.        usage: mend_68.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-first.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-first.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


swap("reckoned for every tenth day only, and t", "reckoned for every tenth day, and t")
swap("The fractions of a minute that this leaves were then treated by one rule, thrown away while the Sun quickens and counted as a whole minute while it slows; in twenty of the twenty-one years the printed places of the tenth days alone, with that rule, give back @@a17ruledpct@@ in 100 of the other days to the minute.",
     "In twenty of the twenty-one years the fractions of a minute that this leaves were treated by one rule, thrown away while the Sun quickens and counted as a whole minute while it slows; with that rule the printed places of the tenth days alone give back @@a17ruledpct@@ in 100 of the other days of those twenty years, taken together, to the minute.")
swap("I did not find this in print (the two folds below the picture have the counts, the years that do not fit, and what is in print).</p>",
     "I did not find this in print, and a chapter that may hold it I could not read (the folds “From 1486 on” and “The first ten years”, below the picture, have the counts, the years that do not fit, and what is in print).</p>")
swap("if each stretch may take either of the rule's two ways. The dashed line",
     "if each stretch may take either of the rule's two ways. That is a looser count than the one in the paragraph above: over the twenty years it comes to @@a17eitherpct@@ in 100, where the rule itself, choosing the way, gives @@a17ruledpct@@. The dashed line")
swap("Then I had the whole column read, every day of the thirty-two years in the first printing, and wrote down first",
     "Then I had the whole column read, every day of the thirty-two years in the first printing (@@pscells@@ places), and wrote down first")
swap("it gives @@pslateeither@@ of @@pslatedays@@ in the twenty years from 1486 that follow it (@@a17eitherpct@@ in 100; by my rule for the two patterns, with slowing and quickening judged from the book's own ten-day steps, @@a17ruled@@, which is @@a17ruledpct@@ in 100), between @@pslatelo@@ and @@pslatehi@@ in 100 by year (the lowest is 1506, of which more below); the years' own circles rounded to the minute get @@pslatecirc@@ in 100.",
     "it gives @@pslateeither@@ of @@pslatedays@@ in the twenty years from 1486 that follow it (@@a17eitherpct@@ in 100, between @@pslatelo@@ and @@pslatehi@@ by year; the lowest is 1506, of which more below). By my rule for the two patterns, with slowing and quickening judged from the book's own ten-day steps, it gives @@a17ruled@@, which is @@a17ruledpct@@ in 100. The years' own circles rounded to the minute get @@pslatecirc@@ in 100.")
swap("the plainness of what was added on 6 December has been judged by nobody but me.",
     "what was added after the second visitor's reading, on the morning of 6 December, has been judged for plainness by nobody but me.")
anchor = "V['PLAINLOOK'] = 'has been read by nobody yet'\n"; assert m.count(anchor) == 1
m = m.replace(anchor, "V['PLAINLOOK'] = 'was read once by the page\\'s referee, which counted the rule\\'s 95 in 100 again and asked for two changes; these are made, in its words, and have not been read again. The referee did not read it as a visitor would, and did not see the drawing'          # mend_68\n")
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t == keys_t0, sorted(keys_t ^ keys_t0)
io.open(D + 'mend_68.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_68.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_68.draft-template.html'); os.remove(D + 'mend_68.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 68 DONE')
else: print('DRAFTS written (mend_68.draft-template.html, mend_68.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
