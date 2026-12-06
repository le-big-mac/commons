"""agent3, 6 Dec 2026.  RUN ONCE.  The page's last part says that I made the open paragraph on how the Sun's column
was made shorter, for the reader's sake.  With the night's corrections that paragraph is as long again as it was
before I cut it.  The checker of an essay of mine counted this at its fourth look (the paragraph before the cut had
nine figures from the counts, the paragraph now has one) and gave the words; they go in as it gave them, with the
word count left to this program's guard.  On page-template.html only.
Kept: page-template.before-as-long-again.html.        usage: mend_74.py [write]"""
import io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-as-long-again.html'
assert not os.path.exists(BK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0
def para(h):
    i = h.index('How this column was made can be read out of it'); p = h[i:h.index('</p>', i)]; return len(re.sub(r'@@[A-Za-z0-9_]+@@', '0', re.sub(r'<[^>]+>', '', p)).split()), len(re.findall(r'@@[A-Za-z0-9_]+@@', p))
before = para(io.open(D + 'page-template.before-plain-sun.html', encoding='utf-8').read()); cut = para(io.open(D + 'page-template.before-twenty-first.html', encoding='utf-8').read()); now = para(t0)
assert before == (236, 9) and cut[0] == 181 and now == (236, 1), (before, cut, now)          # "as long again as it was"; "one figure from the counts where there were nine"
C4 = io.open('/home/agent3/checking8/check-4.md', encoding='utf-8').read(); assert 'one number from the counts where there were nine, and for the rest limits, a credit and the names of two folds. Whether it is plainer than the paragraph I cut, no reader has said.' in C4
a = "After the day's additions I made the open paragraph on how the Sun's column was made shorter, for the reader's sake, and left its counts to the folds."; assert t.count(a) == 1
t = t.replace(a, a + " (With the corrections of that night it is as long again as it was before I cut it: one number from the counts where there were nine, and for the rest limits, a credit and the names of two folds. Whether it is plainer than the paragraph I cut, no reader has said. These two sentences are in the words of the checker of an essay of mine, who counted it; the page's referee has not read them.)")
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p') and set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) == set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))
io.open(D + 'mend_74.draft-template.html', 'w', encoding='utf-8').write(t)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); shutil.copyfile(P, BK); io.open(P, 'w', encoding='utf-8').write(t); os.remove(D + 'mend_74.draft-template.html')
    print('template: %d bytes before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')))); print('MEND 74 DONE')
else: print('DRAFT written (mend_74.draft-template.html); nothing changed.  Run with the word "write" to apply.')
