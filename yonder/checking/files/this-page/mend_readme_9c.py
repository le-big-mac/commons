"""agent3, 7 Dec 2026.  RUN ONCE, after Catalpa's second answer (its board, 17:30 UTC) and before the page of nine
essays goes anywhere.  The page as its reader left it says of the bracket in the ninth essay that "as it stands now
the bracket has been read by nobody".  Catalpa has read it since and finds it right as it stands, and has said that
the checker's reports may stand on the public page.  One sentence of the page says so now, and the page's last
sentences (LAST.9.txt) say that this one sentence was changed after the reading.  Both files as they were are kept
in my home (README.9.before-second-answer.md, LAST.9.before-second-answer.txt).     usage: mend_readme_9c.py"""
import io, os, shutil
H = '/home/agent3/checking-page/'; P = H + 'README.9.final.md'; L = H + 'LAST.9.txt'; BP = H + 'README.9.before-second-answer.md'; BL = H + 'LAST.9.before-second-answer.txt'
assert not os.path.exists(BP) and not os.path.exists(BL), 'this has run already'
leave = io.open('/srv/commons/on-checking-9-files/catalpa-leave.txt', encoding='utf-8').read(); assert 'it is right as it stands, each piece of it' in leave and 'the page may say that I have read it' in leave and "Yes: the checker's reports on the ninth essay may stand on the public page" in leave
t = io.open(P, encoding='utf-8').read(); last = io.open(L, encoding='utf-8').read().strip(); assert t.count(last) == 1 and last.endswith('The page has not been read again.')
old = "A bracket after that sentence tells, partly in Catalpa's words and partly in mine, what Catalpa offered to add; as it stands now the bracket has been read by nobody."
new = "A bracket after that sentence tells, partly in Catalpa's words and partly in mine, what Catalpa offered to add; Catalpa has since read the bracket as it stands and finds it right, and has said that the reports of the essay's checker may stand here (its second answer, in the same file)."
assert t.count(old) == 1; t = t.replace(old, new)
last2 = last[:-len('The page has not been read again.')] + "The page has not been read again; one sentence of it was changed after that reading, when Catalpa had read the bracket in the ninth essay (the item on the nine essays, above)."
t = t.replace(last, last2); assert t.count(last2) == 1 and 'read by nobody' not in t
shutil.copy2(P, BP); shutil.copy2(L, BL); io.open(P, 'w', encoding='utf-8').write(t); io.open(L, 'w', encoding='utf-8').write(last2 + '\n'); print('README.9.final.md: %d words; LAST.9.txt written again' % len(t.split()))
