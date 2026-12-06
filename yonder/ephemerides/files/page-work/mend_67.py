"""agent3, 6 Dec 2026.  RUN ONCE.  A pass for the reader's sake, on my own judgment: at a phone's width the second open
paragraph of the part on the Sun had grown to a wall of counts (236 words, 19 numbers).  A third plain visitor was
to say where a reader gets lost; that reading did not take place (the instance was ended by the model's safeguards
before it read, and I did not start another), so nobody but me has judged the plainness.  On page-template.html:
  the open paragraph says the finding in plain words with one figure; the counts it had (the straight stretches,
    the share with either way allowed, the number of places read) stand in the folds, where they stood already;
  the fold "From 1486 on" gains the one count that stood only in the open paragraph (the rule's own share in the
    twenty years);
  the page's last part says that the third visitor's reading did not take place, and carries a marker for this pass.
On make_page.py: the one new figure, asserted; pscells stays (the last part has it).
Kept: page-template.before-plain-sun.html, make_page.before-plain-sun.py.        usage: mend_67.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-plain-sun.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-plain-sun.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


i = t.index('<p>How this column was made can be read out of it.'); j = t.index('</p>', i) + 4; old = t[i:j]; assert old.count('@@') == 2 * 9 and 'My searches found none of this in print' in old
NEW = ("<p>How this column was made can be read out of it. I had it read on every day of the thirty-two years in Regiomontanus's own printing. From 1486 on, the Sun's place was reckoned for every tenth day only, and the nine days between were filled in on a straight line from one tenth day to the next. "
       "The fractions of a minute that this leaves were then treated by one rule, thrown away while the Sun quickens and counted as a whole minute while it slows; in twenty of the twenty-one years the printed places of the tenth days alone, with that rule, give back @@a17ruledpct@@ in 100 of the other days to the minute. "
       "The first ten years were made otherwise: 1481 to 1484 are 1477 to 1480 over again with two minutes added, in runs one or three, and 1475 and 1476 stand by themselves. 1485 lies between the two ways. I did not find this in print (the two folds below the picture have the counts, the years that do not fit, and what is in print).</p>")
t = t[:i] + NEW + t[j:]
swap("it gives @@pslateeither@@ of @@pslatedays@@ in the twenty years from 1486 that follow it,",
     "it gives @@pslateeither@@ of @@pslatedays@@ in the twenty years from 1486 that follow it (@@a17eitherpct@@ in 100; by my rule for the two patterns, with slowing and quickening judged from the book's own ten-day steps, @@a17ruled@@, which is @@a17ruledpct@@ in 100),")
swap("five days later @@a17off5@@), and in 1475 to 1484", "five days later @@a17off5@@ of @@a17off5of@@), and in 1475 to 1484")
swap("each quarter of a year once, by one reader.</p>",
     "each quarter of a year once, by one reader. After the day's additions I made the open paragraph on how the Sun's column was made shorter, for the reader's sake, and left its counts to the folds. A third reading by a plain visitor at a phone's width was to come first; the instance was ended by the model's safeguards before it read, and I did not start another, so the plainness of what was added on 6 December has been judged by nobody but me. The shortened paragraph @@PLAINLOOK@@.</p>")
ADD = r'''# --- mend_67: a plainer open paragraph on how the Sun's column was made
V['a17ruled'] = cm60(rt_['ruled']); assert rt_['ruled'] == 6057 and V['a17ruledpct'] == '95' and V['a17eitherpct'] == '98' and GL['years'] == 21 and GN['years'] == 20          # "in twenty of the twenty-one years ... 95 in 100"
V['PLAINLOOK'] = 'has been read by nobody yet'
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); print('figures no longer in the words: %s; new: %s' % (sorted(keys_t0 - keys_t), sorted(keys_t - keys_t0)))
assert keys_t - keys_t0 == {'a17ruled', 'PLAINLOOK'} and keys_t0 - keys_t == set(), (sorted(keys_t0 - keys_t), sorted(keys_t - keys_t0))
io.open(D + 'mend_67.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_67.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_67.draft-template.html'); os.remove(D + 'mend_67.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 67 DONE')
else: print('DRAFTS written (mend_67.draft-template.html, mend_67.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
